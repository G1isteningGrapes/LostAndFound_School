from CTkMenuBar import *
import customtkinter as ctk
from .assets.calendar.ctk_date_picker import CTkDatePicker
from pathlib import Path 
from . import lost_and_found_logic as logic
from .config import GUIcolours, tabOptions 
from database.database import get_item_types, get_locations
from .components import create_entry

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

fontSize = [ 10, 15, 20]
#--------------------------------------------------------------
class AccountWindow(ctk.CTkToplevel):
    def __init__(self, master):
        super().__init__(master)
        self.geometry("400x500")
        self.title("LogIn / Sign up")
        self.configure(fg_color=GUIcolours[0])

        self.transient(master)  # Keeps it associated with the main window

        self.create_frame = ctk.CTkFrame(self, fg_color="transparent", border_width=10, border_color=GUIcolours[1])
        self.create_frame.pack(side = "left", padx=20, pady = 20)

        self.top_title = ctk.CTkLabel(self.create_frame, text="  Create Account ",font=("Avenir Next W1G", fontSize[2]), text_color=GUIcolours[1], bg_color="transparent", height = 20)
        self.top_title.grid(row=0, column=0, padx=20, pady=20, columnspan = 2)

        self.email_entry = create_entry(
            self.create_frame, "School email : ", "example@acadiau.ca", 1)

        self.schoolID_entry = create_entry(
            self.create_frame, "School ID : ", "0123456a", 2)

        self.password_entry = create_entry(
            self.create_frame, "Password : ", "Password", 3,show = "*")

        self.password_retry_entry = create_entry(
            self.create_frame, "Confirm Password : ", "Confirm Password", 4, show = "*")

    #def open_sign_up_frame(self):


class App(ctk.CTk):

    def __init__(self):
        super().__init__()
        self.geometry("500x600")
        self.title("Lost and Found")
        self.configure(fg_color=GUIcolours[0])

        self.menu_bar = CTkMenuBar(master=self,bg_color = GUIcolours[1],height = 30)
        self.menu_bar.add_cascade(tabOptions[0])
        self.menu_bar.add_cascade(tabOptions[1])
        self.menu_bar.add_cascade(tabOptions[2], postcommand = self.open_account_window)


        self.lost_frame = ctk.CTkFrame(self, fg_color="transparent", border_width=10, border_color=GUIcolours[1])
        self.lost_frame.pack(side = "left", padx=20, pady = 20)

        self.top_title = ctk.CTkLabel(self.lost_frame, text="  Lost Report ",font=("Avenir Next W1G", fontSize[2]), text_color=GUIcolours[1], bg_color="transparent", height = 20)
        self.top_title.grid(row=0, column=0, padx=20, pady=20, columnspan = 2)

        self.location_title = ctk.CTkLabel(self.lost_frame, text="  Location : ", font=("Avenir Next W1G", fontSize[1]),text_color=GUIcolours[1], bg_color="transparent", height = 20)
        self.location_title.grid(row=1, column=0, padx=20, pady=20)

        self.loc_optionmenu_var = ctk.StringVar(value = default_location)#                     <-- default location is N/A
        self.location_optmenu = ctk.CTkOptionMenu(self.lost_frame, values= list(locations.keys()),
                                                    font=("Avenir Next W1G", fontSize[1]),
                                                    command= self.locationOM_callback,
                                                    variable=self.loc_optionmenu_var,
                                                    fg_color = GUIcolours[1])
        self.location_optmenu.grid(row=1, column=1, padx=20, pady=20)

        self.item_title = ctk.CTkLabel(self.lost_frame, 
                                       text="  Item : ", 
                                       font=("Avenir Next W1G", fontSize[1]),
                                       text_color=GUIcolours[1], 
                                       bg_color="transparent", 
                                       height = 20)
        self.item_title.grid(row=2, column=0, padx=20, pady=20)

        self.itemmenu_var = ctk.StringVar(value = default_item)#                     <-- default location is N/A
        self.item_optmenu = ctk.CTkOptionMenu(self.lost_frame, values= list(items.keys()),
                                                        command= self.itemOM_callback,
                                                        variable=self.itemmenu_var,
                                                        font=("Avenir Next W1G", fontSize[1]),
                                                        fg_color=GUIcolours[1])
        self.item_optmenu.grid(row=2, column=1, padx=20, pady=20)

        self.date_title = ctk.CTkLabel(self.lost_frame, 
                                       text="  Date : ", 
                                       font=("Avenir Next W1G", fontSize[1]),
                                       text_color=GUIcolours[1], 
                                       bg_color="transparent", 
                                       height = 20)
        self.date_title.grid(row=3, column=0, padx=20, pady=20)

        self.calender = CTkDatePicker(self.lost_frame, fg_color=GUIcolours[1])
        self.calender.set_allow_manual_input(False)
        self.calender.grid(row=3, column=1, padx=20, pady=20)

        self.description_title = ctk.CTkLabel(self.lost_frame, 
                                       text="  Description (Optional) : ", 
                                       font=("Avenir Next W1G", fontSize[1]),
                                       text_color=GUIcolours[1], 
                                       bg_color="transparent", 
                                       height = 20)
        self.description_title.grid(row=4, column=0, padx=20, pady=20)

        self.description_entry = ctk.CTkEntry(self.lost_frame, 
                                       placeholder_text = "MAX 50 char", 
                                       font=("Avenir Next W1G", fontSize[1]),
                                       text_color=GUIcolours[1], 
                                       bg_color="transparent",
                                       border_color = GUIcolours[1],
                                       width = 200,
                                       height = fontSize[1])
        self.description_entry.grid(row=4, column=1, padx=20, pady=20)



        self.submit_button = ctk.CTkButton(self.lost_frame, text="Submit",
                                                    font=("Avenir Next W1G", fontSize[1]),
                                                    fg_color=GUIcolours[1],
                                                    command = self.submit_button_callbck)

        self.submit_button.grid(row=6, column=0, padx=20, pady=10, columnspan = 2)
    

        self.error_message = ctk.CTkLabel(self.lost_frame, text=" ERROR",
                                          font=("Avenir Next W1G", fontSize[1] ),
                                          text_color=GUIcolours[1], 
                                          bg_color="transparent",
                                          height = 20)
        self.error_message.grid(row=7, column=0, padx=20, pady=10, columnspan = 2)


        self.account_window = None # prevents double windows of the account window from happening

    def open_account_window(self):
        if self.account_window is None or not self.account_window.winfo_exists():
            self.account_window = AccountWindow(self)  # create window if its None or destroyed
        else:
            self.account_window.focus()



    def submit_button_callbck(self):
        self.open_account_window() #opens account window
        date = self.calender.get_date()
        print(f"submit button clicked ( date : {date}, location : {self.loc_optionmenu_var}, Item : {self.itemmenu_var} )")
        #logic.submitFoundReport(location, item, found_date, description_entry.get(), email, student_id)

    def locationOM_callback(self, choice):
        print("location clicked:", choice)

    def itemOM_callback(self, choice):
        print("Item:", choice)

      

app = App()
app.mainloop()