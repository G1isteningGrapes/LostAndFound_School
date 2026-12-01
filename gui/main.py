from CTkMenuBar import *
import customtkinter as ctk
from .assets.calendar.ctk_date_picker import CTkDatePicker
from pathlib import Path 
from . import lost_and_found_logic as logic
from .config import GUIcolours, tabOptions, fontSize
from database.database import get_item_types, get_locations
from database.authentication import register_user, login_user
from .components import create_entry, create_button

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
        self.geometry("450x400")
        self.title("Log In / Sign up")
        self.configure(fg_color=GUIcolours[0])
        self.parent = parent

        self.transient(parent)  # Keeps it associated with the main window

        self.main_frame = ctk.CTkFrame(self, fg_color="transparent", border_width=10, border_color=GUIcolours[1])
        self.main_frame.pack(side = "left", padx=20, pady = 20)

        self.current_account_page = None # prevents double windows of the account window from happening
        self.open_sign_up_frame()


    def changeFrame(self, frame, row = 0, col = 0):
        if self.current_account_page is not None:
            self.current_account_page.destroy()

        self.current_account_page = frame(self.main_frame, self, self.parent)
        self.current_account_page.grid(row=row, column=col, sticky="nsew")

        self.main_frame.grid_rowconfigure(row, weight=1)
        self.main_frame.grid_columnconfigure(col, weight=1)

    def open_sign_up_frame(self):
        print("calling sign up frame")
        self.changeFrame(SignUpFrame)
    def open_log_in_frame(self):
        self.changeFrame(LogInFrame) 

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

        self.submit_button = create_button(self, "Create Account", self.create_account, 6, columnspan = 2)

        self.promt_to_login_lable = ctk.CTkLabel(self, text = f"  Already have an account ? ",font=("Avenir Next W1G", fontSize[1]), text_color=GUIcolours[1], bg_color="transparent", height = 20)
        self.promt_to_login_lable.grid(row=7, column=0, padx=20, pady=20)

        self.login_page_button = create_button(self, "Log In", self.rederect_to_login, 7, column =1, colour = 4)
        
    def create_account(self):
        if self.app.current_user is not None:
            print("Already logged in, please sign out before creating an account")
            return

        email = self.email_entry.get()
        password = self.password_entry.get()
        student_id = self.schoolID_entry.get()

        check = logic.signUpChecks(student_id, email, password, self.password_entry.get() )
        if check:
            response = register_user(email, password, student_id) #only uncomment when there are safeguards and password checking
            if response:
                print("Account created!")
            else:
                print("Could not create account.")
        else:
            print("Incorrect info")

    def rederect_to_login(self):
        print("switching to login frame")
        self.window.open_log_in_frame()


       

class LogInFrame(ctk.CTkFrame):
    def __init__(self, parent, window, app):
        super().__init__(parent,  fg_color="transparent", border_width=10, border_color=GUIcolours[1])

        self.app = app
        self.window = window

        self.top_title = ctk.CTkLabel(self, text="  Log into Account ",font=("Avenir Next W1G", fontSize[2]), text_color=GUIcolours[1], bg_color="transparent", height = 20)
        self.top_title.grid(row=0, column=0, padx=20, pady=20, columnspan = 2)

        self.email_entry = create_entry(
            self, "School email : ", "example@acadiau.ca", 1)

        self.schoolID_entry = create_entry(
            self, "Password : ", "Enter Password", 2)
        
        self.login_button = create_button(self, "Log In", self.login_user, 3, columnspan = 2)

        self.promt_to_signup_lable = ctk.CTkLabel(self, text = f"  Don't have an account ? ",font=("Avenir Next W1G", fontSize[1]), text_color=GUIcolours[1], bg_color="transparent", height = 20)
        self.promt_to_signup_lable.grid(row=7, column=0, padx=20, pady=20)

        self.signup_page_button = create_button(self, "Sign Up", self.rederect_to_signup, 7, column =1, colour = 4)

        #log in button
    def login_user(self):
        email = self.email_entry.get()
        password = self.password_entry.get()

        check = logic.loginChecks(email, password)
        if check:
            user = login_user(email, password)

            if user:
                print("Login successful!")

                self.app.current_user = user 
                self.destroy()
            else:
                print("Login failed, don't have an account? Create one")
        else:
            print("Invalid email / password")
    def rederect_to_signup(self):
        print("switching to sign up frame")
        self.window.open_sign_up_frame()


