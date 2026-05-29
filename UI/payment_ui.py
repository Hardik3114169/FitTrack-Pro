# pyrefly: ignore [missing-import]
import ttkbootstrap as tb # type: ignore

from tkinter import ttk, messagebox

from services.payment_service import PaymentService

from services.receipt_service import ReceiptService


class PaymentUI:
    """UI panel displaying payment history and revenue totals."""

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

        # ================= TITLE =================

        tb.Label(
            self.frame,
            text="Payment History",
            font=("Arial", 24, "bold")
        ).pack(pady=20)

        # ================= REVENUE =================

        total = PaymentService.get_total_revenue()

        self.revenue_label = tb.Label(
            self.frame,
            text=f"Total Revenue: ₹{total}",
            font=("Arial", 16, "bold")
        )

        self.revenue_label.pack(pady=10)

        # ================= SEARCH =================

        search_frame = tb.Frame(self.frame)

        search_frame.pack(pady=10)

        tb.Label(
            search_frame,
            text="Search Payment"
        ).pack(side="left", padx=10)

        self.search_entry = tb.Entry(
            search_frame,
            width=30
        )

        self.search_entry.pack(
            side="left",
            padx=10
        )

        tb.Button(
            search_frame,
            text="Search",
            bootstyle="primary",
            command=self.search_payment
        ).pack(side="left")

        tb.Button(
            search_frame,
            text="Show All",
            bootstyle="secondary",
            command=self.load_payments
        ).pack(side="left", padx=10)

        
        tb.Button(
            search_frame,
            text="Print Receipt",
            bootstyle="info",
            command=self.print_receipt
        ).pack(
            side="left",
            padx=10
        )
        
        
        # ================= TREEVIEW =================

        columns = (
            "Payment ID",
            "Member Name",
            "Amount",
            "GST",
            "Pending Due",
            "Method",
            "Invoice",
            "Payment Date",
            "Renewal"
        )

        self.tree = ttk.Treeview(
            self.frame,
            columns=columns,
            show="headings",
            height=18
            
        )

        for col in columns:

            self.tree.heading(
                col,
                text=col
                
            )

            self.tree.column(
                col,
                width=180,
                anchor="center"
            )

        self.tree.pack(
            fill="both",
            expand=True,
            pady=20
        )
        
        # ================= SELECT PAYMENT =================

        self.tree.bind(
            "<<TreeviewSelect>>",
            self.select_payment
        )

        # ================= LOAD DATA =================

        self.load_payments()

    # ======================================================
    # LOAD PAYMENTS
    # ======================================================

    def load_payments(self):

        for row in self.tree.get_children():

            self.tree.delete(row)

        rows = PaymentService.get_all_payments()

        for row in rows:

            self.tree.insert(
                "",
                "end",
                values=row
            )

        total = PaymentService.get_total_revenue()

        self.revenue_label.config(
            text=f"Total Revenue: ₹{total}"
        )

    # ======================================================
    # SEARCH PAYMENT
    # ======================================================

    def search_payment(self):

        keyword = self.search_entry.get().lower()

        for row in self.tree.get_children():

            self.tree.delete(row)

        rows = PaymentService.get_all_payments()

        filtered_rows = []

        for row in rows:

            if keyword in str(row[1]).lower():

                filtered_rows.append(row)

        for row in filtered_rows:

            self.tree.insert(
                "",
                "end",
                values=row
            )
            
    # ======================================================
    # SELECT PAYMENT
    # ======================================================

    def select_payment(self, event):

        selected = self.tree.focus()

        values = self.tree.item(
            selected,
            "values"
        )

        self.selected_payment = values
            
    # ======================================================
    # PRINT RECEIPT
    # ======================================================

    def print_receipt(self):

        if not hasattr(self, "selected_payment"):

            messagebox.showwarning(
                "Warning",
                "Select payment first"
            )

            return

        filename = ReceiptService.generate_receipt(
            self.selected_payment
        )

        messagebox.showinfo(
            "Success",
            f"Receipt Generated:\n{filename}"
        )