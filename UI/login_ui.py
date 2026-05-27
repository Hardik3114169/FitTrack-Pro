from UI.dashboard_ui import DashboardUI
import ttkbootstrap as tb # type: ignore
from tkinter import messagebox
from database.db import get_connection

from UI.dashboard_ui import DashboardUI


class LoginUI:
    """Login screen for the FitTrack Pro application."""

    def __init__(self, root):

        self.root = root

        self.frame = tb.Frame(root, padding=30)
        self.frame.pack(expand=True)

        tb.Label(
            self.frame,
            text="FitTrack Pro Login",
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

        conn = get_connection()

        if conn:

            cursor = conn.cursor()

            query = """
                SELECT * FROM users
                WHERE username=%s AND password=%s
            """

            cursor.execute(query, (username, password))

            user = cursor.fetchone()

            conn.close()

            if user:
                self.frame.destroy()
                DashboardUI(self.root)  

            else:
                messagebox.showerror(
                    "Error",
                    "Invalid Username or Password"
                )