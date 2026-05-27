from database.db import get_connection


class WorkoutService:
    """Service module for workout plan CRUD operations."""

    # ======================================================
    # ADD WORKOUT
    # ======================================================

    @staticmethod
    def add_workout(workout):

        conn = get_connection()

        cursor = conn.cursor()

        query = """
            INSERT INTO workout_plans
            (
                workout_name,
                goal_type,
                duration,
                exercises
            )

            VALUES (%s,%s,%s,%s)
        """

        data = (
            workout.workout_name,
            workout.goal_type,
            workout.duration,
            workout.exercises
        )

        cursor.execute(query, data)

        conn.commit()

        conn.close()

    # ======================================================
    # GET ALL WORKOUTS
    # ======================================================

    @staticmethod
    def get_all_workouts():

        conn = get_connection()

        cursor = conn.cursor()

        query = """
            SELECT
                workout_id,
                workout_name,
                goal_type,
                duration,
                exercises

            FROM workout_plans

            ORDER BY workout_id ASC
        """

        cursor.execute(query)

        rows = cursor.fetchall()

        conn.close()

        return rows

    # ======================================================
    # UPDATE WORKOUT
    # ======================================================

    @staticmethod
    def update_workout(workout_id, workout):

        conn = get_connection()
        cursor = conn.cursor()

        query = """
            UPDATE workout_plans
            SET
                workout_name=%s,
                goal_type=%s,
                duration=%s,
                exercises=%s
            WHERE workout_id=%s
        """

        data = (
            workout.workout_name,
            workout.goal_type,
            workout.duration,
            workout.exercises,
            workout_id
        )

        cursor.execute(query, data)
        conn.commit()
        conn.close()

    # ======================================================
    # DELETE WORKOUT
    # ======================================================

    @staticmethod
    def delete_workout(workout_id):

        conn = get_connection()
        cursor = conn.cursor()

        query = """
            DELETE FROM workout_plans
            WHERE workout_id=%s
        """

        cursor.execute(query, (workout_id,))
        conn.commit()
        conn.close()
