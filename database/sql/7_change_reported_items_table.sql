-- Rename the table
ALTER TABLE public.lost_items
RENAME TO reported_items;

-- Rename the date column
ALTER TABLE public.reported_items
RENAME COLUMN date_lost TO item_date;

-- Add report type
ALTER TABLE public.reported_items
ADD COLUMN report_type TEXT NOT NULL DEFAULT 'lost'
CHECK (report_type IN ('lost', 'found'));

-- Add report status
ALTER TABLE public.reported_items
ADD COLUMN status TEXT NOT NULL DEFAULT 'reported'
CHECK (status IN ('reported', 'claimed', 'returned'));



-- Remove old policies
DROP POLICY IF EXISTS "Submit listings"
ON public.reported_items;

DROP POLICY IF EXISTS "View all listings"
ON public.reported_items;

-- Allow everyone to view public reports
CREATE POLICY "Anyone can view reports"
ON public.reported_items
FOR SELECT
TO anon, authenticated
USING (true);

-- Only authenticated users can submit reports
CREATE POLICY "Authenticated users can submit reports"
ON public.reported_items
FOR INSERT
TO authenticated
WITH CHECK (status = 'reported');



ALTER TABLE public.item_contacts ENABLE ROW LEVEL SECURITY;

-- Remove existing policies
DROP POLICY IF EXISTS "Insert own contact information"
ON public.item_contacts;

DROP POLICY IF EXISTS "View own contact information"
ON public.item_contacts;

-- Users can insert their own contact information
CREATE POLICY "Insert own contact information"
ON public.item_contacts
FOR INSERT
TO authenticated
WITH CHECK (user_id = auth.uid());

-- Users can only view their own contact information
CREATE POLICY "View own contact information"
ON public.item_contacts
FOR SELECT
TO authenticated
USING (user_id = auth.uid());



-- Public reports
GRANT SELECT ON public.reported_items TO anon, authenticated;
GRANT INSERT ON public.reported_items TO authenticated;

-- Private contact information
GRANT SELECT, INSERT ON public.item_contacts TO authenticated;

-- Remove anonymous access to private information
REVOKE ALL ON public.item_contacts FROM anon;




GRANT USAGE, SELECT
ON SEQUENCE public.lost_items_id_seq
TO authenticated;


ALTER TABLE public.reported_items
ADD COLUMN created_by UUID NOT NULL
REFERENCES auth.users(id)
ON DELETE RESTRICT
DEFAULT auth.uid();



DROP POLICY IF EXISTS
"Authenticated users can submit reports"
ON public.reported_items;

CREATE POLICY "Users can submit their own reports"
ON public.reported_items
FOR INSERT
TO authenticated
WITH CHECK (
    created_by = auth.uid()
    AND status = 'reported'
);



DROP POLICY IF EXISTS
"Insert own contact information"
ON public.item_contacts;

CREATE POLICY "Users can add contacts to their own reports"
ON public.item_contacts
FOR INSERT
TO authenticated
WITH CHECK (
    user_id = auth.uid()
    AND EXISTS (
        SELECT 1
        FROM public.reported_items
        WHERE reported_items.id = item_contacts.item_id
        AND reported_items.created_by = auth.uid()
    )
);

ALTER TABLE public.reported_items
ALTER COLUMN created_by SET DEFAULT auth.uid();