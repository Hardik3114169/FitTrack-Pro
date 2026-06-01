from UI.dashboard_ui import DashboardUI
import ttkbootstrap as tb # type: ignore
from tkinter import messagebox
from database.db import get_connection
from services.auth_service import AuthService
from utils.session import Session
from PIL import Image
from PIL import ImageTk
from services.settings_service import SettingsService
from utils.resource_path import resource_path
import os


# LOGIN UI CLASS

class LoginUI:

    def __init__(self, root):

        self.root = root

        # Create a padded main frame centered in the window
        self.frame = tb.Frame(root, padding=30)
        self.frame.pack(expand=True)

        # Retrieve gym settings to display custom branding on the login screen
        settings = SettingsService.get_settings()
        gym_name = settings[1]
        logo_path = settings[2]

        # ================= LOGO DISPLAY =================
        # If a custom logo exists, open it, resize it, and display it at the top
        if logo_path and os.path.exists(logo_path):
        
            logo_path = resource_path(
                logo_path
            )

            image = Image.open(logo_path)

            image = image.resize((120,120))

            self.logo_image = ImageTk.PhotoImage(image)

            tb.Label(
                self.frame,
                image=self.logo_image
            ).pack(pady=10)


        # ================= LOGIN TITLE =================
    
        tb.Label(
            self.frame,
            text=f"{gym_name} Login",
            font=("Arial", 22, "bold")
        ).pack(pady=20)

        # ================= USERNAME INPUT =================
        tb.Label(self.frame, text="Username").pack()
        self.username_entry = tb.Entry(self.frame, width=30)
        self.username_entry.pack(pady=5)

        # ================= PASSWORD INPUT =================
        tb.Label(self.frame, text="Password").pack()
        
        # Password entry field uses show="*" to hide characters
        self.password_entry = tb.Entry(
            self.frame,
            show="*",
            width=30
        )
        self.password_entry.pack(pady=5)

        # ================= LOGIN BUTTON =================
        tb.Button(
            self.frame,
            text="Login",
            bootstyle="success",
            command=self.login
        ).pack(pady=20)
        

    # LOGIN VALIDATION METHOD 
    def login(self):

        # Fetch inputs from entry fields
        username = self.username_entry.get()
        password = self.password_entry.get()

        # Validate that both fields are filled
        if not username or not password:
            messagebox.showwarning(
                "Warning",
                "Enter username and password"
            )
            return

        # Authenticate via AuthService (checks DB)
        user = AuthService.login(
            username,
            password
        )

        # If authentication succeeds (user is not None)
        if user:

            # Store the current logged-in user ID and role in the global Session object
            Session.current_user = user[0]
            Session.current_role = user[1]

            messagebox.showinfo(
                "Success",
                f"Welcome {user[1]}"
            )

            # Clear out the login UI from the main window
            for widget in self.root.winfo_children():
                widget.destroy()

            # Initialize and load the main Dashboard UI
            DashboardUI(self.root)