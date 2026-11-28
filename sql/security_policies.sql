-- this was run in Supabase to create the Security Policies


-- Enable Row Level Security
ALTER TABLE public.lost_items ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.item_contacts ENABLE ROW LEVEL SECURITY;


-- Set permissions for lost_items
REVOKE ALL ON public.lost_items FROM anon, authenticated;

GRANT SELECT, INSERT
ON public.lost_items
TO authenticated;

GRANT USAGE, SELECT
ON SEQUENCE public.lost_items_id_seq
TO authenticated;


-- Set permissions for item_contacts
REVOKE ALL ON public.item_contacts FROM anon, authenticated;

GRANT SELECT, INSERT
ON public.item_contacts
TO authenticated;


-- Policies for lost_items

CREATE POLICY "View all listings"
ON public.lost_items
FOR SELECT
TO authenticated
USING (true);

CREATE POLICY "Submit listings"
ON public.lost_items
FOR INSERT
TO authenticated
WITH CHECK (true);


-- Policies for item_contacts

CREATE POLICY "View own contact information"
ON public.item_contacts
FOR SELECT
TO authenticated
USING (user_id = (SELECT auth.uid()));

CREATE POLICY "Insert own contact information"
ON public.item_contacts
FOR INSERT
TO authenticated
WITH CHECK (user_id = (SELECT auth.uid()));