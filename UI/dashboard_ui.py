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

class DashboardUI:
    """Main dashboard that links to members, attendance, payments, and reports."""

    def __init__(self, root):

        self.root = root

        self.main_frame = tb.Frame(root)
        self.main_frame.pack(fill="both", expand=True)

        # ================= SIDEBAR =================

        self.sidebar = tb.Frame(
            self.main_frame,
            width=220,
            bootstyle="dark"
        )

        self.sidebar.pack(side="left", fill="y")

        tb.Label(
            self.sidebar,
            text="FitTrack Pro",
            font=("Arial", 20, "bold")
        ).pack(pady=20)

        tb.Button(
            self.sidebar,
            text="Dashboard",
            bootstyle="secondary",
            width=20,
            command=self.open_dashboard
            ).pack(pady=10)

        tb.Button(
            self.sidebar,
            text="Members",
            bootstyle="secondary",
            width=20,
            command=self.open_members
        ).pack(pady=10)

        tb.Button(
            self.sidebar,
            text="Attendance",
            bootstyle="secondary",
            width=20,
            command=self.open_attendance
        ).pack(pady=10)

        tb.Button(
            self.sidebar,
            text="Payments",
            bootstyle="secondary",
            width=20,
            command=self.open_payments
        ).pack(pady=10)

        tb.Button(
            self.sidebar,
            text="Trainers",
            bootstyle="secondary",
            width=20,
            command=self.open_trainers
        ).pack(pady=10)

        tb.Button(
            self.sidebar,
            text="Membership Plans",
            bootstyle="secondary",
            width=20,
            command=self.open_membership_plans
        ).pack(pady=10)

        tb.Button(
            self.sidebar,
            text="Workout Plans",
            bootstyle="secondary",
            width=20,
            command=self.open_workouts
        ).pack(pady=10)

        tb.Button(
            self.sidebar,
            text="Diet Plans",
            bootstyle="secondary",
            width=20,
            command=self.open_diets
        ).pack(pady=10)


        tb.Button(
            self.sidebar,
            text="Reports",
            bootstyle="secondary",
            width=20
        ).pack(pady=10)

        tb.Button(
            self.sidebar,
            text="Settings",
            bootstyle="secondary",
            width=20
        ).pack(pady=10)

        tb.Button(
            self.sidebar,
            text="Logout",
            bootstyle="danger",
            width=20,
            command=self.logout
        ).pack(side="bottom", pady=20)

        # ================= CONTENT AREA =================

        self.content = tb.Frame(
            self.main_frame,
            padding=20
        )

        self.content.pack(side="right", fill="both", expand=True)

        tb.Label(
            self.content,
            text="Dashboard",
            font=("Arial", 28, "bold")
        ).pack(anchor="w", pady=10)

        # ================= CARDS =================

        cards_frame = tb.Frame(self.content)
        cards_frame.pack(fill="x", pady=20)

        self.create_card(
            cards_frame,
            "Total Members",
            MemberService.get_total_members(),
            0,
            0
        )

        self.create_card(
            cards_frame,
            "Active Members",
            MemberService.get_active_members(),
            0,
            1
        )

        self.create_card(
            cards_frame,
            "Today's Revenue",
            f"₹{PaymentService.get_total_revenue()}",
            1,
            0
        )

        self.create_card(
            cards_frame,
            "Today's Attendance",
            AttendanceService.get_today_attendance_count(),
            1,
            1
        )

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

    
    # ======================================================
    # OPEN DASHBOARD
    # ======================================================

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


    
        # ================= TOTAL MEMBERS =================

        self.create_card(
            cards_frame,
            "Total Members",
            MemberService.get_total_members(),
            0,
            0
        )

        # ================= ACTIVE MEMBERS =================

        self.create_card(
            cards_frame,
            "Active Members",
            MemberService.get_active_members(),
            0,
            1
        )

        # ================= REVENUE =================

        self.create_card(
            cards_frame,
            "Today's Revenue",
            f"₹{PaymentService.get_total_revenue()}",
            1,
            0
        )

        # ================= ATTENDANCE =================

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
        # ======================================================
        # BIRTHDAY MEMBERS
        # ======================================================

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

    # ======================================================
    # OPEN PAYMENTS
    # ======================================================

    def open_payments(self):

        for widget in self.content.winfo_children():
            widget.destroy()

        PaymentUI(self.content)

    # ======================================================
    # OPEN MEMBERSHIP PLANS
    # ======================================================

    def open_membership_plans(self):

        for widget in self.content.winfo_children():
            widget.destroy()

        MembershipPlanUI(self.content)


    # ======================================================
    #       OPEN WORKOUTS
    #======================================================

    def open_workouts(self):

        for widget in self.content.winfo_children():

            widget.destroy()

        WorkoutUI(self.content)


    # ======================================================
    # OPEN DIETS
    # ======================================================

    def open_diets(self):

        for widget in self.content.winfo_children():

            widget.destroy()

        DietUI(self.content)