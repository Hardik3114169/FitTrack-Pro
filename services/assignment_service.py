from database.db import get_connection


class AssignmentService:

    @staticmethod
    def get_assignments():

        conn = get_connection()

        cursor = conn.cursor()

        cursor.execute("""
            SELECT

                m.name,

                t.trainer_name,

                w.workout_name,

                d.diet_name,

                m.join_date,

                m.expiry_date

            FROM members m

            LEFT JOIN trainers t
            ON m.trainer_id = t.trainer_id

            LEFT JOIN workout_assignments wa
            ON m.member_id = wa.member_id

            LEFT JOIN workout_plans w
            ON wa.workout_id = w.workout_id

            LEFT JOIN diet_assignments da
            ON m.member_id = da.member_id

            LEFT JOIN diet_plans d
            ON da.diet_id = d.diet_id

            ORDER BY m.name
        """)

        rows = cursor.fetchall()

        conn.close()

        return rows