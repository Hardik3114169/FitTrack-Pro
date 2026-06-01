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
from UI.assignment_ui import AssignmentUI
from UI.settings_ui import SettingsUI
import os
from utils.resource_path import resource_path


# DASHBOARD UI CLASS
class DashboardUI:
    
    def __init__(self, root):
        self.root = root

        # Fetch basic gym settings like the gym name to display in the window title
        settings = SettingsService.get_settings()
        gym_name = settings[1]
        self.root.title(gym_name)

        # Create the main container frame that will hold the sidebar and the content area
        self.main_frame = tb.Frame(root)
        self.main_frame.pack(fill="both", expand=True)



        # ================= SIDEBAR =================
        # The sidebar on the left side used for navigation menus
        self.sidebar = tb.Frame(
            self.main_frame,
            width=220,
            bootstyle="dark"
        )
        self.sidebar.pack(side="left", fill="y")

        # Refetch settings to get logo details
        settings = SettingsService.get_settings()
        gym_name = settings[1]
        logo_path = settings[2]



        # ================= LOGO =================
        # If a custom logo exists, load, resize, and display it at the top of the sidebar
        if logo_path:
            resolved_path = resource_path(logo_path)
            if not os.path.exists(resolved_path):
                resolved_path = logo_path
            
            if os.path.exists(resolved_path):
                try:
                    image = Image.open(resolved_path)
                    image = image.resize((100, 100))
                    self.logo_image = ImageTk.PhotoImage(image)
                    tb.Label(
                        self.sidebar,
                        image=self.logo_image
                    ).pack(pady=10)
                except Exception as e:
                    print("Error loading logo image:", e)



        # ================= GYM NAME TITLE =================
        # Display the gym name prominently below the logo
        tb.Label(
            self.sidebar,
            text=gym_name,
            font=("Arial", 20, "bold")
        ).pack(pady=20)



        # ================= SIDEBAR BUTTONS =================
        
        # ROLE BASED SIDEBAR
        if Session.current_role == "Admin": # if the role is admin then show all the menu items
            menu_items = [
                ("Dashboard", self.open_dashboard),
                ("Members", self.open_members),
                ("Attendance", self.open_attendance),
                ("Payments", self.open_payments),
                ("Trainers", self.open_trainers),
                ("Membership Plans", self.open_membership_plans),
                ("Workout Plans", self.open_workouts),
                ("Diet Plans", self.open_diets),
                ("Assignments", self.open_assignments),
                ("Reports", self.open_reports),
                ("AI Assistant", self.open_chatbot),
                ("Settings", self.open_settings)
            ]
        elif Session.current_role == "Receptionist": # if the role is receptionist then show only limited menu items
            menu_items = [
                ("Dashboard", self.open_dashboard),
                ("Members", self.open_members),
                ("Attendance", self.open_attendance),
                ("Payments", self.open_payments)
            ]
        elif Session.current_role == "Trainer": # if the role is trainer then show only limited menu items
            menu_items = [
                ("Dashboard", self.open_dashboard),
                ("Attendance", self.open_attendance),
                ("Workout Plans", self.open_workouts),
                ("Diet Plans", self.open_diets),
                ("Assignments", self.open_assignments)
            ]
        else:
            menu_items = [] # if the role is neither admin, receptionist, nor trainer then show no menu items


        # CREATE SIDEBAR BUTTONS
        for text, command in menu_items:
            tb.Button(
                self.sidebar,
                text=text,
                bootstyle="secondary",
                width=20,
                command=command
            ).pack(pady=10)
        

        # ================= LOGOUT BUTTON =================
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
        
        # Load the default dashboard view upon initialization
        self.open_dashboard()

        # ================= CHECK MEMBERSHIP NOTIFICATIONS =================
    
        NotificationService.check_membership_notifications() # Trigger any pending background notifications



    # HELPER FUNCTION TO CREATE SUMMARY CARDS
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

    # ======================================================
    # NAVIGATION METHODS
    # These methods destroy the current widgets in the content area 
    # and instantiate the new UI classes requested by the user.
    # ======================================================

    def open_members(self):
        for widget in self.content.winfo_children():
            widget.destroy()
        MemberUI(self.content)
        
    def open_trainers(self):
        for widget in self.content.winfo_children():
            widget.destroy()
        TrainerUI(self.content)
    

    # OPEN DASHBOARD (HOME SCREEN)
    
    def open_dashboard(self):
        for widget in self.content.winfo_children():
            widget.destroy()

        tb.Label(
            self.content,
            text="Dashboard",
            font=("Arial", 28, "bold")
        ).pack(anchor="w", pady=10)

        # Frame to hold the grid of summary cards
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

        # TOTAL REVENUE
        self.create_card(
            cards_frame,
            "Total Revenue",
            f"₹{PaymentService.get_total_revenue()}",
            1,
            0
        )

        # TODAY'S ATTENDANCE
        self.create_card(
            cards_frame,
            "Today's Attendance",
            AttendanceService.get_today_attendance_count(),
            1,
            1
        )

        # NEW MEMBERS TODAY
        self.create_card(
            cards_frame,
            "Today New Members",
            DailyUpdateService.get_today_new_members(),
            2,
            0
        )

        # MEMBERSHIPS EXPIRING TODAY
        self.create_card(
            cards_frame,
            "Expiring Today",
            DailyUpdateService.get_expiring_today(),
            2,
            1
        )
        
        # MEMBERS WITH PENDING PAYMENTS
        self.create_card(
            cards_frame,
            "Pending Payments",
            DailyUpdateService.get_pending_payments(),
            3,
            0
        )

        # PAYMENTS RECEIVED TODAY
        self.create_card(
            cards_frame,
            "Today Payments",
            f"₹{DailyUpdateService.get_today_payments()}",
            3,
            1
        )

        # ================= BIRTHDAY MEMBERS =================
        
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
        
        # EXPIRED MEMBERS
        self.create_card(
            cards_frame,
            "Expired Members",
            DailyUpdateService.get_expired_members(),
            1,
            2
        )
        
        # REVENUE FOR THE CURRENT MONTH
        self.create_card(
            cards_frame,
            "Current Month Revenue",
            f"₹{DailyUpdateService.get_monthly_revenue()}",
            2,
            2
        )
        

    # LOGOUT METHOD

    def logout(self):
        answer = messagebox.askyesno(
            "Logout",
            "Do you want to logout?"
        )
        if answer:
            self.root.destroy()


    
    # Attendance screen
    def open_attendance(self):
        for widget in self.content.winfo_children():
            widget.destroy()
        AttendanceUI(self.content)


    # Payments screen

    def open_payments(self):
        for widget in self.content.winfo_children():
            widget.destroy()
        PaymentUI(self.content)


    # Membership plans screen

    def open_membership_plans(self):
        for widget in self.content.winfo_children():
            widget.destroy()
        MembershipPlanUI(self.content)

    # Workout screen

    def open_workouts(self):
        for widget in self.content.winfo_children():
            widget.destroy()
        WorkoutUI(self.content)


    # Diet screen

    def open_diets(self):
        for widget in self.content.winfo_children():
            widget.destroy()
        DietUI(self.content)

    # Reports screen

    def open_reports(self):
        for widget in self.content.winfo_children():
            widget.destroy()
        ReportUI(self.content)

    # Settings screen

    def open_settings(self):
        for widget in self.content.winfo_children():
            widget.destroy()
        
        SettingsUI(self.content)

    # Chatbot screen
    
    def open_chatbot(self):
        for widget in self.content.winfo_children():
            widget.destroy()
        from UI.chatbot_ui import ChatbotUI
        ChatbotUI(self.content)


    def open_assignments(self):

        for widget in self.content.winfo_children():
            widget.destroy()

        AssignmentUI(
            self.content
        )