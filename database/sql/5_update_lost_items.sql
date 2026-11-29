-- Add foreign keys to the lookup tables
ALTER TABLE public.lost_items
ADD COLUMN item_type_id BIGINT NOT NULL
REFERENCES public.item_types(id);

ALTER TABLE public.lost_items
ADD COLUMN location_id BIGINT NOT NULL
REFERENCES public.locations(id);


-- Remove the old text columns
ALTER TABLE public.lost_items
DROP COLUMN item_type;

ALTER TABLE public.lost_items
DROP COLUMN location;