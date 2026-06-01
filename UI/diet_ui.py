# pyrefly: ignore [missing-import]
import ttkbootstrap as tb

from tkinter import ttk, messagebox, Toplevel

from models.diet_plan_model import DietPlan
from services.diet_service import DietService
from services.member_service import MemberService
from services.diet_assignment_service import DietAssignmentService


class DietUI:
    """UI for diet plan creation and maintenance."""

    def __init__(self, root):

        self.root = root
        self.selected_diet_id = None

        self.frame = tb.Frame(root, padding=20)
        self.frame.pack(fill="both", expand=True)

        # ================= TITLE =================

        tb.Label(
            self.frame,
            text="Diet Plan Management",
            font=("Arial", 24, "bold")
        ).grid(row=0, column=0, columnspan=4, pady=20)

        # ================= GRID RESPONSIVE =================

        self.frame.grid_columnconfigure(0, weight=0)
        self.frame.grid_columnconfigure(1, weight=1)
        self.frame.grid_columnconfigure(2, weight=0)
        self.frame.grid_columnconfigure(3, weight=1)

        # ================= DIET NAME =================

        tb.Label(
            self.frame,
            text="Diet Name"
        ).grid(row=1, column=0, padx=(20, 10), pady=6, sticky="w")

        self.diet_name_entry = tb.Entry(self.frame, width=30)
        self.diet_name_entry.grid(row=1, column=1, padx=(0, 20), pady=6, sticky="ew")

        # ================= CALORIES =================

        tb.Label(
            self.frame,
            text="Calories"
        ).grid(row=2, column=0, padx=(20, 10), pady=6, sticky="w")

        self.calories_entry = tb.Entry(self.frame, width=30)
        self.calories_entry.grid(row=2, column=1, padx=(0, 20), pady=6, sticky="ew")

        # ================= GOAL TYPE =================

        tb.Label(
            self.frame,
            text="Goal Type"
        ).grid(row=3, column=0, padx=(20, 10), pady=6, sticky="w")

        self.goal_box = ttk.Combobox(
            self.frame,
            values=["Fat Loss", "Muscle Gain", "Strength Training"],
            width=27,
            state="readonly"
        )
        self.goal_box.grid(row=3, column=1, padx=(0, 20), pady=6, sticky="ew")

        # ================= MEAL PLAN =================

        tb.Label(
            self.frame,
            text="Meal Suggestions"
        ).grid(row=1, column=2, padx=(20, 10), pady=6, sticky="nw")

        self.meal_text = tb.Text(self.frame, width=40, height=10)
        self.meal_text.grid(row=1, column=3, rowspan=4, padx=(0, 20), pady=6, sticky="ew")

        # ================= BUTTON FRAME =================

        button_frame = tb.Frame(self.frame)
        button_frame.grid(row=5, column=0, columnspan=4, pady=20, sticky="ew")

        for col_idx in range(4):
            button_frame.columnconfigure(col_idx, weight=1)

        # ================= BUTTONS =================

        tb.Button(
            button_frame,
            text="Add Diet",
            bootstyle="success",
            command=self.add_diet
        ).grid(row=0, column=0, padx=10, sticky="ew")

        tb.Button(
            button_frame,
            text="Update Diet",
            bootstyle="warning",
            command=self.update_diet
        ).grid(row=0, column=1, padx=10, sticky="ew")

        tb.Button(
            button_frame,
            text="Delete Diet",
            bootstyle="danger",
            command=self.delete_diet
        ).grid(row=0, column=2, padx=10, sticky="ew")


        tb.Button(
            button_frame,
            text="Assign To Member",
            bootstyle="info",
            command=self.assign_diet
        ).grid(
            row=0,
            column=3,
            padx=10,
            sticky="ew"
        )

        # ================= TREEVIEW FRAME =================

        tree_frame = tb.Frame(self.frame)
        tree_frame.grid(
            row=6, column=0, columnspan=4,
            sticky="nsew", padx=20, pady=10
        )
        tree_frame.columnconfigure(0, weight=1)
        tree_frame.rowconfigure(0, weight=1)

        columns = ("Diet ID", "Diet Name", "Calories", "Goal", "Meal Suggestions")

        self.tree = ttk.Treeview(
            tree_frame,
            columns=columns,
            show="headings",
            height=15
        )

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=180, anchor="center")

        self.tree.grid(row=0, column=0, sticky="nsew")

        self.tree.bind("<<TreeviewSelect>>", self.select_diet)

        # ================= SCROLLBAR =================

        scrollbar = ttk.Scrollbar(
            tree_frame,
            orient="vertical",
            command=self.tree.yview
        )
        self.tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.grid(row=0, column=1, sticky="ns")

        self.load_diets()

    
    # ADD DIET
    

    def add_diet(self):

        try:
            diet = DietPlan(
                diet_name=self.diet_name_entry.get(),
                calories=self.calories_entry.get(),
                meal_plan=self.meal_text.get("1.0", "end"),
                goal_type=self.goal_box.get()
            )

            DietService.add_diet(diet)

            messagebox.showinfo("Success", "Diet Plan Added Successfully")

            self.clear_fields()
            self.load_diets()

        except Exception as e:
            messagebox.showerror("Error", str(e))

    
    # LOAD DIETS
    

    def load_diets(self):

        for row in self.tree.get_children():
            self.tree.delete(row)

        rows = DietService.get_all_diets()

        for row in rows:
            self.tree.insert("", "end", values=row)

    
    # SELECT DIET
    

    def select_diet(self, event):

        selected = self.tree.focus()

        if not selected:
            return

        values = self.tree.item(selected, "values")

        diet_id = values[0]

        # Populate form fields from the selected row
        self.clear_fields()
        
        self.selected_diet_id = diet_id
        self.diet_name_entry.insert(0, values[1])
        self.calories_entry.insert(0, values[2])
        self.goal_box.set(values[3])
        self.meal_text.insert("1.0", values[4])

    
    # UPDATE DIET
    

    def update_diet(self):

        if not self.selected_diet_id:
            messagebox.showwarning("Warning", "Select a diet first")
            return

        try:
            diet = DietPlan(
                diet_name=self.diet_name_entry.get(),
                calories=self.calories_entry.get(),
                meal_plan=self.meal_text.get("1.0", "end"),
                goal_type=self.goal_box.get()
            )

            DietService.update_diet(self.selected_diet_id, diet)

            messagebox.showinfo("Success", "Diet Plan Updated Successfully")

            self.clear_fields()
            self.load_diets()

        except Exception as e:
            messagebox.showerror("Error", str(e))

    
    # DELETE DIET
   

    def delete_diet(self):

        if not self.selected_diet_id:
            messagebox.showwarning("Warning", "Select diet first")
            return

        answer = messagebox.askyesno("Confirm", "Delete this diet plan?")

        if answer:
            DietService.delete_diet(self.selected_diet_id)
            messagebox.showinfo("Success", "Diet Deleted Successfully")
            self.clear_fields()
            self.load_diets()

    
    # CLEAR FIELDS
    

    def clear_fields(self):

        self.diet_name_entry.delete(0, "end")
        self.calories_entry.delete(0, "end")
        self.goal_box.set("")  # reset combobox
        self.meal_text.delete("1.0", "end")
        self.selected_diet_id = None



    def assign_diet(self):

        selected = self.tree.focus()

        if not selected:

            messagebox.showwarning(
                "Warning",
                "Select diet plan"
            )

            return

        values = self.tree.item(
            selected,
            "values"
        )

        diet_id = values[0]

        win = Toplevel()

        win.title("Assign Diet")

        tb.Label(
            win,
            text="Select Member"
        ).pack(
            pady=10
        )

        member_box = ttk.Combobox(
            win,
            width=30
        )

        members = (
            MemberService.get_all_members()
        )

        member_map = {}

        names = []

        for m in members:

            names.append(m[1])

            member_map[m[1]] = m[0]

        member_box["values"] = names

        member_box.pack(
            pady=10
        )

        def save():

            member_id = member_map[
                member_box.get()
            ]

            DietAssignmentService.assign_diet(

                member_id,

                diet_id
            )

            messagebox.showinfo(

                "Success",

                "Diet Assigned"
            )

            win.destroy()

        tb.Button(

            win,

            text="Assign",

            bootstyle="success",

            command=save

        ).pack(
            pady=10
        )