
import customtkinter as ctk
from ui import create_ui

# Appearance
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

# Main Window
app = ctk.CTk()
app.title("Calculator")
app.geometry("400x600+400+50")
app.resizable(False, False)

create_ui(app)

app.mainloop()
