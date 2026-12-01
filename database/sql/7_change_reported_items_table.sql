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