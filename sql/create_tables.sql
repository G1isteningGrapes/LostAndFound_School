
-- this was run in Supabase to create the tables


-- Public information
CREATE TABLE public.lost_items 
(
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,

    reference_code TEXT NOT NULL UNIQUE,

    item_type TEXT NOT NULL,
    location TEXT NOT NULL,
    date_lost DATE NOT NULL,
    description TEXT NOT NULL,

    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Private information
CREATE TABLE public.item_contacts 
(
    item_id BIGINT PRIMARY KEY
        REFERENCES public.lost_items(id)
        ON DELETE CASCADE,

    user_id UUID NOT NULL DEFAULT auth.uid()
        REFERENCES auth.users(id),

    student_id TEXT NOT NULL,
    email TEXT NOT NULL
);

-- Enable Row Level Security
ALTER TABLE public.lost_items
ENABLE ROW LEVEL SECURITY;

ALTER TABLE public.item_contacts
ENABLE ROW LEVEL SECURITY;