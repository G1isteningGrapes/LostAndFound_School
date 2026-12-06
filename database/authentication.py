from .database import supabase

def register_user(email, password, student_id):
    try:
        response = supabase.auth.sign_up({
            "email": email,
            "password": password,
            "options": {
                "data": {
                    "student_id": student_id}}
        })

        return response.user

    except Exception as error:
        print("Registration failed:", error)
        return None


def authenticate_user(email, password):
    try:
        response = supabase.auth.sign_in_with_password({
            "email": email,
            "password": password
        })

        print("Login successful!")
        return response.user

    except Exception as error:
        print("Login failed:", error)
        return None

def logout_user():
    try:
        supabase.auth.sign_out({"scope": "local"})
        print("Logout successful!")
        return True

    except Exception as error:
        print("Logout failed:", error)
        return False