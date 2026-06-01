# pyrefly: ignore [missing-import]
import ttkbootstrap as tb
from tkinter import ttk
from services.assignment_service import AssignmentService


class AssignmentUI:

    def __init__(self, root):

        self.root = root

        # ================= MAIN FRAME =================
        self.frame = tb.Frame(root, padding=20)
        self.frame.pack(fill="both", expand=True)

        # Allow main frame to expand
        self.frame.rowconfigure(2, weight=1)
        self.frame.columnconfigure(0, weight=1)

        # ================= TITLE =================
        tb.Label(
            self.frame,
            text="Member Plan & Trainer Assignments",
            font=("Arial", 24, "bold")
        ).grid(row=0, column=0, pady=(10, 20), sticky="w")

        # ================= SEARCH BAR =================
        search_frame = tb.Frame(self.frame)
        search_frame.grid(row=1, column=0, pady=(0, 15), sticky="ew")

        tb.Label(
            search_frame,
            text="Search Assignments:",
            font=("Arial", 10, "bold")
        ).pack(side="left", padx=(0, 10))

        self.search_entry = tb.Entry(
            search_frame,
            width=30
        )
        self.search_entry.pack(side="left", padx=5, fill="x", expand=True)

        # Bind Enter key to search trigger
        self.search_entry.bind("<Return>", lambda event: self.search_assignments())

        tb.Button(
            search_frame,
            text="Search",
            bootstyle="primary",
            command=self.search_assignments
        ).pack(side="left", padx=5)

        tb.Button(
            search_frame,
            text="Show All",
            bootstyle="secondary",
            command=self.load_data
        ).pack(side="left", padx=5)

        # ================= TREEVIEW FRAME =================
        tree_frame = tb.Frame(self.frame)
        tree_frame.grid(row=2, column=0, sticky="nsew")

        # Expand Treeview inside frame
        tree_frame.columnconfigure(0, weight=1)
        tree_frame.rowconfigure(0, weight=1)

        columns = (
            "Member",
            "Trainer Assigned",
            "Workout Plan",
            "Diet Plan",
            "Join Date",
            "Expiry Date"
        )

        self.tree = ttk.Treeview(
            tree_frame,
            columns=columns,
            show="headings",
            selectmode="browse"
        )

        # Setup column headers and alignments
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=150, anchor="center")

        self.tree.grid(row=0, column=0, sticky="nsew")

        # ================= SCROLLBAR =================
        scrollbar = ttk.Scrollbar(
            tree_frame,
            orient="vertical",
            command=self.tree.yview
        )
        self.tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.grid(row=0, column=1, sticky="ns")

        # Load initial data
        self.load_data()

    def load_data(self):
        # Clear search box
        self.search_entry.delete(0, "end")

        # Clear treeview rows
        for row in self.tree.get_children():
            self.tree.delete(row)

        # Fetch and load all assignments
        rows = AssignmentService.get_assignments()
        for row in rows:
            # Parse dates if they are present and format nicely
            formatted_row = list(row)
            # format join_date and expiry_date if they are date objects or strings
            for i in [4, 5]:
                if formatted_row[i]:
                    try:
                        # Assuming date format might be YYYY-MM-DD or datetime
                        if hasattr(formatted_row[i], "strftime"):
                            formatted_row[i] = formatted_row[i].strftime("%m/%d/%Y")
                    except Exception:
                        pass
            self.tree.insert("", "end", values=formatted_row)

    def search_assignments(self):
        keyword = self.search_entry.get().strip().lower()
        if not keyword:
            self.load_data()
            return

        for row in self.tree.get_children():
            self.tree.delete(row)

        rows = AssignmentService.get_assignments()
        for row in rows:
            # row elements: (m.name, t.trainer_name, w.workout_name, d.diet_name, m.join_date, m.expiry_date)
            member_name = str(row[0] or "").lower()
            trainer_name = str(row[1] or "").lower()
            workout_name = str(row[2] or "").lower()
            diet_name = str(row[3] or "").lower()

            if (keyword in member_name or 
                keyword in trainer_name or 
                keyword in workout_name or 
                keyword in diet_name):
                
                formatted_row = list(row)
                for i in [4, 5]:
                    if formatted_row[i]:
                        try:
                            if hasattr(formatted_row[i], "strftime"):
                                formatted_row[i] = formatted_row[i].strftime("%m/%d/%Y")
                        except Exception:
                            pass
                self.tree.insert("", "end", values=formatted_row)