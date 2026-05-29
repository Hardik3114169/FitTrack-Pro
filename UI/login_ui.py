from UI.dashboard_ui import DashboardUI
import ttkbootstrap as tb # type: ignore
from tkinter import messagebox
from database.db import get_connection
from services.auth_service import AuthService
from utils.session import Session
from PIL import Image
from PIL import ImageTk
from services.settings_service import SettingsService




class LoginUI:

    def __init__(self, root):

        self.root = root

        self.frame = tb.Frame(root, padding=30)
        self.frame.pack(expand=True)

        settings = SettingsService.get_settings()
        gym_name = settings[1]
        logo_path = settings[2]

        if logo_path:

            image = Image.open(logo_path)

            image = image.resize((120, 120))

            self.logo_image = ImageTk.PhotoImage(image)

            tb.Label(
                self.frame,
                image=self.logo_image
            ).pack(pady=10)

        tb.Label(
            self.frame,
            text=f"{gym_name} Login",
            font=("Arial", 22, "bold")
        ).pack(pady=20)

        tb.Label(self.frame, text="Username").pack()

        self.username_entry = tb.Entry(self.frame, width=30)
        self.username_entry.pack(pady=5)

        tb.Label(self.frame, text="Password").pack()

        self.password_entry = tb.Entry(
            self.frame,
            show="*",
            width=30
        )
        self.password_entry.pack(pady=5)

        tb.Button(
            self.frame,
            text="Login",
            bootstyle="success",
            command=self.login
        ).pack(pady=20)
        
       

    def login(self):

        username = self.username_entry.get()

        password = self.password_entry.get()

        if not username or not password:

            messagebox.showwarning(
                "Warning",
                "Enter username and password"
            )

            return

        user = AuthService.login(
            username,
            password
        )

        if user:

            Session.current_user = user[0]

            Session.current_role = user[1]

            messagebox.showinfo(
                "Success",
                f"Welcome {user[1]}"
            )

            for widget in self.root.winfo_children():
               
                widget.destroy()

            DashboardUI(self.root)

    