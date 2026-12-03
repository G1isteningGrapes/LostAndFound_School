from CTkMenuBar import *
import customtkinter as ctk
from .assets.calendar.ctk_date_picker import CTkDatePicker
from pathlib import Path 
from . import lost_and_found_logic as logic
from .config import GUIcolours, tabOptions, fontSize, report_types 
from database.database import get_item_types, get_locations
#from database.authentication import register_user, authenticate_user
from .components import create_entry, create_button, create_label

#----dealing with the fonts---------------------------
FONT_PATH = Path(__file__).parent / "assets" / "fonts" / "Avenir-Next-Demi.otf"
ctk.FontManager.load_font(str(FONT_PATH))
assert FONT_PATH.exists(), f"Font not found: {FONT_PATH}"

#------Variables-----------------------------------------------

GUIcolours =   GUIcolours
locations = get_locations()
items =     get_item_types()
tabOptions = tabOptions

default_location = 'Other'
default_item = 'Other'
date = "N/A"

#--------------------------------------------------------------
class AccountWindow(ctk.CTkToplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.geometry("450x480")
        self.title("Log In / Sign up")
        self.configure(fg_color=GUIcolours[0])
        self.parent = parent

        self.transient(parent)  # Keeps it associated with the main window

        self.main_frame = ctk.CTkFrame(self, fg_color="transparent", border_width=10, border_color=GUIcolours[1])
        self.main_frame.pack(side = "left", padx=20, pady = 20)

        self.current_account_page = None # prevents double windows of the account window from happening
        self.open_first_frame_checks()


    def changeFrame(self, frame, row = 0, col = 0):
        if self.current_account_page is not None:
            self.current_account_page.destroy()

        self.current_account_page = frame(self.main_frame, self, self.parent)
        self.current_account_page.grid(row=row, column=col, sticky="nsew")

        self.main_frame.grid_rowconfigure(row, weight=1)
        self.main_frame.grid_columnconfigure(col, weight=1)

    def open_first_frame_checks(self):
        if self.parent.current_user is None:
            self.open_sign_up_frame()
        else:
            self.open_signed_in_frame()

    def open_sign_up_frame(self):
        print("calling sign up frame")
        self.changeFrame(SignUpFrame)
    def open_log_in_frame(self):
        self.changeFrame(LogInFrame) 
    def open_signed_in_frame(self):
        self.changeFrame(SignedInFrame) 


class SignUpFrame(ctk.CTkFrame):
    def __init__(self, parent, window, app):
        super().__init__(parent,  fg_color="transparent", border_width=10, border_color=GUIcolours[1])
        self.app = app
        self.window = window

        self.top_title = ctk.CTkLabel(self, text="  Create Account ",font=("Avenir Next W1G", fontSize[2]), text_color=GUIcolours[1], bg_color="transparent", height = 20)
        self.top_title.grid(row=0, column=0, padx=20, pady=20, columnspan = 2)

        self.email_entry = create_entry(
            self, "School email : ", "example@acadiau.ca", 1)

        self.schoolID_entry = create_entry(
            self, "School ID : ", "0123456a", 2)

        self.password_entry = create_entry(
            self, "Password : ", "Password", 3,show = "*")

        self.password_retry_entry = create_entry(
            self, "Confirm Password : ", "Confirm Password", 4, show = "*")

        self.error_message = ctk.CTkLabel(self, text="",
                                          font=("Avenir Next W1G", fontSize[1] ),
                                          text_color=GUIcolours[3], 
                                          bg_color="transparent",
                                          height = 20)
        self.error_message.grid(row=5, column=0, padx=20, pady=10, columnspan = 2)

        self.create_account_button = create_button(self, "Create Account", self.create_account, 6, columnspan = 2)

        self.promt_to_login_lable = ctk.CTkLabel(self, text = f"  Already have an account ? ",font=("Avenir Next W1G", fontSize[1]), text_color=GUIcolours[1], bg_color="transparent", height = 20)
        self.promt_to_login_lable.grid(row=7, column=0, padx=20, pady=20)

        self.login_page_button = create_button(self, "Log In", self.redirect_to_login, 7, column =1, colour = 4,text_colour = 1)
        
    def create_account(self):
        user = self.app.current_user
        email = self.email_entry.get()
        password = self.password_entry.get()
        password_retry = self.password_retry_entry.get()
        student_id = self.schoolID_entry.get()

        valid, error_message = logic.signUpChecks(student_id, email, password, password_retry )

        if valid:
            self.create_account_button.configure(state ="disabled")
            self.app.current_user = logic.create_account(user, email, password, password_retry, student_id)
            #self.create_account_button.configure(state ="normal")
            self.window.open_signed_in_frame()
        else:
            self.error_message_change(error_message)

    def redirect_to_login(self):
        print("switching to login frame")
        self.window.open_log_in_frame()
    def error_message_change(self, error):
        self.error_message.configure(text = f"ERROR : {error}")
        self.error_message.update()


       

class LogInFrame(ctk.CTkFrame):
    def __init__(self, parent, window, app):
        super().__init__(parent,  fg_color="transparent", border_width=10, border_color=GUIcolours[1])

        self.app = app
        self.window = window

        self.top_title = ctk.CTkLabel(self, text="  Log into Account ",font=("Avenir Next W1G", fontSize[2]), text_color=GUIcolours[1], bg_color="transparent", height = 20)
        self.top_title.grid(row=0, column=0, padx=20, pady=20, columnspan = 2)

        self.email_entry = create_entry(
            self, "School email : ", "example@acadiau.ca", 1)

        self.password_entry = create_entry(  self, "Password : ", "Enter Password", 2, show = '*')

        self.error_label = ctk.CTkLabel(self, text="",
                                          font=("Avenir Next W1G", fontSize[1] ),
                                          text_color=GUIcolours[3], 
                                          bg_color="transparent",
                                          height = 20)
        self.error_label.grid(row=3, column=0, padx=20, pady=10, columnspan = 2)
        
        self.login_button = create_button(self, "Log In", self.login_user, 4, columnspan = 2)


        self.promt_to_signup_lable = ctk.CTkLabel(self, text = f"  Don't have an account ? ",font=("Avenir Next W1G", fontSize[1]), text_color=GUIcolours[1], bg_color="transparent", height = 20)
        self.promt_to_signup_lable.grid(row=5, column=0, padx=20, pady=20)

        self.signup_page_button = create_button(self, "Sign Up", self.rederect_to_signup, 5, column =1, colour = 4, text_colour= 1)

        
    def login_user(self):
        email = self.email_entry.get()
        password = self.password_entry.get()
        valid, error_message = logic.loginChecks(email, password)
        if not valid:
            self.error_message_change(error_message)
            return
        self.login_button.configure(state="disabled")
        self.app.current_user = logic.login_user(self.app.current_user, email, password)
        if self.app.current_user is not None:
            self.window.open_signed_in_frame()
        else: 
            self.login_button.configure(state="normal")
            self.error_message_change("incorrect email or password")
            
    def rederect_to_signup(self):
        print("switching to sign up frame")
        self.window.open_sign_up_frame()

    def error_message_change(self, error):
        self.error_label.configure(text = f"ERROR : {error}")
        self.error_label.update()


class SignedInFrame(ctk.CTkFrame):
    def __init__(self, parent, window, app):
        super().__init__(parent,  fg_color="transparent", border_width=10, border_color=GUIcolours[1])

        self.app = app 
        self.log_out_tries = 0
        self.email = "** to be replaced **"
        self.window = window

        self.top_title = ctk.CTkLabel(self, text = f"  You are currently signed in as {self.email} ",font=("Avenir Next W1G", fontSize[1]), text_color=GUIcolours[1], bg_color="transparent", height = 20)
        self.top_title.grid(row=0, column=0, padx=20, pady=20, columnspan = 2)
        self.last_chance_title = ctk.CTkLabel(self, text = "", font=("Avenir Next W1G", fontSize[2]), text_color=GUIcolours[3], bg_color="transparent", height = 20)
        self.last_chance_title.grid(row=1, column=0, padx=20, pady=20, columnspan = 2)
        self.log_out_button = create_button(self, "Log Out", self.log_out_button_callback, 2, colour= 3, text_colour= 0, columnspan = 2)

    def log_out_button_callback(self):
        if self.log_out_tries > 0:
            self.app.logout()
            self.log_out_tries = 0
            self.window.open_first_frame_checks()
        else:
            self.last_chance_title.configure(text = "  Are you sure you want to Log out ? ")
            self.log_out_tries += 1

        #sign out button
class LogOutFrame(ctk.CTkFrame):
    def __init__(self, parent, window, app):
        super().__init__(parent,  fg_color="transparent", border_width=10, border_color=GUIcolours[1])

        self.app = app
        self.app.current_user = user 

        self.email = "** to be replaced **"

        self.top_title = ctk.CTkLabel(self, text = f"  You are currently signed in as {self.email} ",font=("Avenir Next W1G", fontSize[2]), text_color=GUIcolours[1], bg_color="transparent", height = 20)
        self.top_title.grid(row=0, column=0, padx=20, pady=20, columnspan = 2)
        self.top_title = ctk.CTkLabel(self, text = f"  Are you sure you want to Log out ",font=("Avenir Next W1G", fontSize[2]), text_color=GUIcolours[3], bg_color="transparent", height = 20)
        self.top_title.grid(row=1, column=0, padx=20, pady=20, columnspan = 2)

        self.log_out_button = create_button(self, "Log Out", self.app.logout, 2, colour = 3)

class App(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.current_user = None # current user

        self.account_window = None
        self.current_page = None # prevents double windows of the account window from happening

        self.geometry("600x600")
        self.title("Lost and Found")
        self.configure(fg_color=GUIcolours[0])

        self.menu_bar = CTkMenuBar(master=self,bg_color = GUIcolours[1],height = 30)

        self.main_container = ctk.CTkFrame(self, fg_color = "transparent")
        self.main_container.pack(fill="both", expand=True)

        self.menu_bar.add_cascade(tabOptions[0], postcommand = self.changeToSubmitFrame, text_color= GUIcolours[0])
        self.menu_bar.add_cascade(tabOptions[1], postcommand = self.changeToBrowseFrame, text_color= GUIcolours[0])
        self.menu_bar.add_cascade(tabOptions[2], postcommand = self.open_account_window, text_color= GUIcolours[0])
        self.menu_bar.add_cascade(tabOptions[3], postcommand = self.open_account_window, text_color= GUIcolours[4])

        
        self.changeFrame(SubmitReportFrame, "Lost")

    def logout(self):
        if logic.logout():
            self.current_user = None

            # Return to the submission page
            print("User logged out.")    

    def open_account_window(self):
        if self.account_window is None or not self.account_window.winfo_exists():
            self.account_window = AccountWindow(self)  # create window if its None or destroyed
        else:
            self.account_window.focus()

    def changeToBrowseFrame(self):
        self.changeFrame(BrowseReportFrame)
        print("changing to browsin")

    def changeToSubmitFrame(self):
        self.changeFrame(SubmitReportFrame, "Lost")
        print("changing to submiting report")

    def changeFrame(self, frame, arg = None, row = 0, col = 0):
        if self.current_page is not None:
            self.current_page.destroy()

        if arg is None:
            self.current_page = frame(self.main_container, self)
        else:
            self.current_page = frame(self.main_container, self, arg)
        self.current_page.grid(row=row, column=col, sticky="nsew")

        self.main_container.grid_rowconfigure(row, weight=1)
        self.main_container.grid_columnconfigure(col, weight=1)



class BrowseReportFrame(ctk.CTkFrame):
    def __init__(self, parent, app):
        super().__init__(parent,  fg_color="transparent", border_width=10, border_color=GUIcolours[1])

        self.app = app
        self.app.configure(geometry = "600x600")

        # Retrieve reports once when the page opens
        self.all_reports = logic.fetch_reports_for_browsing()

        self.top_title = ctk.CTkLabel(self, text="Browse Reports",font=("Avenir Next W1G", fontSize[2]),text_color=GUIcolours[1],height=20)
        self.top_title.grid(row=0, column=0, padx=20, pady=20, columnspan=2)


        # Search bar
        self.search_entry = ctk.CTkEntry(self,placeholder_text="Search descriptions or reference codes...",text_color=GUIcolours[1])

        self.search_entry.grid(row=1, column=0, padx=20, pady=10, sticky="ew", columnspan=2)
        self.search_entry.bind("<KeyRelease>", self.filter_reports)

        # Lost / Found filter
        self.type_filter = ctk.CTkOptionMenu(self,values=["All", "Lost", "Found"],command=self.filter_reports,fg_color = GUIcolours[7],font=("Avenir Next W1G", fontSize[1]))
        self.type_filter.grid(row=2, column=0, padx=20, pady=5, sticky="ew")

        # All reports / My reports filter
        self.owner_filter = ctk.CTkOptionMenu(self,values=["All Reports", "My Reports"],command=self.filter_reports,fg_color = GUIcolours[7],font=("Avenir Next W1G", fontSize[1]))
        self.owner_filter.grid(row=2, column=1, padx=20, pady=5, sticky="ew")

        # Location filter
        self.location_filter = ctk.CTkOptionMenu(self,values=["All"] + list(locations.keys()),command=self.filter_reports,fg_color = GUIcolours[7],font=("Avenir Next W1G", fontSize[1]))
        self.location_filter.grid(row=3, column=0, padx=20, pady=5, sticky="ew")

        # Item type filter
        self.item_filter = ctk.CTkOptionMenu(self,values=["All"] + list(items.keys()),command=self.filter_reports,fg_color = GUIcolours[7],font=("Avenir Next W1G", fontSize[1]))
        self.item_filter.grid(row=3, column=1, padx=20, pady=5, sticky="ew")

        # Scrollable reports area
        self.reports_frame = ctk.CTkScrollableFrame(self,fg_color="transparent",border_width=10,border_color=GUIcolours[1])
        self.reports_frame.grid(row=4, column=0, padx=20, pady=20,columnspan=2, sticky="nsew")


        self.grid_columnconfigure((0, 1), weight=1)
        self.grid_rowconfigure(4, weight=1)

        

        self.display_reports(self.all_reports)

        

    def filter_reports(self, selection=None):
        search_text = self.search_entry.get().lower().strip()
        selected_type = self.type_filter.get().lower()
        selected_owner = self.owner_filter.get()
        selected_location = self.location_filter.get()
        selected_item = self.item_filter.get()

        filtered_reports = []

        # Get the currently logged-in user's ID
        current_user_id = (
            self.app.current_user.id
            if self.app.current_user is not None
            else None
        )

        for report in self.all_reports:

            # Search description and reference code
            searchable_text = (
                report.get("description", "") + " " +
                report.get("reference_code", "")
            ).lower()

            if search_text not in searchable_text:
                continue

            # Filter Lost / Found
            if selected_type != "all":
                if report["report_type"].lower() != selected_type:
                    continue

            # Filter reports submitted by current user
            if selected_owner == "My Reports":
                if current_user_id is None:
                    continue

                if report.get("created_by") != current_user_id:
                    continue
            # Location filter
            if selected_location != "All":
                if report.get("location") != selected_location:
                    continue

            # Item type filter
            if selected_item != "All":
                if report.get("item_type") != selected_item:
                    continue

            filtered_reports.append(report)

        self.display_reports(filtered_reports)

    def display_reports(self, reports):

        # Remove previously displayed reports
        for widget in self.reports_frame.winfo_children():
            widget.destroy()

        if not reports:
            no_results = ctk.CTkLabel(
                self.reports_frame,
                text="No matching reports found."
            )
            no_results.pack(padx=10, pady=20)
            return

        # Display matching reports
        for report in reports:
            entry = EntryFrame(
                self.reports_frame,
                self.app,
                report
            )
            entry.pack(fill="x", padx=10, pady=10)
        
        if not reports:
            ctk.CTkLabel(
                self.reports_frame,
                text="No reports found."
            ).pack(pady=20)
            return


        

class EntryFrame(ctk.CTkFrame):
    def __init__(self, parent, app, report):
        super().__init__(parent,  fg_color="transparent", border_width=5, border_color=GUIcolours[1])

        self.app = app
        report_type =   report["report_type"].capitalize()
        title =         report["title"]
        item_type =     report["item_type"]
        location =      report["location"]
        description =   report["description"]
        item_date =     report["item_date"]
        reference =     report["reference_code"]

        self.label_frame = ctk.CTkFrame(self,fg_color="transparent")
        self.label_frame.pack(pady=10, padx = 10, fill=ctk.X)
        self.title_label = ctk.CTkLabel(self.label_frame,text=title,font=("Avenir Next W1G", fontSize[2]),text_color=GUIcolours[1])
        self.title_label.pack(side=ctk.LEFT, padx=10)

        self.lost_found_label = ctk.CTkLabel(self.label_frame,text= report_type,font=("Avenir Next W1G", fontSize[2]),text_color=GUIcolours[1], fg_color=GUIcolours[7],corner_radius=20)
        self.lost_found_label.pack(side=ctk.RIGHT, padx=10)
        if report_type == "Found":
            self.lost_found_label.configure(text_color=GUIcolours[5], fg_color=GUIcolours[6])

        self.item_type_location_label = ctk.CTkLabel(self,text=f"{item_type} • {location}",font=("Avenir Next W1G", fontSize[1]),text_color=GUIcolours[1])
        self.item_type_location_label.pack(anchor="w", padx=15)

        self.description_label = ctk.CTkLabel(self,text=description,wraplength=320,font=("Avenir Next W1G", fontSize[1]),text_color=GUIcolours[1])
        self.description_label.pack(anchor="w", padx=15)

        self.date_label = ctk.CTkLabel(self,text=f"Item date: {item_date}",font=("Avenir Next W1G", fontSize[0]),text_color=GUIcolours[1])
        self.date_label.pack(anchor="w", padx=15)

        self.reference_label = ctk.CTkLabel(self,text=f"Reference: {reference}",font=("Avenir Next W1G", fontSize[0]),text_color=GUIcolours[1])
        self.reference_label.pack(anchor="w", padx=15, pady=5)





class SubmitReportFrame(ctk.CTkFrame):
    def __init__(self, parent, app, report_type):
        super().__init__(parent,  fg_color="transparent", border_width=10, border_color=GUIcolours[1])

        self.app = app#used for calling functions that live in the App class
        self.report_type = report_type


        self.top_title = ctk.CTkLabel(self, text = f" {self.report_type} Report ",font=("Avenir Next W1G", fontSize[2]), text_color=GUIcolours[1], bg_color="transparent", height = 20)
        self.top_title.grid(row=0, column=0, padx=20, pady=20, columnspan = 2)

        self.location_title = ctk.CTkLabel(self, text="  Location : ", font=("Avenir Next W1G", fontSize[1]),text_color=GUIcolours[1], bg_color="transparent", height = 20)
        self.location_title.grid(row=1, column=0, padx=20, pady=20)

        self.loc_optionmenu_var = ctk.StringVar(value = default_location)#                     <-- default location is N/A
        self.location_optmenu = ctk.CTkOptionMenu(self, values= list(locations.keys()),
                                                    font=("Avenir Next W1G", fontSize[1]),
                                                    command= self.locationOM_callback,
                                                    variable=self.loc_optionmenu_var,
                                                    fg_color = GUIcolours[1])
        self.location_optmenu.grid(row=1, column=1, padx=20, pady=20)

        self.item_title = ctk.CTkLabel(self, 
                                       text="  Item : ", 
                                       font=("Avenir Next W1G", fontSize[1]),
                                       text_color=GUIcolours[1], 
                                       bg_color="transparent", 
                                       height = 20)
        self.item_title.grid(row=2, column=0, padx=20, pady=20)

        self.itemmenu_var = ctk.StringVar(value = default_item)#                     <-- default location is N/A
        self.item_optmenu = ctk.CTkOptionMenu(self, values= list(items.keys()),
                                                        command= self.itemOM_callback,
                                                        variable=self.itemmenu_var,
                                                        font=("Avenir Next W1G", fontSize[1]),
                                                        fg_color=GUIcolours[1])
        self.item_optmenu.grid(row=2, column=1, padx=20, pady=20)


        self.description_title = ctk.CTkLabel(self, 
                                       text="  Description (Optional) : ", 
                                       font=("Avenir Next W1G", fontSize[1]),
                                       text_color=GUIcolours[1], 
                                       bg_color="transparent", 
                                       height = 20)
        self.description_title.grid(row=3, column=0, padx=20, pady=20)

        self.description_entry = ctk.CTkEntry(self, 
                                       placeholder_text = "MAX 50 char", 
                                       font=("Avenir Next W1G", fontSize[1]),
                                       text_color=GUIcolours[1], 
                                       bg_color="transparent",
                                       border_color = GUIcolours[1],
                                       width = 200,
                                       height = fontSize[1])
        self.description_entry.grid(row=3, column=1, padx=20, pady=20)

        
        self.date_title = ctk.CTkLabel(self, 
                                       text="  Date : ", 
                                       font=("Avenir Next W1G", fontSize[1]),
                                       text_color=GUIcolours[1], 
                                       bg_color="transparent", 
                                       height = 20)
        self.date_title.grid(row=4, column=0, padx=20, pady=20)

        self.calender = CTkDatePicker(self, fg_color=GUIcolours[1])
        self.calender.set_allow_manual_input(True)
        self.calender.grid(row=4, column=1, padx=20, pady=20)

    

        self.error_message = ctk.CTkLabel(self, text="",
                                          font=("Avenir Next W1G", fontSize[1] ),
                                          text_color=GUIcolours[3], 
                                          bg_color="transparent",
                                          height = 20)
        self.error_message.grid(row=6, column=0, padx=20, pady=10, columnspan = 2)

        self.report_type_button = ctk.CTkButton(self, text= f"Switch to {self.opposite_report_type()} Report",
                                                    font=("Avenir Next W1G", fontSize[1]),
                                                    text_color = GUIcolours[1],
                                                    fg_color=GUIcolours[4],
                                                    command = self.report_type_button_callback)

        self.report_type_button.grid(row=7, column=0, padx=20, pady=25)

        self.submit_button = ctk.CTkButton(self, text="Submit",
                                                    font=("Avenir Next W1G", fontSize[1]),
                                                    fg_color=GUIcolours[1],
                                                    command = self.submit_button_callbck)

        self.submit_button.grid(row=7, column=1, padx=20, pady=10, columnspan = 2)

        self.grid_columnconfigure((0, 1), weight=1)
        self.grid_rowconfigure(7, weight=1)
        


    def submit_button_callbck(self):
        
        date = self.calender.get_date()
        location = self.loc_optionmenu_var.get()
        item = self.itemmenu_var.get()
        description = self.description_entry.get()
        report_type = self.report_type

        print(f"submit button clicked ( date : {date}, location : {location}, Item : {item} ), Description : {description}")
        valid, error_message = logic.isValidReport(location, item, date, description)

        if valid:
            if self.app.current_user is None:
                self.app.open_account_window() #prompts user to login in order to submit a report
            else:
                print("User is logged in!")
                success, message = logic.process_report( location, item, date, description, report_type)
                print(message)
                self.error_message_change(message, error = False)
        else:
            self.error_message_change(error_message)
    def opposite_report_type(self):
        if self.report_type == report_types[0]:
            return  report_types[1] 
        else:
            return report_types[0] 

    def report_type_button_callback(self):
        self.report_type = self.opposite_report_type()
        self.top_title.configure(text= f"{self.report_type} Report")
        self.report_type_button.configure(text= f"Switch to {self.opposite_report_type()} Report")


    def locationOM_callback(self, choice):
        print("location clicked:", choice)

    def itemOM_callback(self, choice):
        print("Item:", choice)
    def error_message_change(self, error_message, error = True):
        if error:
            self.error_message.configure(text = f"ERROR : {error_message}", text_color = GUIcolours[3])
        else:
            self.error_message.configure(text = f"{error_message}", text_color = GUIcolours[5])
        self.error_message.update()



      

app = App()
app.mainloop()