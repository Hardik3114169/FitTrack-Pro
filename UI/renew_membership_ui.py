# pyrefly: ignore [missing-import]
import ttkbootstrap as tb

from tkinter import ttk, messagebox

from datetime import datetime, timedelta

from services.member_service import MemberService
from services.membership_plan_service import MembershipPlanService
from services.payment_service import PaymentService

from models.payment_model import Payment


class RenewMembershipUI:
    """Popup window to renew memberships and record renewal payments."""

    def __init__(self, root):

        self.window = tb.Toplevel(root)

        self.window.title(
            "Membership Renewal Center"
        )

        self.window.geometry(
            "1100x600"
        )

        self.selected_member_id = None

        # ======================================================
        # TITLE
        # ======================================================

        tb.Label(
            self.window,
            text="Membership Renewal Center",
            font=("Arial", 24, "bold")
        ).pack(pady=20)

        # ======================================================
        # TOP FRAME
        # ======================================================

        top_frame = tb.Frame(self.window)

        top_frame.pack(
            fill="x",
            padx=20
        )

        # ================= PLAN =================

        tb.Label(
            top_frame,
            text="Renew Plan"
        ).grid(
            row=0,
            column=0,
            padx=10,
            pady=10
        )

        self.plan_box = ttk.Combobox(
            top_frame,
            width=25,
            state="readonly"
        )

        self.plan_box.grid(
            row=0,
            column=1,
            padx=10
        )

        self.load_plans()

        # ================= AMOUNT =================

        tb.Label(
            top_frame,
            text="Paid Amount"
        ).grid(
            row=0,
            column=2,
            padx=10
        )

        self.amount_entry = tb.Entry(
            top_frame,
            width=20
        )

        self.amount_entry.grid(
            row=0,
            column=3,
            padx=10
        )

        # ================= PAYMENT METHOD =================

        tb.Label(
            top_frame,
            text="Payment Method"
        ).grid(
            row=0,
            column=4,
            padx=10
        )

        self.payment_box = ttk.Combobox(
            top_frame,
            values=[
                "Cash",
                "UPI",
                "Card"
            ],
            width=20,
            state="readonly"
        )

        self.payment_box.grid(
            row=0,
            column=5,
            padx=10
        )

        # ================= BUTTON =================

        tb.Button(
            top_frame,
            text="Renew Membership",
            bootstyle="success",
            command=self.renew_membership
        ).grid(
            row=0,
            column=6,
            padx=20
        )

        # ======================================================
        # TREEVIEW
        # ======================================================

        columns = (
            "Member ID",
            "Name",
            "Phone",
            "Current Plan",
            "Expiry Date",
            "Status"
        )

        self.tree = ttk.Treeview(
            self.window,
            columns=columns,
            show="headings",
            height=20
        )

        for col in columns:

            self.tree.heading(
                col,
                text=col
            )

            self.tree.column(
                col,
                width=160
            )

        self.tree.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        self.tree.bind(
            "<<TreeviewSelect>>",
            self.select_member
        )

        self.load_expiring_members()

    # ======================================================
    # LOAD PLANS
    # ======================================================

    def load_plans(self):

        plans = MembershipPlanService.get_plan_names()

        self.plan_box["values"] = plans

    # ======================================================
    # LOAD EXPIRING MEMBERS
    # ======================================================

    def load_expiring_members(self):

        for row in self.tree.get_children():

            self.tree.delete(row)

        rows = MemberService.get_expiring_members()

        today = datetime.today().date()

        for row in rows:

            expiry_date = row[4]

            status = "Expired"

            if expiry_date > today:

                status = "Expiring Soon"

            values = (
                row[0],
                row[1],
                row[2],
                row[3],
                row[4],
                status
            )

            self.tree.insert(
                "",
                "end",
                values=values
            )

    # ======================================================
    # SELECT MEMBER
    # ======================================================

    def select_member(self, event):

        selected = self.tree.focus()

        if not selected:
            return

        values = self.tree.item(
            selected,
            "values"
        )

        self.selected_member_id = values[0]

    # ======================================================
    # RENEW MEMBERSHIP
    # ======================================================

    def renew_membership(self):

        if not self.selected_member_id:

            messagebox.showwarning(
                "Warning",
                "Select member first"
            )

            return

        try:

            # ================= PLAN DETAILS =================

            selected_plan = self.plan_box.get()

            plan = MembershipPlanService.get_plan_details(
                selected_plan
            )

            duration_days = int(plan[0])

            membership_fee = float(plan[1])

            # ================= CALCULATIONS =================

            paid_amount = float(
                self.amount_entry.get()
            )

            gst = (
                membership_fee * 18
            ) / 100

            total_fee = (
                membership_fee + gst
            )

            pending_due = max(
                0,
                total_fee - paid_amount
            )

            # ================= NEW EXPIRY =================

            new_expiry = (
                datetime.today().date()
                + timedelta(days=duration_days)
            )

            # ================= UPDATE MEMBER =================

            MemberService.renew_membership(

                self.selected_member_id,

                selected_plan,

                new_expiry
            )

            # ================= PAYMENT =================

            invoice_number = (
                f"INV{datetime.now().strftime('%Y%m%d%H%M%S')}"
            )

            payment = Payment(

                member_id=self.selected_member_id,

                amount=paid_amount,

                payment_date=None,

                payment_method=self.payment_box.get(),

                total_fee=total_fee,

                pending_due=pending_due,

                gst_amount=gst,

                invoice_number=invoice_number,

                is_renewal=True
            )

            PaymentService.add_payment(
                payment
            )

            # ================= SUCCESS =================

            messagebox.showinfo(
                "Success",
                "Membership Renewed Successfully"
            )

            self.load_expiring_members()

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )