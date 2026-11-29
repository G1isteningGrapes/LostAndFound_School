-- Create item types table
CREATE TABLE public.item_types (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name TEXT NOT NULL UNIQUE
);

-- Create locations table
CREATE TABLE public.locations (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name TEXT NOT NULL UNIQUE
);

ALTER TABLE public.item_types
ENABLE ROW LEVEL SECURITY;

ALTER TABLE public.locations
ENABLE ROW LEVEL SECURITY;




-- Insert item types
INSERT INTO public.item_types (name)  --["Other", "Bag" ,"Card", "Clothing item", "Electronic", "I.D.", "Keys", "Water bottle"]
VALUES
    ('Other'),
    ('Bag'),
    ('Card'),
    ('Clothing item'),
    ('Electronic'),
    ('I.D.'),
    ('Keys'),
    ('Water bottle');


-- Insert locations
INSERT INTO public.locations (name)  -- "Other", "Athletics Complex", "BAC","Carnegie Hall", "Cafeteria", "KC Irving Center", "Library", "Huggins Science Hall","Patterson Hall", "U Hall", "Outside"
VALUES
    ('Other'),
    ('Athletics Complex'),
    ('BAC'),
    ('Carnegie Hall'),
    ('Cafeteria'),
    ('KC Irving Center'),
    ('Library'),
    ('Huggins Science Hall'),
    ('Patterson Hall'),
    ('U Hall'),
    ('Outside');