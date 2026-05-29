# pyrefly: ignore [missing-import]
import ttkbootstrap as tb # type: ignore

from tkinter import ttk, messagebox

from services.member_service import MemberService

from services.attendance_service import AttendanceService

from services.face_service import FaceService

from tkinter import messagebox



class AttendanceUI:

    def __init__(self, root):

        self.root = root

        self.frame = tb.Frame(
            root,
            padding=20
        )

        self.frame.pack(
            fill="both",
            expand=True
        )

        # TITLE 

        tb.Label(
            self.frame,
            text="Attendance Management",
            font=("Arial", 24, "bold")
        ).pack(pady=20)

        
        # MEMBER SELECTION

        top_frame = tb.Frame(self.frame)

        top_frame.pack(pady=20)

        tb.Label(
            top_frame,
            text="Select Member"
        ).grid(
            row=0,
            column=0,
            padx=10
        )

        self.member_box = ttk.Combobox(
            top_frame,
            width=30,
            state="readonly"
        )

        self.member_box.grid(
            row=0,
            column=1,
            padx=10
        )

        self.load_members()

        # BUTTONS 

        tb.Button(
            top_frame,
            text="Check In",
            bootstyle="success",
            command=self.checkin_member
        ).grid(
            row=0,
            column=2,
            padx=10
        )

        tb.Button(
            top_frame,
            text="Refresh",
            bootstyle="info",
            command=self.load_attendance
        ).grid(
            row=0,
            column=3,
            padx=10
        )

        # TREEVIEW FOR ATTENDANCE DISPLAY

        columns = (
            "Attendance ID",
            "Member Name",
            "Check In",
            "Check Out",
            "Date"
        )

        self.tree = ttk.Treeview(
            self.frame,
            columns=columns,
            show="headings",
            height=15
        )

        for col in columns:

            self.tree.heading(
                col,
                text=col
            )

            self.tree.column(
                col,
                width=220,
                anchor="center"
            )

        self.tree.pack(
            fill="both",
            expand=True,
            pady=20
        )

        # CHECKOUT BUTTON

        tb.Button(
            self.frame,
            text="Check Out",
            bootstyle="warning",
            command=self.checkout_member
        ).pack(pady=10)

        tb.Button(
            self.frame,
            text="Face Attendance",
            bootstyle="success",
            command=self.mark_face_attendance
        ).pack(pady=10)

        # LOAD DATA 

        self.load_attendance()

    
    # Load all members into the dropdown so attendance can be recorded
    def load_members(self):
        

        rows = MemberService.get_all_members()

        self.member_data = {}

        member_names = []

        for row in rows:

            member_id = row[0]

            member_name = row[1]

            member_names.append(member_name)

            self.member_data[
                member_name
            ] = member_id

        self.member_box["values"] = member_names

    
    # Function to mark attendance for the current day
    def checkin_member(self):
        

        member_name = self.member_box.get()

        if not member_name:

            messagebox.showwarning(
                "Warning",
                "Select a member"
            )

            return

        member_id = self.member_data[
            member_name
        ]

        AttendanceService.mark_checkin(
            member_id
        )

        messagebox.showinfo(
            "Success",
            "Attendance Marked"
        )

        self.load_attendance()

    
    # Refresh the attendance table with today's records
    def load_attendance(self):
        

        for row in self.tree.get_children():

            self.tree.delete(row)

        rows = AttendanceService.get_today_attendance()

        for row in rows:

            self.tree.insert(
                "",
                "end",
                values=row
            )

    
    # Function to set the checkout time for the selected attendance entry
    def checkout_member(self):

        selected = self.tree.focus()

        if not selected:

            messagebox.showwarning(
                "Warning",
                "Select attendance row"
            )

            return

        values = self.tree.item(
            selected,
            "values"
        )

        attendance_id = values[0]

        AttendanceService.mark_checkout(
            attendance_id
        )

        messagebox.showinfo(
            "Success",
            "Checkout Marked"
        )

        self.load_attendance()

    def mark_face_attendance(self):

        member_name = (
            FaceService.recognize_and_mark_attendance()
        )

        if member_name:

            messagebox.showinfo(

                "Attendance Marked",

                f"{member_name} marked present"
            )

            self.load_attendance()

        else:

            messagebox.showwarning(

                "Not Recognized",

                "Face not matched"
            )