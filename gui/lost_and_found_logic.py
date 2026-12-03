# Logic: takes the data from the GUI dropdowns, sorts it, and stores it.
from database.database import get_item_types, get_locations
from database.authentication import register_user, authenticate_user
from database.reports import submit_report, get_reports
import uuid
import json
from datetime import datetime

MAX_REPORTS = 100
DATE_FORMAT = "%m/%d/%Y"  
MIN_PASSWORD_LENGTH = 8
MAX_PASSWORD_LENGTH = 50
MIN_STUDENT_ID_LENGTH = 1
MAX_STUDENT_ID_LENGTH = 20
MIN_EMAIL_LENGTH = 4
MAX_EMAIL_LENGTH = 50

MAX_DESCRIPTION_LEN = 50

STATUS_REPORTED = "reported"
STATUS_CLAIMED = "claimed"
STATUS_RETURNED = "returned"

# Item types
VALID_ITEM_TYPES = get_item_types() #fetching from the database
VALID_LOCATION_TYPES = get_locations()

reports = []

ITEM_TYPE_NAMES = {
    value: key
    for key, value in VALID_ITEM_TYPES.items()
}

LOCATION_NAMES = {
    value: key
    for key, value in VALID_LOCATION_TYPES.items()
}

def load_reports():
    return get_reports()
    
def fetch_reports_for_browsing():

    reports = get_reports()

    for report in reports:
        report["item_type"] = ITEM_TYPE_NAMES.get(
            report["item_type_id"], "Unknown"
        )

        report["location"] = LOCATION_NAMES.get(
            report["location_id"], "Unknown"
        )

        # Use the description as the display title
        report["title"] = report["description"]

        if len(report["title"]) > 40:
            report["title"] = report["title"][:37] + "..."

    return reports

def passwordLengthCheck(password):
    if MAX_PASSWORD_LENGTH >= len(password) >= MIN_PASSWORD_LENGTH :
        return True, ""
    return False, f"Passwords must be between {MIN_PASSWORD_LENGTH} and {MAX_PASSWORD_LENGTH} chars"

def passwordMatchCheck(password, confirm_password):
    if password == confirm_password:
        return True, ""
    return False, "Passwords do not match"

def emailCheck(email):
    if email.count('@') == 1 and MAX_EMAIL_LENGTH >= len(email) >= MIN_EMAIL_LENGTH:
        return True, ""
    return False, "not a valid email, must contain '@'"

def studentIdCheck(student_id):
    if MAX_STUDENT_ID_LENGTH >= len(student_id) >= MIN_STUDENT_ID_LENGTH:
        return True, ""
    
    return False, f"student ID must be between {MIN_STUDENT_ID_LENGTH} and {MAX_STUDENT_ID_LENGTH}"


def signUpChecks(student_id, email, password, confirm_password):
    valid, error = emailCheck(email) 
    valid2, error2 = studentIdCheck(student_id)
    valid3, error3 = passwordLengthCheck(password) 
    valid4, error4 = passwordMatchCheck(password, confirm_password) 

    if valid and valid2 and valid3 and valid4:
        return True, ""
    elif not valid:
        return False, error
    elif not valid2:
        return False, error2
    elif not valid3:
        return False, error3
    else:
        return False, error4


def loginChecks(email, password):
    valid, error = emailCheck(email)
    valid2, error2 = passwordLengthCheck(password)
    if valid and valid2:
        return True, ""
    elif not valid:
        return False, error
    else:
        return False, error2


def isValidReport(location, item_type, date_text, description):
    if location not in VALID_LOCATION_TYPES:
        return False, "location is empty"
    if item_type not in VALID_ITEM_TYPES:
        return False, "pick an item type from the list"
    try:
        datetime.strptime(date_text, DATE_FORMAT)
    except ValueError:
        return False, "date must look like MM/DD/YYYY"
    if len(description) > MAX_DESCRIPTION_LEN:
        return False, "description is to long"
    return True, "valid report"

def create_account(user, email, password, password_retry, student_id):
    if user is not None:
        print("Already logged in, please sign out before creating an account")
        return user

    check = signUpChecks(student_id, email, password, password_retry )
    if check:
        response = register_user(email, password, student_id) #only uncomment when there are safeguards and password checking
        if response:
            print("Account created!")
            return response
        else:
            print("Could not create account.")
    else:
        print("Incorrect info")
    return None

def login_user(user, email, password):
    if user is not None:
        print("Already logged in, please sign out before loging in again")
        return user
    check = loginChecks(email, password)
    if check:
        user = authenticate_user(email, password)

        if user:
            print("Login successful!")

            return user
        else:
            print("Login failed, don't have an account? Create one")
    else:
        print("Invalid email / password")

    return None

def generate_reference_code():
    return uuid.uuid4().hex[:8].upper()

def process_report(location, item_type, item_date, description, report_type):

    if not isValidReport(location, item_type, item_date, description):
        return False, "Invalid report information."

    report_type = report_type.lower()

    report_data = {
        "reference_code": generate_reference_code(),
        "description": description,
        "location_id": VALID_LOCATION_TYPES[location],
        "item_type_id": VALID_ITEM_TYPES[item_type],
        "item_date": datetime.strptime(
            item_date, DATE_FORMAT
                                    ).date().isoformat(),
        "report_type": report_type,
        "status": STATUS_REPORTED
    }
    # Submit to Supabase
    response = submit_report(report_data)

    if response:
        reference_code = response[0]["reference_code"]
        return True, f"Report submitted, your refrence code is : {reference_code}"



def getReportById(report_id):
    for report in reports:
        if report["report_id"] == report_id:
            return report
    return None


def searchReportsByCategory(item_type):
    result = []
    for report in reports:
        if report["item_type"] == item_type:
            result.append(report)
    result.sort(key=getDate, reverse=True)
    return result


def findMatches(report_id):
    report = getReportById(report_id)
    if report is None:
        print("Error: no report with that id.")
        return []
    if report["report_type"] == "lost":
        other_type = "found"
    else:
        other_type = "lost"
    result = []
    for other in reports:
        if other["report_type"] == other_type and other["item_type"] == report["item_type"] and other["location"] == report["location"]:
            result.append(other)
    result.sort(key=getDate, reverse=True)
    return result


def submitClaim(report_id, student_id):
    report = getReportById(report_id)
    if report is None:
        print("Error: no report with that id.")
        return None
    if report["report_type"] != "lost":
        print("Error: only a lost item can be claimed.")
        return None
    if report["status"] != STATUS_REPORTED:
        print("Error: this report is already " + report["status"] + ".")
        return None
    report["status"] = STATUS_CLAIMED
    report["claimed_by"] = student_id
    saveReports()
    return report


def markReturned(report_id):
    report = getReportById(report_id)
    if report is None:
        print("Error: no report with that id.")
        return None
    if report["status"] != STATUS_CLAIMED:
        print("Error: only a claimed item can be marked returned.")
        return None
    report["status"] = STATUS_RETURNED
    saveReports()
    return report


reports = None


if __name__ == "__main__":
    print(submitreport("Library", "lost", "Keys", "11/14/2026",
                           "Keychain with a blue tag",))
    print(submitFoundReport("Acadia Library", "found", "Keys", "11/15/2026",
                            "Keys found near the front desk",))
    print(searchReportsByCategory("Keys"))
    print(findMatches(1))
    print(submitClaim(1, "0311732"))
    print(markReturned(1))
    print(reports)
