-- Permissions for lost_items
GRANT SELECT, INSERT
ON public.lost_items
TO authenticated;

GRANT USAGE, SELECT
ON SEQUENCE public.lost_items_id_seq
TO authenticated;


-- Permissions for item_contacts
GRANT SELECT, INSERT
ON public.item_contacts
TO authenticated;