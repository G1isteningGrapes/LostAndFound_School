from database.database import supabase
from database.authentication import authenticate_user

# Enter your test account details
email = "test1@acadiau.ca"   # this is real credentials inside the database
password = "12345678"  # this is the generated password

# Log in first
user = authenticate_user(email, password)

if user:
    try:
        response = (
            supabase.table("reported_items")
            .select("id")
            .limit(1)
            .execute()
        )

        print("Database access successful!")
        print(response.data)

    except Exception as error:
        print("Database access failed:")
        print(error)

else:
    print("Could not authenticate.")