# pyrefly: ignore [missing-import]
import ttkbootstrap as tb

from tkinter import ttk, messagebox

from models.membership_plan_model import MembershipPlan
from services.membership_plan_service import MembershipPlanService


class MembershipPlanUI:
    """Screen for creating, updating, and deleting membership plans."""

    def __init__(self, root):

        self.root = root
        self.selected_plan_id = None

        self.frame = tb.Frame(root, padding=20)
        self.frame.pack(fill="both", expand=True)

        # ================= GRID RESPONSIVE =================

        self.frame.grid_columnconfigure(0, weight=0)
        self.frame.grid_columnconfigure(1, weight=1)
        self.frame.grid_columnconfigure(2, weight=0)
        self.frame.grid_columnconfigure(3, weight=1)

        # ================= TITLE =================

        tb.Label(
            self.frame,
            text="Membership Plan Management",
            font=("Arial", 24, "bold")
        ).grid(row=0, column=0, columnspan=4, pady=20)

        # ================= PLAN NAME =================

        tb.Label(
            self.frame,
            text="Plan Name"
        ).grid(row=1, column=0, padx=(20, 10), pady=6, sticky="w")

        self.plan_name_entry = tb.Entry(self.frame, width=30)
        self.plan_name_entry.grid(row=1, column=1, padx=(0, 20), pady=6, sticky="ew")

        # ================= DURATION =================

        tb.Label(
            self.frame,
            text="Duration (Days)"
        ).grid(row=2, column=0, padx=(20, 10), pady=6, sticky="w")

        self.duration_entry = tb.Entry(self.frame, width=30)
        self.duration_entry.grid(row=2, column=1, padx=(0, 20), pady=6, sticky="ew")

        # ================= PRICE =================

        tb.Label(
            self.frame,
            text="Price"
        ).grid(row=3, column=0, padx=(20, 10), pady=6, sticky="w")

        self.price_entry = tb.Entry(self.frame, width=30)
        self.price_entry.grid(row=3, column=1, padx=(0, 20), pady=6, sticky="ew")

        # ================= BENEFITS =================

        tb.Label(
            self.frame,
            text="Benefits"
        ).grid(row=1, column=2, padx=(20, 10), pady=6, sticky="nw")

        self.benefits_text = tb.Text(self.frame, width=35, height=8)
        self.benefits_text.grid(
            row=1, column=3, rowspan=4,
            padx=(0, 20), pady=6, sticky="ew"
        )

        # ================= BUTTON FRAME =================

        button_frame = tb.Frame(self.frame)
        button_frame.grid(row=5, column=0, columnspan=4, pady=20, sticky="ew")

        for col_idx in range(4):
            button_frame.columnconfigure(col_idx, weight=1)

        # ================= BUTTONS =================

        tb.Button(
            button_frame,
            text="Add Plan",
            bootstyle="success",
            command=self.add_plan
        ).grid(row=0, column=0, padx=10, sticky="ew")

        tb.Button(
            button_frame,
            text="Update Plan",
            bootstyle="warning",
            command=self.update_plan
        ).grid(row=0, column=1, padx=10, sticky="ew")

        tb.Button(
            button_frame,
            text="Delete Plan",
            bootstyle="danger",
            command=self.delete_plan
        ).grid(row=0, column=2, padx=10, sticky="ew")

        tb.Button(
            button_frame,
            text="Membership Renewal",
            bootstyle="info",
            command=self.open_renewal_window
        ).grid(row=0, column=3, padx=10, sticky="ew")

        # ================= TREEVIEW FRAME =================

        tree_frame = tb.Frame(self.frame)
        tree_frame.grid(
            row=6, column=0, columnspan=4,
            sticky="nsew", padx=20, pady=10
        )
        tree_frame.columnconfigure(0, weight=1)
        tree_frame.rowconfigure(0, weight=1)

        columns = ("Plan ID", "Plan Name", "Duration", "Price", "Benefits")

        self.tree = ttk.Treeview(
            tree_frame,
            columns=columns,
            show="headings",
            height=12
        )

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=180, anchor="center")

        self.tree.grid(row=0, column=0, sticky="nsew")

        self.tree.bind("<<TreeviewSelect>>", self.select_plan)

        # ================= SCROLLBAR =================

        scrollbar = ttk.Scrollbar(
            tree_frame,
            orient="vertical",
            command=self.tree.yview
        )
        self.tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.grid(row=0, column=1, sticky="ns")

        self.load_plans()

    # ======================================================
    # ADD PLAN
    # ======================================================

    def add_plan(self):

        try:
            plan = MembershipPlan(
                plan_name=self.plan_name_entry.get(),
                duration_days=int(self.duration_entry.get()),
                price=float(self.price_entry.get()),
                benefits=self.benefits_text.get("1.0", "end")
            )

            MembershipPlanService.add_plan(plan)

            messagebox.showinfo("Success", "Plan Added Successfully")

            self.clear_fields()
            self.load_plans()

        except Exception as e:
            messagebox.showerror("Error", str(e))

    # ======================================================
    # LOAD PLANS
    # ======================================================

    def load_plans(self):

        for row in self.tree.get_children():
            self.tree.delete(row)

        rows = MembershipPlanService.get_all_plans()

        for row in rows:
            self.tree.insert("", "end", values=row)

    # ======================================================
    # SELECT PLAN
    # ======================================================

    def select_plan(self, event):

        selected = self.tree.focus()

        if not selected:
            return

        values = self.tree.item(selected, "values")

        self.selected_plan_id = values[0]

        # Populate form with selected plan data
        self.clear_fields()
        self.plan_name_entry.insert(0, values[1])
        self.duration_entry.insert(0, values[2])
        self.price_entry.insert(0, values[3])
        self.benefits_text.insert("1.0", values[4])

    # ======================================================
    # UPDATE PLAN
    # ======================================================

    def update_plan(self):

        if not self.selected_plan_id:
            messagebox.showwarning("Warning", "Select a plan first")
            return

        try:
            plan = MembershipPlan(
                plan_name=self.plan_name_entry.get(),
                duration_days=int(self.duration_entry.get()),
                price=float(self.price_entry.get()),
                benefits=self.benefits_text.get("1.0", "end")
            )

            MembershipPlanService.update_plan(self.selected_plan_id, plan)

            messagebox.showinfo("Success", "Plan Updated Successfully")

            self.clear_fields()
            self.load_plans()

        except Exception as e:
            messagebox.showerror("Error", str(e))

    # ======================================================
    # DELETE PLAN
    # ======================================================

    def delete_plan(self):

        if not self.selected_plan_id:
            messagebox.showwarning("Warning", "Select a plan first")
            return

        answer = messagebox.askyesno("Confirm", "Delete this plan?")

        if answer:
            MembershipPlanService.delete_plan(self.selected_plan_id)
            messagebox.showinfo("Success", "Plan Deleted Successfully")
            self.clear_fields()
            self.load_plans()

    # ======================================================
    # CLEAR FIELDS
    # ======================================================

    def clear_fields(self):

        self.plan_name_entry.delete(0, "end")
        self.duration_entry.delete(0, "end")
        self.price_entry.delete(0, "end")
        self.benefits_text.delete("1.0", "end")
        self.selected_plan_id = None

    # ======================================================
    # OPEN RENEWAL WINDOW
    # ======================================================

    def open_renewal_window(self):

        from UI.renew_membership_ui import RenewMembershipUI

        RenewMembershipUI(self.root)