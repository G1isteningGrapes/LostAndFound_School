from .database import supabase

def submit_report(report_data):

    try:
        response = (
            supabase.table("reported_items")
            .insert(report_data)
            .execute()
        )

        return response.data

    except Exception as error:
        print("Report submission failed:", error)
        return None


def get_reports():
    try:
        response = (
            supabase.table("reported_items")
            .select(
                "id, reference_code, description, location_id, "
                "item_type_id, item_date, report_type, status, created_by"
            )
            .order("item_date", desc=True)
            .execute()
        )
        return response.data

    except Exception as error:
        print("Could not retrieve reports:", error)
        return []
