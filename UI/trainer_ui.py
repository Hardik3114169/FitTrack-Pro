import ttkbootstrap as tb # type: ignore

from tkinter import ttk, messagebox

from models.trainer_model import Trainer

from services.trainer_service import TrainerService


class TrainerUI:
    """Interface for trainer CRUD operations and roster management."""

    def __init__(self, root):

        self.root = root

        self.selected_trainer_id = None

        # ================= MAIN FRAME =================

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
            text="Trainer Management",
            font=("Arial", 24, "bold")
        ).grid(
            row=0,
            column=0,
            columnspan=4,
            pady=20
        )

        # ================= GRID RESPONSIVE =================

        self.frame.grid_columnconfigure(0, weight=0)
        self.frame.grid_columnconfigure(1, weight=1)

        # ================= FORM =================

        self.entries = {}

        fields = [
            ("Trainer Name", 1),
            ("Specialization", 2),
            ("Experience", 3),
            ("Contact Number", 4),
            ("Salary", 5)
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
                width=30
            )

            entry.grid(
                row=row,
                column=1,
                padx=(0, 20),
                pady=6,
                sticky="ew"
            )

            self.entries[label] = entry

        # ================= BUTTON FRAME =================

        button_frame = tb.Frame(self.frame)
        button_frame.grid(
            row=6,
            column=0,
            columnspan=2,
            pady=20,
            sticky="ew"
        )

        for col_idx in range(3):
            button_frame.columnconfigure(col_idx, weight=1)

        # ================= BUTTONS =================

        tb.Button(
            button_frame,
            text="Add Trainer",
            bootstyle="success",
            command=self.add_trainer
        ).grid(
            row=0,
            column=0,
            padx=10,
            sticky="ew"
        )

        tb.Button(
            button_frame,
            text="Update Trainer",
            bootstyle="warning",
            command=self.update_trainer
        ).grid(
            row=0,
            column=1,
            padx=10,
            sticky="ew"
        )

        tb.Button(
            button_frame,
            text="Delete Trainer",
            bootstyle="danger",
            command=self.delete_trainer
        ).grid(
            row=0,
            column=2,
            padx=10,
            sticky="ew"
        )

        # ================= SEARCH BAR =================

        search_frame = tb.Frame(self.frame)
        search_frame.grid(
            row=7,
            column=0,
            columnspan=2,
            pady=15,
            sticky="ew"
        )

        tb.Label(
            search_frame,
            text="Search Trainer:",
            font=("Arial", 10, "bold")
        ).pack(side="left", padx=(20, 10))

        self.search_entry = tb.Entry(
            search_frame,
            width=25
        )
        self.search_entry.pack(side="left", padx=10, fill="x", expand=True)

        tb.Button(
            search_frame,
            text="Search",
            bootstyle="primary",
            command=self.search_trainer
        ).pack(side="left", padx=10)

        tb.Button(
            search_frame,
            text="Show All",
            bootstyle="secondary",
            command=self.load_trainers
        ).pack(side="left", padx=(10, 20))

        # ================= TREEVIEW FRAME =================

        tree_frame = tb.Frame(self.frame)
        tree_frame.grid(
            row=8,
            column=0,
            columnspan=2,
            sticky="nsew",
            padx=20,
            pady=10
        )

        tree_frame.columnconfigure(0, weight=1)
        tree_frame.rowconfigure(0, weight=1)

        columns = (
            "ID",
            "Trainer Name",
            "Specialization",
            "Experience",
            "Contact",
            "Salary"
        )

        self.tree = ttk.Treeview(
            tree_frame,
            columns=columns,
            show="headings",
            height=12
        )

        for col in columns:

            self.tree.heading(
                col,
                text=col
            )

            self.tree.column(
                col,
                width=140,
                anchor="center"
            )

        self.tree.grid(
            row=0,
            column=0,
            sticky="nsew"
        )

        self.tree.bind(
            "<<TreeviewSelect>>",
            self.select_trainer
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

        # ================= LOAD DATA =================

        self.load_trainers()

    # ======================================================
    # ADD TRAINER
    # ======================================================

    def add_trainer(self):

        try:
            # Check for duplicate trainer
            existing_trainer = TrainerService.trainer_exists(
                self.entries["Contact Number"].get()
            )

            if existing_trainer:

                messagebox.showwarning(
                    "Duplicate Entry",
                    "Trainer already exists with this contact number"
                )

                return  

            trainer = Trainer(

                trainer_name=self.entries[
                    "Trainer Name"
                ].get(),

                specialization=self.entries[
                    "Specialization"
                ].get(),

                experience=self.entries[
                    "Experience"
                ].get(),

                contact_number=self.entries[
                    "Contact Number"
                ].get(),

                salary=self.entries[
                    "Salary"
                ].get()
            )

            TrainerService.add_trainer(
                trainer
            )

            messagebox.showinfo(
                "Success",
                "Trainer Added Successfully"
            )

            self.clear_fields()

            self.load_trainers()

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )

    # ======================================================
    # LOAD TRAINERS
    # ======================================================

    def load_trainers(self):

        for row in self.tree.get_children():

            self.tree.delete(row)

        rows = TrainerService.get_all_trainers()

        for row in rows:

            self.tree.insert(
                "",
                "end",
                values=row
            )

    # ======================================================
    # SELECT TRAINER
    # ======================================================

    def select_trainer(self, event):

        selected = self.tree.focus()

        if not selected:
            return

        values = self.tree.item(
            selected,
            "values"
        )

        self.selected_trainer_id = values[0]

        self.clear_fields()

        self.entries[
            "Trainer Name"
        ].insert(0, values[1])

        self.entries[
            "Specialization"
        ].insert(0, values[2])

        self.entries[
            "Experience"
        ].insert(0, values[3])

        self.entries[
            "Contact Number"
        ].insert(0, values[4])

        self.entries[
            "Salary"
        ].insert(0, values[5])

    # ======================================================
    # UPDATE TRAINER
    # ======================================================

    def update_trainer(self):

        if not self.selected_trainer_id:

            messagebox.showwarning(
                "Warning",
                "Select a trainer first"
            )

            return

        try:

            trainer = Trainer(

                trainer_name=self.entries[
                    "Trainer Name"
                ].get(),

                specialization=self.entries[
                    "Specialization"
                ].get(),

                experience=self.entries[
                    "Experience"
                ].get(),

                contact_number=self.entries[
                    "Contact Number"
                ].get(),

                salary=self.entries[
                    "Salary"
                ].get()
            )

            TrainerService.update_trainer(
                self.selected_trainer_id,
                trainer
            )

            messagebox.showinfo(
                "Success",
                "Trainer Updated Successfully"
            )

            self.clear_fields()

            self.load_trainers()

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )

    # ======================================================
    # DELETE TRAINER
    # ======================================================

    def delete_trainer(self):

        selected = self.tree.focus()

        if not selected:

            messagebox.showwarning(
                "Warning",
                "Select a trainer first"
            )

            return

        values = self.tree.item(
            selected,
            "values"
        )

        trainer_id = values[0]

        answer = messagebox.askyesno(
            "Confirm",
            "Delete this trainer?"
        )

        if answer:

            TrainerService.delete_trainer(
                trainer_id
            )

            messagebox.showinfo(
                "Success",
                "Trainer Deleted Successfully"
            )

            self.load_trainers()

    # ======================================================
    # SEARCH TRAINER
    # ======================================================

    def search_trainer(self):

        keyword = self.search_entry.get().lower()

        for row in self.tree.get_children():

            self.tree.delete(row)

        rows = TrainerService.get_all_trainers()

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

    # ======================================================
    # CLEAR FIELDS
    # ======================================================

    def clear_fields(self):

        for entry in self.entries.values():

            entry.delete(0, "end")