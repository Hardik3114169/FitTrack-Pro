# pyrefly: ignore [missing-import]
import ttkbootstrap as tb

from tkinter import ttk, messagebox,Toplevel

from models.workout_plan_model import WorkoutPlan
from services.workout_service import WorkoutService

from services.member_service import MemberService
from services.workout_assignment_service import WorkoutAssignmentService


class WorkoutUI:

    def __init__(self, root):

        self.root = root
        self.selected_workout_id = None

        self.frame = tb.Frame(root, padding=20)
        self.frame.pack(fill="both", expand=True)

        # ================= TITLE =================

        tb.Label(
            self.frame,
            text="Workout Plan Management",
            font=("Arial", 24, "bold")
        ).grid(row=0, column=0, columnspan=4, pady=20)

        # ================= GRID RESPONSIVE =================

        self.frame.grid_columnconfigure(0, weight=0)
        self.frame.grid_columnconfigure(1, weight=1)
        self.frame.grid_columnconfigure(2, weight=0)
        self.frame.grid_columnconfigure(3, weight=1)

        # ================= WORKOUT NAME =================

        tb.Label(
            self.frame,
            text="Workout Name"
        ).grid(row=1, column=0, padx=(20, 10), pady=6, sticky="w")

        self.workout_name_entry = tb.Entry(self.frame, width=30)
        self.workout_name_entry.grid(row=1, column=1, padx=(0, 20), pady=6, sticky="ew")

        # ================= GOAL TYPE =================

        tb.Label(
            self.frame,
            text="Goal Type"
        ).grid(row=2, column=0, padx=(20, 10), pady=6, sticky="w")

        self.goal_box = ttk.Combobox(
            self.frame,
            values=["Fat Loss", "Muscle Gain", "Strength Training"],
            width=27,
            state="readonly"
        )
        self.goal_box.grid(row=2, column=1, padx=(0, 20), pady=6, sticky="ew")

        # ================= DURATION =================

        tb.Label(
            self.frame,
            text="Duration"
        ).grid(row=3, column=0, padx=(20, 10), pady=6, sticky="w")

        self.duration_entry = tb.Entry(self.frame, width=30)
        self.duration_entry.grid(row=3, column=1, padx=(0, 20), pady=6, sticky="ew")

        # ================= EXERCISES =================

        tb.Label(
            self.frame,
            text="Exercises"
        ).grid(row=1, column=2, padx=(20, 10), pady=6, sticky="nw")

        self.exercise_text = tb.Text(self.frame, width=40, height=10)
        self.exercise_text.grid(row=1, column=3, rowspan=4, padx=(0, 20), pady=6, sticky="ew")

        # ================= BUTTON FRAME =================

        button_frame = tb.Frame(self.frame)
        button_frame.grid(row=5, column=0, columnspan=4, pady=20, sticky="ew")

        for col_idx in range(4):
            button_frame.columnconfigure(col_idx, weight=1)

        # ================= BUTTONS =================

        tb.Button(
            button_frame,
            text="Add Workout",
            bootstyle="success",
            command=self.add_workout
        ).grid(row=0, column=0, padx=10, sticky="ew")

        tb.Button(
            button_frame,
            text="Update Workout",
            bootstyle="warning",
            command=self.update_workout
        ).grid(row=0, column=1, padx=10, sticky="ew")

        tb.Button(
            button_frame,
            text="Delete Workout",
            bootstyle="danger",
            command=self.delete_workout
        ).grid(row=0, column=2, padx=10, sticky="ew")


        tb.Button(
            button_frame,
            text="Assign To Member",
            bootstyle="info",
            command=self.assign_workout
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

        columns = ("Workout ID", "Workout Name", "Goal", "Duration", "Exercises")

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

        self.tree.bind("<<TreeviewSelect>>", self.select_workout)

        # ================= SCROLLBAR =================

        scrollbar = ttk.Scrollbar(
            tree_frame,
            orient="vertical",
            command=self.tree.yview
        )
        self.tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.grid(row=0, column=1, sticky="ns")

        self.load_workouts()

    
    # ADD WORKOUT
    

    def add_workout(self):

        try:
            workout = WorkoutPlan(
                workout_name=self.workout_name_entry.get(),
                goal_type=self.goal_box.get(),
                duration=self.duration_entry.get(),
                exercises=self.exercise_text.get("1.0", "end")
            )

            WorkoutService.add_workout(workout)

            messagebox.showinfo("Success", "Workout Plan Added Successfully")

            self.clear_fields()
            self.load_workouts()

        except Exception as e:
            messagebox.showerror("Error", str(e))

    
    # LOAD WORKOUTS
    

    def load_workouts(self):

        for row in self.tree.get_children():
            self.tree.delete(row)

        rows = WorkoutService.get_all_workouts()

        for row in rows:
            self.tree.insert("", "end", values=row)

    
    # SELECT WORKOUT
    

    def select_workout(self, event):

        selected = self.tree.focus()

        if not selected:
            return

        values = self.tree.item(selected, "values")

        workout_id = values[0]

        # Fill form fields with selected row data
        self.clear_fields()
        
        self.selected_workout_id = workout_id
        self.workout_name_entry.insert(0, values[1])
        self.goal_box.set(values[2])
        self.duration_entry.insert(0, values[3])
        self.exercise_text.insert("1.0", values[4])

    
    # UPDATE WORKOUT
    

    def update_workout(self):

        if not self.selected_workout_id:
            messagebox.showwarning("Warning", "Select a workout first")
            return

        try:
            workout = WorkoutPlan(
                workout_name=self.workout_name_entry.get(),
                goal_type=self.goal_box.get(),
                duration=self.duration_entry.get(),
                exercises=self.exercise_text.get("1.0", "end")
            )

            WorkoutService.update_workout(self.selected_workout_id, workout)

            messagebox.showinfo("Success", "Workout Updated Successfully")

            self.clear_fields()
            self.load_workouts()

        except Exception as e:
            messagebox.showerror("Error", str(e))

    
    # DELETE WORKOUT
    

    def delete_workout(self):

        if not self.selected_workout_id:
            messagebox.showwarning("Warning", "Select workout first")
            return

        answer = messagebox.askyesno("Confirm", "Delete this workout plan?")

        if answer:
            WorkoutService.delete_workout(self.selected_workout_id)
            messagebox.showinfo("Success", "Workout Deleted Successfully")
            self.clear_fields()
            self.load_workouts()

    
    # CLEAR FIELDS
    

    def clear_fields(self):

        self.workout_name_entry.delete(0, "end")
        self.duration_entry.delete(0, "end")
        self.goal_box.set("")  # reset combobox
        self.exercise_text.delete("1.0", "end")
        self.selected_workout_id = None


    def assign_workout(self):

        selected = self.tree.focus()

        if not selected:

            messagebox.showwarning(
                "Warning",
                "Select workout plan"
            )

            return

        values = self.tree.item(
            selected,
            "values"
        )

        workout_id = values[0]

        win = Toplevel()

        win.title("Assign Workout")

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

        members = MemberService.get_all_members()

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

            WorkoutAssignmentService.assign_workout(

                member_id,

                workout_id
            )

            messagebox.showinfo(

                "Success",

                "Workout Assigned"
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