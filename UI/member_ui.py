import ttkbootstrap as tb # type: ignore

from tkinter import ttk, messagebox, filedialog

from tkcalendar import DateEntry # type: ignore

from models.member_model import Member
from services.member_service import MemberService
from services.trainer_service import TrainerService
from datetime import datetime, timedelta
from models.payment_model import Payment
from services.membership_plan_service import MembershipPlanService
from services.payment_service import PaymentService
import os
import shutil
import time
from utils.resource_path import get_writable_path



class MemberUI:
    

    def __init__(self, root):

        self.root = root

        self.selected_member_id = None

        self.membership_fee = 0

        self.photo_path = ""

        # ================= MAIN FRAME =================

        self.frame = tb.Frame(root, padding=20)
        self.frame.pack(fill="both", expand=True)
        # ================= GRID RESPONSIVE =================

        self.frame.grid_columnconfigure(
            0,
            weight=0
        )

        self.frame.grid_columnconfigure(
            1,
            weight=1
        )

        self.frame.grid_columnconfigure(
            2,
            weight=0
        )

        self.frame.grid_columnconfigure(
            3,
            weight=1
        )

        # ================= TITLE =================

        tb.Label(
            self.frame,
            text="Member Management",
            font=("Arial", 24, "bold")
        ).grid(row=0, column=0, columnspan=4, pady=20)

        # ================= FORM =================

        self.entries = {}

        fields = [
            ("Name", 1),
            ("Age", 2),
            ("Phone", 3),
            ("Email", 4),
            ("Address", 5),
            ("Height", 7),
            ("Weight", 8),
            ("Amount", 9)
        ]

        for label, row in fields:

            
            tb.Label(
                self.frame,
                text=label
            ).grid(
                row=row,
                column=0,
                padx=(20, 10),
                pady=6,
                sticky="w"
            )

            entry = tb.Entry(
                self.frame,
                width=25
            )

            entry.grid(
                row=row,
                column=1,
                padx=(0, 20),
                pady=6,
                sticky="ew"
            )

            self.entries[label] = entry

            # ================= DATE OF BIRTH =================
        tb.Label(
                self.frame,
                text="Date of Birth"
            ).grid(
                row=6,
                column=0,
                padx=(20, 10),
                pady=6,
                sticky="w"
            )

        self.dob_entry = DateEntry(
                self.frame,
                width=23
            )

        self.dob_entry.grid(
                row=6,
                column=1,
                padx=(0, 20),
                pady=6,
                sticky="ew"
            )
            
        # ================= BMI =================

        tb.Label(
            self.frame,
            text="BMI"
        ).grid(
            row=1,
            column=2,
            padx=(20, 10),
            pady=6,
            sticky="w"
        )

        self.bmi_label = tb.Label(
            self.frame,
            text="0.00",
            font=("Arial", 12, "bold")
        )

        self.bmi_label.grid(
            row=1,
            column=3,
            padx=(0, 20),
            pady=6,
            sticky="w"
        )

        # ================= GENDER =================

        tb.Label(
            self.frame,
            text="Gender"
        ).grid(
            row=2,
            column=2,
            padx=(20, 10),
            pady=6,
            sticky="w"
        )

        self.gender_box = ttk.Combobox(
            self.frame,
            values=["Male", "Female", "Other"],
            width=27,
            state="readonly"
        )

        self.gender_box.grid(
            row=2,
            column=3,
            padx=(0, 20),
            pady=6,
            sticky="ew"
        )

        # ================= MEMBERSHIP PLAN =================

        tb.Label(
            self.frame,
            text="Membership Plan"
        ).grid(
            row=3,
            column=2,
            padx=(20, 10),
            pady=6,
            sticky="w"
        )

        self.plan_box = ttk.Combobox(
            self.frame,
            width=27,
            state="readonly"
        )

        self.plan_box.grid(
            row=3,
            column=3,
            padx=(0, 20),
            pady=6,
            sticky="ew"
        )
        # Bind plan selection to update price & expiry together
        self.plan_box.bind(
            "<<ComboboxSelected>>",
            self.fetch_plan_price
        )
        self.load_membership_plans()

        # ================= JOIN DATE =================

        tb.Label(
            self.frame,
            text="Join Date"
        ).grid(
            row=4,
            column=2,
            padx=(20, 10),
            pady=6,
            sticky="w"
        )

        self.join_date = DateEntry(
            self.frame,
            width=28
        )

        self.join_date.grid(
            row=4,
            column=3,
            padx=(0, 20),
            pady=6,
            sticky="ew"
        )

        # Bind join_date change to expiry calculation
        self.join_date.bind(
            "<FocusOut>",
            self.calculate_expiry_date
        )

        # ================= EXPIRY DATE =================

        tb.Label(
            self.frame,
            text="Expiry Date"
        ).grid(
            row=5,
            column=2,
            padx=(20, 10),
            pady=6,
            sticky="w"
        )

        self.expiry_date = DateEntry(
            self.frame,
            width=28,
            state="readonly"
        )

        self.expiry_date.grid(
            row=5,
            column=3,
            padx=(0, 20),
            pady=6,
            sticky="ew"
        )

        # ================= TRAINER =================

        tb.Label(
            self.frame,
            text="Trainer Assigned"
        ).grid(
            row=6,
            column=2,
            padx=(20, 10),
            pady=6,
            sticky="w"
        )

        self.trainer_box = ttk.Combobox(
            self.frame,
            width=27,
            state="readonly"
        )

        self.trainer_box.grid(
            row=6,
            column=3,
            padx=(0, 20),
            pady=6,
            sticky="ew"
        )

        self.load_trainers_dropdown()

        

        # ================= MEDICAL NOTES =================

        tb.Label(
            self.frame,
            text="Medical Notes"
        ).grid(
            row=7,
            column=2,
            padx=(20, 10),
            pady=6,
            sticky="nw"
        )

        self.medical_text = tb.Text(
            self.frame,
            width=22,
            height=4
        )

        self.medical_text.grid(
            row=7,
            column=3,
            padx=(0, 20),
            pady=6,
            sticky="ew"
        )

        # ================= PAYMENT METHOD =================

        tb.Label(
            self.frame,
            text="Payment Method"
        ).grid(
            row=8,
            column=2,
            padx=(20, 10),
            pady=6,
            sticky="w"
        )

        self.payment_box = ttk.Combobox(
            self.frame,
            values=[
                "Cash",
                "UPI",
                "Card"
            ],
            width=27,
            state="readonly"
        )

        self.payment_box.grid(
            row=8,
            column=3,
            padx=(0, 20),
            pady=6,
            sticky="ew"
        )

        # ================= GST =================

        tb.Label(
            self.frame,
            text="GST (18%)"
        ).grid(
            row=9,
            column=2,
            padx=(20, 10),
            pady=6,
            sticky="w"
        )

        self.gst_label = tb.Label(
            self.frame,
            text="0"
        )

        self.gst_label.grid(
            row=9,
            column=3,
            padx=(0, 20),
            pady=6,
            sticky="w"
        )

        # ================= BUTTON FRAME =================

        button_frame = tb.Frame(self.frame)
        button_frame.grid(
            row=10,
            column=0,
            columnspan=4,
            pady=20,
            sticky="ew"
        )

        # Configure columns equally for uniform button sizes
        for col_idx in range(4):
            button_frame.columnconfigure(col_idx, weight=1)

        # ================= PHOTO BUTTON =================

        tb.Button(
            button_frame,
            text="Upload Photo",
            bootstyle="info",
            command=self.upload_photo
        ).grid(
            row=0,
            column=0,
            padx=10,
            sticky="ew"
        )

        # ================= ACTION BUTTONS =================

        tb.Button(
            button_frame,
            text="Add Member",
            bootstyle="success",
            command=self.add_member
        ).grid(
            row=0,
            column=1,
            padx=10,
            sticky="ew"
        )

        tb.Button(
            button_frame,
            text="Update Member",
            bootstyle="warning",
            command=self.update_member
        ).grid(
            row=0,
            column=2,
            padx=10,
            sticky="ew"
        )

        tb.Button(
            button_frame,
            text="Delete Member",
            bootstyle="danger",
            command=self.delete_member
        ).grid(
            row=0,
            column=3,
            padx=10,
            sticky="ew"
        )

        # ================= SEARCH BAR =================

        search_frame = tb.Frame(self.frame)
        search_frame.grid(
            row=11,
            column=0,
            columnspan=4,
            pady=15,
            sticky="ew"
        )

        tb.Label(
            search_frame,
            text="Search Member:",
            font=("Arial", 10, "bold")
        ).pack(side="left", padx=(20, 10))

        self.search_entry = tb.Entry(
            search_frame,
            width=25
        ) 
        self.search_entry.pack(side="left", padx=10, fill="x", expand=True)  # search bar

        tb.Button(
            search_frame,
            text="Search",
            bootstyle="primary",
            command=self.search_member
        ).pack(side="left", padx=10)

        tb.Button(
            search_frame,
            text="Show All",
            bootstyle="secondary",
            command=self.load_members
        ).pack(side="left", padx=(10, 20))

        # ================= TREEVIEW FRAME =================

        tree_frame = tb.Frame(self.frame)
        tree_frame.grid(
            row=12,
            column=0,
            columnspan=4,
            sticky="nsew",
            padx=20,
            pady=10
        )

        # Allow Treeview to expand inside tree_frame
        tree_frame.columnconfigure(0, weight=1)
        tree_frame.rowconfigure(0, weight=1)

        columns = (
            "ID",
            "Name",
            "Phone",
            "Plan",
            "Join Date",
            "Expiry Date"
        )

        self.tree = ttk.Treeview(
            tree_frame,
            columns=columns,
            show="headings",
            height=10
        )

        for col in columns:

            self.tree.heading(col, text=col)

            self.tree.column(col, width=150, anchor="center")

        self.tree.grid(
            row=0,
            column=0,
            sticky="nsew"
        )

        self.tree.bind(
            "<<TreeviewSelect>>",
            self.select_member
        )

        # ================= SCROLLBAR =================

        scrollbar = ttk.Scrollbar(
            tree_frame,
            orient="vertical",
            command=self.tree.yview
        )

        self.tree.configure(
            yscrollcommand=scrollbar.set
        )

        scrollbar.grid(
            row=0,
            column=1,
            sticky="ns"
        )

        # ================= EVENTS =================

        self.entries["Height"].bind(
            "<KeyRelease>",
            self.calculate_bmi
        )

        self.entries["Weight"].bind(
            "<KeyRelease>",
            self.calculate_bmi
        )

        # ================= LOAD MEMBERS =================

        self.load_members()

   
    # BMI CALCULATION
    
    def calculate_bmi(self, event=None):

        try:

            height = float(
                self.entries["Height"].get()
            )

            weight = float(
                self.entries["Weight"].get()
            )

            # Convert feet → meters
            height = height * 0.3048

            bmi = weight / (height * height)

            self.bmi_label.config(
                text=f"{bmi:.2f}"
            )

        except:
            self.bmi_label.config(
                text="0.00"
            )

    
    # CALCULATE EXPIRY DATE
    
    def calculate_expiry_date(self, event=None):

        try:

            plan = self.plan_box.get()

            join = datetime.strptime(
                self.join_date.get(),
                "%m/%d/%y"
            )

            if plan == "Monthly":

                expiry = join + timedelta(days=30)

            elif plan == "Quarterly":

                expiry = join + timedelta(days=90)

            elif plan == "Half-Yearly":

                expiry = join + timedelta(days=180)

            elif plan == "Yearly":

                expiry = join + timedelta(days=365)

            else:
                return

            self.expiry_date.set_date(expiry)

        except:
            pass

    
    # UPLOAD PHOTO
    
    def upload_photo(self):

        filepath = filedialog.askopenfilename(   
            filetypes=[
                ("Image Files", "*.png *.jpg *.jpeg")
            ]
        )

        if filepath:

            member_name = self.entries["Name"].get().strip() # get member name from entry

            if not member_name: 

                messagebox.showwarning(    
                    "Warning",                
                    "Enter member name first"
                )

                return

            os.makedirs(
                get_writable_path("member_photos"),    # folder for storing member photos  
                exist_ok=True
            )

            # Clean name
            member_name = (
                member_name
                .replace(" ", "_")
                .replace("/", "_")
                .replace("\\", "_")
            )

            # Use phone number also
            phone = self.entries["Phone"].get().strip()

            if not phone:

                messagebox.showwarning(

                    "Warning",

                    "Enter phone number first"
                )

                return

            extension = os.path.splitext(filepath)[1]      # extract the extension from the file

            filename = (
                f"{member_name}_{phone}{extension}"      # create filename  
            )

            relative_destination = os.path.join(
                "member_photos",
                filename
            )
            
            destination = get_writable_path(relative_destination)

            shutil.copy(          # copy the file to the destination
                filepath,
                destination
            )

            self.photo_path = relative_destination     # store photo path

            messagebox.showinfo(
                "Success",
                "Photo Uploaded Successfully"
            )
    
    # ADD MEMBER
    
    def add_member(self):

        try:
            # Check for duplicate member
            existing_member = MemberService.member_exists(

                self.entries["Phone"].get(),

                self.entries["Email"].get()
            )

            if existing_member:

                messagebox.showwarning(
                    "Duplicate Entry",
                    "Member already exists with same phone or email"
                )

                return

            member = Member(

                name=self.entries["Name"].get(),

                age=self.entries["Age"].get(),

                gender=self.gender_box.get(),

                phone=self.entries["Phone"].get(),

                email=self.entries["Email"].get(),

                date_of_birth=self.dob_entry.get_date(),

                address=self.entries["Address"].get(),

                height=self.entries["Height"].get(),

                weight=self.entries["Weight"].get(),

                bmi=self.bmi_label.cget("text"),

                join_date=self.join_date.get(),

                membership_plan=self.plan_box.get(),

                expiry_date=self.expiry_date.get(),

                medical_notes=self.medical_text.get(
                    "1.0",
                    "end"
                ),
                trainer_id=self.trainer_data.get(self.trainer_box.get()),
                photo_path=self.photo_path
            )

            MemberService.add_member(member)  # Save to database

            latest_member = MemberService.get_latest_member() # Get latest member

            # ================= PAID AMOUNT =================

            paid_amount = float(
                self.entries["Amount"].get()
            )

            # ================= FETCH PLAN PRICE =================

            selected_plan = self.plan_box.get()

            plan = MembershipPlanService.get_plan_details(
                selected_plan
            )

            membership_fee = float(plan[1])

            # ================= GST =================

            gst = (
                membership_fee * 18
            ) / 100

            # ================= TOTAL FEE =================

            total_fee = (
                membership_fee + gst
            )

            # ================= PENDING DUE =================

            pending_due = max(
                0,
                total_fee - paid_amount
            )

            invoice_number = (
                f"INV{datetime.now().strftime('%Y%m%d%H%M%S')}"
            )

            payment = Payment(

                member_id=latest_member[0],

                amount=paid_amount,

                payment_date=None,

                payment_method=self.payment_box.get(),

                total_fee=total_fee,

                pending_due=pending_due,

                gst_amount=gst,

                invoice_number=invoice_number,

                is_renewal=False
            )

            PaymentService.add_payment(payment)

            messagebox.showinfo(
                "Success",
                "Member Added Successfully"
            )

            self.clear_fields()

            self.load_members()

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )
            
            
    
    # SELECT MEMBER
    
    def select_member(self, event):
      
        selected = self.tree.focus()

        if not selected:
            return

        values = self.tree.item(
            selected,
            "values"
        )

        member_id = values[0]

        member = MemberService.get_member_by_id(
            member_id
        )

        if not member:
            return

        self.clear_fields()

        self.selected_member_id = member_id

        # ================= BASIC DETAILS =================

        self.entries["Name"].insert(0, member[1] if member[1] is not None else "")

        self.entries["Age"].insert(0, member[2] if member[2] is not None else "")

        self.gender_box.set(member[3] if member[3] is not None else "")

        self.entries["Phone"].insert(0, member[4] if member[4] is not None else "")

        self.entries["Email"].insert(0, member[5] if member[5] is not None else "")

        if member[6]:
            self.dob_entry.set_date(member[6])

        self.entries["Address"].insert(
            0,
            str(member[7] or "")
        )

        self.entries["Height"].insert(
            0,
            str(member[8] or "")
        )

        self.entries["Weight"].insert(
            0,
            str(member[9] or "")
        )

        self.bmi_label.config(
            text=str(member[10] or "0.00")
        )

        self.join_date.set_date(member[11])

        self.plan_box.set(member[12])

        self.expiry_date.set_date(member[13])

        trainer_id = member[14]
        trainer_name = ""
        for name, tid in self.trainer_data.items():
            if tid == trainer_id:
                trainer_name = name
                break
        self.trainer_box.set(trainer_name)

        self.medical_text.insert(
            "1.0",
            str(member[15] or "")
        )

        self.photo_path = member[16]

        # ================= PAYMENT DETAILS =================

        payment = PaymentService.get_latest_payment(
            self.selected_member_id
        )

        if payment:

            self.entries["Amount"].insert(
                0,
                payment[0]
            )

            self.payment_box.set(payment[1])
    
    # UPDATE MEMBER
    
    def update_member(self):

        if not self.selected_member_id:

            messagebox.showwarning(
                "Warning",
                "Select a member first"
            )

            return

        try:

            member = Member(
                name=self.entries["Name"].get(),
                age=self.entries["Age"].get(),
                gender=self.gender_box.get(),
                phone=self.entries["Phone"].get(),
                email=self.entries["Email"].get(),
                date_of_birth=self.dob_entry.get_date(),
                address=self.entries["Address"].get(),
                height=self.entries["Height"].get(),
                weight=self.entries["Weight"].get(),
                bmi=self.bmi_label.cget("text"),
                join_date=self.join_date.get(),
                membership_plan=self.plan_box.get(),
                expiry_date=self.expiry_date.get(),
                medical_notes=self.medical_text.get(
                    "1.0",
                    "end"
                ),
                trainer_id=self.trainer_data.get(self.trainer_box.get()),
                photo_path=self.photo_path
            )

            MemberService.update_member(
                self.selected_member_id,
                member
            )

            messagebox.showinfo(
                "Success",
                "Member Updated Successfully"
            )

            self.clear_fields()

            self.load_members()

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )


    
    # LOAD MEMBERS
    
    def load_members(self):

        for row in self.tree.get_children():

            self.tree.delete(row)

        rows = MemberService.get_all_members()

        for row in rows:

            self.tree.insert(
                "",
                "end",
                values=row
            )

    
    # DELETE MEMBER
    
    def delete_member(self):

        selected = self.tree.focus()

        if not selected:

            messagebox.showwarning(
                "Warning",
                "Select a member first"
            )

            return

        values = self.tree.item(
            selected,
            "values"
        )

        member_id = values[0]

        answer = messagebox.askyesno(
            "Confirm",
            "Delete this member?"
        )

        if answer:

            MemberService.delete_member(member_id)

            messagebox.showinfo(
                "Success",
                "Member Deleted Successfully"
            )
            self.clear_fields()
            self.load_members()

    
    # SEARCH MEMBER
    

    def search_member(self):
        """
        Filters the displayed members in the data table based on the
        search keyword matching either the member's name or phone number.
        """

        keyword = self.search_entry.get().lower()

        for row in self.tree.get_children():

            self.tree.delete(row)

        rows = MemberService.get_all_members()

        filtered_rows = []

        for row in rows:

            if (
                keyword in str(row[1]).lower()
                or keyword in str(row[2]).lower()
            ):

                filtered_rows.append(row)

        for row in filtered_rows:

            self.tree.insert(
                "",
                "end",
                values=row
            )

    
    # CLEAR FIELDS
    

    def clear_fields(self):

        for entry in self.entries.values():
            entry.delete(0, "end")

        self.gender_box.set("")
        self.plan_box.set("")
        self.trainer_box.set("")  # reset trainer selection too
        self.payment_box.set("")

        self.medical_text.delete("1.0", "end")
        self.bmi_label.config(text="0.00")
        self.gst_label.config(text="0")
        self.selected_member_id = None
        self.photo_path = ""

    
    # LOAD TRAINERS DROPDOWN
    

    def load_trainers_dropdown(self):

        trainers = TrainerService.get_trainers_for_dropdown()

        self.trainer_data = {}

        trainer_names = []

        for trainer_id, trainer_name in trainers:

            trainer_names.append(trainer_name)

            self.trainer_data[trainer_name] = trainer_id

        self.trainer_box["values"] = trainer_names


    
    # LOAD MEMBERSHIP PLANS
    

    def load_membership_plans(self):

        plans = MembershipPlanService.get_plan_names()

        self.plan_box["values"] = plans


    
    # FETCH PLAN PRICE
    

    def fetch_plan_price(self, event):

        selected_plan = self.plan_box.get()

        plan = MembershipPlanService.get_plan_details(
            selected_plan
        )

        if not plan:
            return

        duration_days = plan[0]

        price = plan[1]

        self.membership_fee = float(price)

        gst = (price * 18) / 100

        self.gst_label.config(
            text=f"₹{gst}"
        )

    

        # Calculate & set expiry from current join date
        join_date = self.join_date.get_date()
        expiry = join_date + timedelta(days=duration_days)
        self.expiry_date.set_date(expiry)