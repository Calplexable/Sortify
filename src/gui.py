import customtkinter as ctk
from sorter import sort_by_type, sort_by_date
from tkinter import filedialog

def choose_folder():
    folder = filedialog.askdirectory()
    folder_var.set(folder)

def run_sort():
    folder = folder_var.get()
    if mode_var.get() == "type":
        sort_by_type(folder)
    else:
        sort_by_date(folder)

app = ctk.CTk()
app.title("Sortify")

folder_var = ctk.StringVar()
mode_var = ctk.StringVar(value="type")

ctk.CTkLabel(app, text="Select Folder").pack(pady=5)
ctk.CTkButton(app, text="Browse", command=choose_folder).pack(pady=5)
ctk.CTkRadioButton(app, text="By Type", variable=mode_var, value="type").pack()
ctk.CTkRadioButton(app, text="By Date", variable=mode_var, value="date").pack()
ctk.CTkButton(app, text="Sort Now", command=run_sort).pack(pady=10)

app.mainloop()
