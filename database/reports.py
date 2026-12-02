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
            .select("*")
            .execute()
        )

        return response.data

    except Exception as error:
        print("Could not retrieve reports:", error)
        return []