class SignedInFrame(ctk.CTkFrame):
    def __init__(self, parent, window, app):
        super().__init__(parent,  fg_color="transparent", border_width=10, border_color=GUIcolours[1])

        self.app = app

        self.email = "** to be replaced **"

        self.top_title = ctk.CTkLabel(self, text = f"  You are currently signed in as {self.email} ",font=("Avenir Next W1G", fontSize[2]), text_color=GUIcolours[1], bg_color="transparent", height = 20)
        self.top_title.grid(row=0, column=0, padx=20, pady=20, columnspan = 2)

        #sign out button


class App(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.current_user = None # current user

        self.account_window = None
        self.current_page = None # prevents double windows of the account window from happening

        self.geometry("500x600")
        self.title("Lost and Found")
        self.configure(fg_color=GUIcolours[0])

        self.menu_bar = CTkMenuBar(master=self,bg_color = GUIcolours[1],height = 30)

        self.main_container = ctk.CTkFrame(self, fg_color = "transparent")
        self.main_container.pack(fill="both", expand=True)

        self.menu_bar.add_cascade(tabOptions[0], postcommand = self.changeToSubmitFrame)
        self.menu_bar.add_cascade(tabOptions[1], postcommand = self.changeToBrowseFrame)
        self.menu_bar.add_cascade(tabOptions[2], postcommand = self.open_account_window)


        
        self.changeFrame(SubmitReportFrame, "Lost")

       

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

        self.top_title = ctk.CTkLabel(self, text = "  Browse Reports ",font=("Avenir Next W1G", fontSize[2]), text_color=GUIcolours[1], bg_color="transparent", height = 20)
        self.top_title.grid(row=0, column=0, padx=20, pady=20, columnspan = 2)

        # add search bar
        # populates with more frames of the existing reports in the database, I need to add a EntryReportFrame that just lists the refrence code, location, item type, date lost, date reported
        # i'll sort them by pages storing a few per page




class SubmitReportFrame(ctk.CTkFrame):
    def __init__(self, parent, app, report_type):
        super().__init__(parent,  fg_color="transparent", border_width=10, border_color=GUIcolours[1])

        self.app = app#used for calling functions that live in the App class

        self.top_title = ctk.CTkLabel(self, text = f"  {report_type} Report ",font=("Avenir Next W1G", fontSize[2]), text_color=GUIcolours[1], bg_color="transparent", height = 20)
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



        self.submit_button = ctk.CTkButton(self, text="Submit",
                                                    font=("Avenir Next W1G", fontSize[1]),
                                                    fg_color=GUIcolours[1],
                                                    command = self.submit_button_callbck)

        self.submit_button.grid(row=6, column=0, padx=20, pady=10, columnspan = 2)
    

        self.error_message = ctk.CTkLabel(self, text=" ERROR",
                                          font=("Avenir Next W1G", fontSize[1] ),
                                          text_color=GUIcolours[1], 
                                          bg_color="transparent",
                                          height = 20)
        self.error_message.grid(row=7, column=0, padx=20, pady=10, columnspan = 2)

    def submit_button_callbck(self):
        
        date = self.calender.get_date()
        location = self.loc_optionmenu_var.get()
        item = self.itemmenu_var.get()
        description = self.description_entry.get()
        print(f"submit button clicked ( date : {date}, location : {location}, Item : {item} ), Description : {description}")
        #logic.submitFoundReport(location, item, found_date, description_entry.get(), email, student_id)

        if self.valid_report():
            if self.app.current_user is None:
                self.app.open_account_window() #prompts user to login in order to submit a report
            else:
                print("User is logged in!")
        else:
            print("invalid report")
            

    def locationOM_callback(self, choice):
        print("location clicked:", choice)

    def itemOM_callback(self, choice):
        print("Item:", choice)
    def error_message_callback(self):
        print("")
    def valid_report(self):
        location = self.loc_optionmenu_var.get()
        item_type = self.itemmenu_var.get()
        date = self.calender.get_date()
        description =  self.description_entry.get()

        return logic.isValidReport(location, item_type, date, description)



      

app = App()
app.mainloop()