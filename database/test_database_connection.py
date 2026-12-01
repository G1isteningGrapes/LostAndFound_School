from database import supabase
from authentication import login_user

# Enter your test account details
email = "test1@acadiau.ca"   # using my extra email this will return could not authenticate until you change it to my alt email
password = "12345678# "9X~Ux51M@kDU"  # this is the generated password

# Log in first
user = login_user(email, password)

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