from database.db import get_connection


class WorkoutAssignmentService:

    @staticmethod
    def assign_workout(
        member_id,
        workout_id
    ):

        conn = get_connection()

        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO workout_assignments
            (
                member_id,
                workout_id
            )
            VALUES
            (
                %s,
                %s
            )
            """,
            (
                member_id,
                workout_id
            )
        )

        conn.commit()

        conn.close()