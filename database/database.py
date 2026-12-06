import os
from pathlib import Path
from dotenv import load_dotenv
from supabase import create_client


# Find the project root
PROJECT_ROOT = Path(__file__).resolve().parent.parent
# Load .env from the project root
load_dotenv(PROJECT_ROOT / ".env")
# Load environment variables
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

#checks if the variables are there
if not SUPABASE_URL or not SUPABASE_KEY:
    raise ValueError("Supabase credentials are missing!")



# Connect to Supabase
supabase = create_client(    SUPABASE_URL,  SUPABASE_KEY  )


def get_item_types():
    response = (
        supabase.table("item_types")
        .select("id, name")
        .order("name")
        .execute()  )

    return {
        item["name"]: item["id"]
        for item in response.data}

def get_locations():
    response = (
        supabase.table("locations")
        .select("id, name")
        .order("name")
        .execute()  )
    return {
        location["name"]: location["id"]
        for location in response.data}

def get_report_by_reference(reference_code):
    try:
        response = (
            supabase.table("reported_items")
            .select("reference_code, item_type_id, "
                "location_id, item_date, description, "
                "report_type, status")
            .eq("reference_code", reference_code)
            .execute()
        )

        return response.data

    except Exception as error:
        print("Report lookup failed:", error)
        return None