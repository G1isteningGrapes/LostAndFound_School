# this file will have reused functions used in the GUI part in main.py
import customtkinter as ctk
from .config import GUIcolours, fontSize

def create_entry(parent, label_text, placeholder, row, show = None):
    label = ctk.CTkLabel(
        parent,
        text=label_text,
        font=("Avenir Next W1G", fontSize[1]),
        width = 70,
        text_color=GUIcolours[1],
        bg_color="transparent"
    )
    label.grid(row=row, column=0, padx=20, pady=10)

    entry = ctk.CTkEntry(
        parent,
        placeholder_text=placeholder,
        font=("Avenir Next W1G", fontSize[1]),
        text_color=GUIcolours[1],
        border_color=GUIcolours[1],
        show=show
    )
    entry.grid(row=row, column=1, padx=20, pady=10)

    return entry


def create_button(parent, label_text, command, row, column = 0, columnspan = 1, show = None, colour = 1):
    button = ctk.CTkButton(parent, text= label_text,
                            font=("Avenir Next W1G", fontSize[1]),
                            fg_color = GUIcolours[colour],
                            command = command)

    button.grid(row = row, column=column, padx=20, pady=10, columnspan = columnspan)

    return button

# I want to make create_button and create_label and create_dropdown to make it more modular