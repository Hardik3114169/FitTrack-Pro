# pyrefly: ignore [missing-import]
from pandas.core import window
from pandas.core import window
from pandas.core import window
# pyrefly: ignore [missing-import]
import ttkbootstrap as tb
from tkinter import Toplevel
from tkinter import filedialog
from tkinter import messagebox

from PIL import Image
from PIL import ImageTk

from services.settings_service import SettingsService


class SettingsUI:

    def __init__(self, root):

        self.frame = tb.Frame(
            root,
            padding=20
        )

        self.frame.pack(
            fill="both",
            expand=True
        )

        tb.Label(
            self.frame,
            text="Settings",
            font=("Arial", 28, "bold")
        ).pack(
            anchor="w",
            pady=20
        )

        self.create_setting_row(
            "Gym Name",
            self.open_gym_name
        )

        self.create_setting_row(
            "Gym Logo",
            self.open_logo
        )

        self.create_setting_row(
            "GST Number",
            self.open_gst
        )

        self.create_setting_row(
            "Address",
            self.open_address
        )

        self.create_setting_row(
            "Notifications",
            self.open_notifications
        )

    # ======================================================
    # SETTING ROW
    # ======================================================

    def create_setting_row(
        self,
        text,
        command
    ):

        row = tb.Frame(
            self.frame,
            padding=15
        )

        row.pack(
            fill="x",
            pady=5
        )

        tb.Label(
            row,
            text=text,
            font=("Arial", 14)
        ).pack(
            side="left"
        )

        tb.Button(
            row,
            text=">",
            bootstyle="dark",
            command=command
        ).pack(
            side="right"
        )

    # ======================================================
    # GYM NAME
    # ======================================================

    def open_gym_name(self):

        win = Toplevel()

        win.title("Update Gym Name")

        tb.Label(
            win,
            text="New Gym Name"
        ).pack(pady=10)

        entry = tb.Entry(
            win,
            width=40
        )

        entry.pack(pady=10)

        def save():

            SettingsService.update_gym_name(
                entry.get()
            )

            messagebox.showinfo(
                "Success",
                "Gym Name Updated"
            )

            win.destroy()

        tb.Button(
            win,
            text="Save",
            bootstyle="success",
            command=save
        ).pack(pady=20)

    # ======================================================
    # LOGO
    # ======================================================

    def open_logo(self):

        path = filedialog.askopenfilename(

            filetypes=[
                ("Images", "*.png *.jpg *.jpeg")
            ]
        )

        if not path:

            return

        # resize logo
        image = Image.open(path)

        image = image.resize(
            (120, 120)
        )

        save_path = "assets/gym_logo.png"

        image.save(save_path)

        SettingsService.update_logo(
            save_path
        )

        messagebox.showinfo(
            "Success",
            "Logo Updated"
        )

    # ======================================================
    # GST
    # ======================================================

    def open_gst(self):

        win = Toplevel()

        win.title("Update GST")

        tb.Label(
            win,
            text="GST Number"
        ).pack(pady=10)

        entry = tb.Entry(
            win,
            width=40
        )

        entry.pack(pady=10)

        def save():

            SettingsService.update_gst(
                entry.get()
            )

            messagebox.showinfo(
                "Success",
                "GST Updated"
            )

            win.destroy()

        tb.Button(
            win,
            text="Save",
            bootstyle="success",
            command=save
        ).pack(pady=20)

    # ======================================================
    # ADDRESS
    # ======================================================

    def open_address(self):

        win = Toplevel()

        win.title("Update Address")

        tb.Label(
            win,
            text="Gym Address"
        ).pack(pady=10)

        text = tb.Text(
            win,
            width=40,
            height=5
        )

        text.pack(pady=10)

        def save():

            SettingsService.update_address(
                text.get(
                    "1.0",
                    "end"
                )
            )

            messagebox.showinfo(
                "Success",
                "Address Updated"
            )

            win.destroy()

        tb.Button(
            win,
            text="Save",
            bootstyle="success",
            command=save
        ).pack(pady=20)

    # ======================================================
    # NOTIFICATIONS
    # ======================================================

    def open_notifications(self):

        win = Toplevel()

        win.title("Notification Settings")

        settings = SettingsService.get_settings()

        self.expiry_today_var = tb.BooleanVar(
            value=settings[5]
        )

        self.expiry_3days_var = tb.BooleanVar(
            value=settings[6]
        )

        self.expiry_7days_var = tb.BooleanVar(
            value=settings[7]
        )

        self.pending_var = tb.BooleanVar(
            value=settings[8]
        )

        self.birthday_var = tb.BooleanVar(
            value=settings[9]
        )

        self.trainer_var = tb.BooleanVar(
            value=settings[10]
        )

        tb.Checkbutton(
            win,
            text="Expiry Today",
            variable=self.expiry_today_var,
            bootstyle="success-round-toggle"
        ).pack(anchor="w", pady=10, padx=20)

        tb.Checkbutton(
            win,
            text="Expiry In 3 Days",
            variable=self.expiry_3days_var,
            bootstyle="success-round-toggle"
        ).pack(anchor="w", pady=10, padx=20)

        tb.Checkbutton(
            win,
            text="Expiry In 7 Days",
            variable=self.expiry_7days_var,
            bootstyle="success-round-toggle"
        ).pack(anchor="w", pady=10, padx=20)

        tb.Checkbutton(
            win,
            text="Pending Payments",
            variable=self.pending_var,
            bootstyle="success-round-toggle"
        ).pack(anchor="w", pady=10, padx=20)

        tb.Checkbutton(
            win,
            text="Birthday Notifications",
            variable=self.birthday_var,
            bootstyle="success-round-toggle"
        ).pack(anchor="w", pady=10, padx=20)

        tb.Checkbutton(
            win,
            text="Trainer Reminders",
            variable=self.trainer_var,
            bootstyle="success-round-toggle"
        ).pack(anchor="w", pady=10, padx=20)

        tb.Button(
            win,
            text="Save Settings",
            bootstyle="success",
            command=lambda: self.save_notification_settings(win)
        ).pack(pady=20)

    def save_notification_settings(self, win):

        SettingsService.update_notification(
            "expiry_today_notification",
            self.expiry_today_var.get()
        )

        SettingsService.update_notification(
            "expiry_3days_notification",
            self.expiry_3days_var.get()
        )

        SettingsService.update_notification(
            "expiry_7days_notification",
            self.expiry_7days_var.get()
        )

        SettingsService.update_notification(
            "pending_payment_notification",
            self.pending_var.get()
        )

        SettingsService.update_notification(
            "birthday_notification",
            self.birthday_var.get()
        )

        SettingsService.update_notification(
            "trainer_notification",
            self.trainer_var.get()
        )

        messagebox.showinfo(
            "Success",
            "Notification settings saved"
        )

        win.destroy() 