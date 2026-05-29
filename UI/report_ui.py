# pyrefly: ignore [missing-import]
import ttkbootstrap as tb

from tkinter import ttk
from tkinter import messagebox

from services.report_service import ReportService
from services.export_service import ExportService


class ReportUI:

    def __init__(self, root):

        self.report_data = []
        self.columns = []

        self.frame = tb.Frame(root, padding=20)
        self.frame.pack(fill="both", expand=True)

        # ======================================================
        # TITLE
        # ======================================================

        tb.Label(
            self.frame,
            text="Reports & Analytics",
            font=("Arial", 26, "bold")
        ).pack(anchor="w", pady=(0, 5))

        ttk.Separator(self.frame, orient="horizontal").pack(
            fill="x", pady=(0, 15)
        )

        # ======================================================
        # REPORT TYPE BUTTONS
        # ======================================================

        btn_outer = tb.Frame(self.frame)
        btn_outer.pack(fill="x", pady=(0, 8))

        tb.Label(
            btn_outer,
            text="Report Type:",
            font=("Arial", 11, "bold")
        ).pack(side="left", padx=(0, 10))

        reports = [
            ("Daily Report",      "info",    self.load_daily),
            ("Revenue Report",    "primary", self.load_revenue),
            ("Attendance Report", "secondary", self.load_attendance),
            ("Expiry Report",     "warning", self.load_expiry),
            ("Payment Report",    "success", self.load_payment),
        ]

        for text, style, command in reports:
            tb.Button(
                btn_outer,
                text=text,
                bootstyle=style,
                command=command
            ).pack(side="left", padx=4)

        # ======================================================
        # EXPORT BUTTONS
        # ======================================================

        export_outer = tb.Frame(self.frame)
        export_outer.pack(fill="x", pady=(0, 12))

        tb.Label(
            export_outer,
            text="Export As:",
            font=("Arial", 11, "bold")
        ).pack(side="left", padx=(0, 10))

        tb.Button(
            export_outer,
            text="CSV",
            bootstyle="success-outline",
            command=self.export_csv
        ).pack(side="left", padx=4)

        tb.Button(
            export_outer,
            text="Excel",
            bootstyle="warning-outline",
            command=self.export_excel
        ).pack(side="left", padx=4)

        tb.Button(
            export_outer,
            text="PDF",
            bootstyle="danger-outline",
            command=self.export_pdf
        ).pack(side="left", padx=4)

        # ======================================================
        # STATUS BAR
        # ======================================================

        self.status_label = tb.Label(
            self.frame,
            text="No report loaded — select a report type above.",
            font=("Arial", 10),
            bootstyle="secondary"
        )
        self.status_label.pack(anchor="w", pady=(0, 6))

        # ======================================================
        # TREEVIEW + SCROLLBAR
        # ======================================================

        tree_frame = tb.Frame(self.frame)
        tree_frame.pack(fill="both", expand=True)

        tree_frame.columnconfigure(0, weight=1)
        tree_frame.rowconfigure(0, weight=1)

        self.tree = ttk.Treeview(
            tree_frame,
            show="headings",
            height=20
        )
        self.tree.grid(row=0, column=0, sticky="nsew")

        v_scroll = ttk.Scrollbar(
            tree_frame,
            orient="vertical",
            command=self.tree.yview
        )
        self.tree.configure(yscrollcommand=v_scroll.set)
        v_scroll.grid(row=0, column=1, sticky="ns")

        h_scroll = ttk.Scrollbar(
            tree_frame,
            orient="horizontal",
            command=self.tree.xview
        )
        self.tree.configure(xscrollcommand=h_scroll.set)
        h_scroll.grid(row=1, column=0, sticky="ew")

        # ======================================================
        # AUTO-LOAD DAILY REPORT
        # ======================================================

        self.load_daily()

    # ======================================================
    # LOAD REPORT (GENERIC)
    # ======================================================

    def load_report(self, data, columns, title="Report"):

        self.report_data = data
        self.columns = columns

        self.tree.delete(*self.tree.get_children())

        self.tree["columns"] = columns
        self.tree["show"] = "headings"

        col_width = max(120, 900 // max(len(columns), 1))

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=col_width, anchor="center", minwidth=80)

        for row in data:
            self.tree.insert("", "end", values=row)

        count = len(data)
        self.status_label.config(
            text=f"{title}  —  {count} record{'s' if count != 1 else ''} found.",
            bootstyle="info"
        )

    # ======================================================
    # REPORT LOADERS
    # ======================================================

    def load_daily(self):
        data = ReportService.get_daily_report()
        self.load_report(data, ["Name", "Plan", "Join Date"], "Daily Report")
        self.report_name = "daily_report"

    def load_revenue(self):
        data = ReportService.get_monthly_revenue_report()
        self.load_report(data, ["Date", "Amount", "Method"], "Revenue Report")
        self.report_name = "revenue_report"

    def load_attendance(self):
        data = ReportService.get_attendance_report()
        self.load_report(data, ["Member ID", "Date", "checkin_time","checkout_time"], "Attendance Report")
        self.report_name = "attendance_report"

    def load_expiry(self):
        data = ReportService.get_expiry_report()
        self.load_report(data, ["Name", "Plan", "Expiry Date"], "Expiry Report")
        self.report_name = "expiry_report"

    def load_payment(self):
        data = ReportService.get_payment_report()
        self.load_report(
            data,
            ["Payment ID", "Member ID", "Amount", "Method", "Date"],
            "Payment Report"
        )
        self.report_name = "payment_report"

    # ======================================================
    # EXPORTS
    # ======================================================

    def export_csv(self):
        if not self.report_data:
            messagebox.showwarning("No Data", "Load a report before exporting.")
            return
        ExportService.export_csv(self.report_data, self.columns, f"{self.report_name}.csv")
        messagebox.showinfo("Success", f"{self.report_name}.csv exported successfully.")

    def export_excel(self):
        if not self.report_data:
            messagebox.showwarning("No Data", "Load a report before exporting.")
            return
        ExportService.export_excel(self.report_data, self.columns, f"{self.report_name}.xlsx")
        messagebox.showinfo("Success", f"{self.report_name}.xlsx exported successfully.")

    def export_pdf(self):
        if not self.report_data:
            messagebox.showwarning("No Data", "Load a report before exporting.")
            return
        ExportService.export_pdf(self.report_data, self.columns, f"{self.report_name}.pdf")
        messagebox.showinfo("Success", f"{self.report_name}.pdf exported successfully.")