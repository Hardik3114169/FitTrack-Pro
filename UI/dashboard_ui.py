import ttkbootstrap as tb # type: ignore
from tkinter import messagebox
from UI.member_ui import MemberUI
from UI.trainer_ui import TrainerUI
from UI.attendance_ui import AttendanceUI
from services.payment_service import PaymentService
from UI.payment_ui import PaymentUI
from services.member_service import MemberService
from UI.membership_plan_ui import MembershipPlanUI
from services.attendance_service import AttendanceService
from UI.workout_ui import WorkoutUI
from UI.diet_ui import DietUI
from services.daily_update_service import DailyUpdateService
from utils.session import Session
from services.notification_service import NotificationService
from UI.report_ui import ReportUI
from services.settings_service import SettingsService
from PIL import Image
from PIL import ImageTk

class DashboardUI:
    

    def __init__(self, root):

        self.root = root

        settings = SettingsService.get_settings()

        gym_name = settings[1]

        self.root.title(gym_name)

        self.main_frame = tb.Frame(root)
        self.main_frame.pack(fill="both", expand=True)

        # ================= SIDEBAR =================

        self.sidebar = tb.Frame(
            self.main_frame,
            width=220,
            bootstyle="dark"
        )

        self.sidebar.pack(side="left", fill="y")

        settings = SettingsService.get_settings()

        gym_name = settings[1]

        logo_path = settings[2]

        # ================= LOGO =================

        if logo_path:

            image = Image.open(logo_path)

            image = image.resize((100, 100))

            self.logo_image = ImageTk.PhotoImage(image)

            tb.Label(
                self.sidebar,
                image=self.logo_image
            ).pack(pady=10)

        # GYM NAME Title
        tb.Label(
            self.sidebar,
            text=gym_name,
            font=("Arial", 20, "bold")
        ).pack(pady=20)
        # ================= SIDEBAR BUTTONS =================
        
        # ======================================================
        # ROLE BASED SIDEBAR
        # ======================================================

        if Session.current_role == "Admin":

            menu_items = [

                ("Dashboard", self.open_dashboard),

                ("Members", self.open_members),

                ("Attendance", self.open_attendance),

                ("Payments", self.open_payments),

                ("Trainers", self.open_trainers),

                ("Membership Plans", self.open_membership_plans),

                ("Workout Plans", self.open_workouts),

                ("Diet Plans", self.open_diets),

                ("Reports", self.open_reports),

                ("Settings", self.open_settings)
            ]

        elif Session.current_role == "Receptionist":

            menu_items = [

                ("Dashboard", self.open_dashboard),

                ("Members", self.open_members),

                ("Attendance", self.open_attendance),

                ("Payments", self.open_payments)
            ]

        elif Session.current_role == "Trainer":

            menu_items = [

                ("Dashboard", self.open_dashboard),

                ("Attendance", self.open_attendance),

                ("Workout Plans", self.open_workouts),

                ("Diet Plans", self.open_diets)
            ]

        else:

            menu_items = []


        # ======================================================
        # CREATE SIDEBAR BUTTONS
        # ======================================================

        for text, command in menu_items:

            tb.Button(
                self.sidebar,
                text=text,
                bootstyle="secondary",
                width=20,
                command=command
            ).pack(pady=10)
        
        # LOGOUT BUTTON
        tb.Button(
            self.sidebar,
            text="Logout",
            bootstyle="danger",
            width=20,
            command=self.logout
        ).pack(side="bottom", pady=20)

        #  CONTENT AREA 

        self.content = tb.Frame(
            self.main_frame,
            padding=20
        )

        self.content.pack(side="right", fill="both", expand=True)
        
        self.open_dashboard()

        # CHECK MEMBERSHIP NOTIFICATIONS

        NotificationService.check_membership_notifications()


    def create_card(self, parent, title, value, row, column):

        card = tb.Frame(
            parent,
            padding=20,
            bootstyle="secondary"
        )

        card.grid(
            row=row,
            column=column,
            padx=20,
            pady=20
        )

        tb.Label(
            card,
            text=title,
            font=("Arial", 14)
        ).pack()

        tb.Label(
            card,
            text=value,
            font=("Arial", 24, "bold")
        ).pack(pady=10)

    def open_members(self):

        for widget in self.content.winfo_children():
            widget.destroy()

        MemberUI(self.content)
        
    def open_trainers(self):

        for widget in self.content.winfo_children():

            widget.destroy()

        TrainerUI(self.content)

    
    # OPEN DASHBOARD

    def open_dashboard(self):

        for widget in self.content.winfo_children():

            widget.destroy()

        tb.Label(
            self.content,
            text="Dashboard",
            font=("Arial", 28, "bold")
        ).pack(anchor="w", pady=10)

        cards_frame = tb.Frame(self.content)

        cards_frame.pack(fill="x", pady=20)


    
        # TOTAL MEMBERS

        self.create_card(
            cards_frame,
            "Total Members",
            MemberService.get_total_members(),
            0,
            0
        )

        # ACTIVE MEMBERS 

        self.create_card(
            cards_frame,
            "Active Members",
            MemberService.get_active_members(),
            0,
            1
        )

        # REVENUE

        self.create_card(
            cards_frame,
            "Today's Revenue",
            f"₹{PaymentService.get_total_revenue()}",
            1,
            0
        )

        # ATTENDANCE

        self.create_card(
            cards_frame,
            "Today's Attendance",
            AttendanceService.get_today_attendance_count(),
            1,
            1
        )

        self.create_card(
            cards_frame,
            "Today New Members",
            DailyUpdateService.get_today_new_members(),
            2,
            0
        )

        self.create_card(
            cards_frame,
            "Expiring Today",
            DailyUpdateService.get_expiring_today(),
            2,
            1
        )
        self.create_card(
            cards_frame,
            "Pending Payments",
            DailyUpdateService.get_pending_payments(),
            3,
            0
        )

        self.create_card(
            cards_frame,
            "Today Payments",
            f"₹{DailyUpdateService.get_today_payments()}",
            3,
            1
        )

        # BIRTHDAY MEMBERS

        birthdays = (
            DailyUpdateService.get_birthday_members()
        )

        birthday_text = "No Birthdays"

        if birthdays:

            birthday_text = "\n".join(
                [
                    member[0]
                    for member in birthdays
                ]
            )

        self.create_card(
            cards_frame,
            "Today's Birthdays",
            birthday_text,
            0,
            2
        )
        # Expired Members         
        self.create_card(
            cards_frame,
            "Expired Members",
            DailyUpdateService.get_expired_members(),
            1,
            2
        )
        
        self.create_card(
            cards_frame,
            "Current Month Revenue",
            f"₹{DailyUpdateService.get_monthly_revenue()}",
            2,
            2
        )
        
    
    def logout(self):

        answer = messagebox.askyesno(
            "Logout",
            "Do you want to logout?"
        )

        if answer:
            self.root.destroy()

    def open_attendance(self):

        for widget in self.content.winfo_children():

            widget.destroy()

        AttendanceUI(self.content)

    # OPEN PAYMENTS

    def open_payments(self):

        for widget in self.content.winfo_children():
            widget.destroy()

        PaymentUI(self.content)

    # OPEN MEMBERSHIP PLANS

    def open_membership_plans(self):

        for widget in self.content.winfo_children():
            widget.destroy()

        MembershipPlanUI(self.content)


    # OPEN WORKOUTS

    def open_workouts(self):

        for widget in self.content.winfo_children():

            widget.destroy()

        WorkoutUI(self.content)


    # OPEN DIETS

    def open_diets(self):

        for widget in self.content.winfo_children():

            widget.destroy()

        DietUI(self.content)


    def open_reports(self):

        for widget in self.content.winfo_children():

            widget.destroy()

        ReportUI(self.content)

    def open_settings(self):

        for widget in self.content.winfo_children():

            widget.destroy()

        from UI.settings_ui import SettingsUI

        SettingsUI(self.content)