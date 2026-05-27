class WorkoutPlan:
    """Represents a workout plan with a set of exercises."""

    def __init__(

        self,

        workout_name,

        goal_type,

        duration,

        exercises
    ):

        self.workout_name = workout_name

        self.goal_type = goal_type

        self.duration = duration

        self.exercises = exercises