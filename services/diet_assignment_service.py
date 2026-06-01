from database.db import get_connection


class DietAssignmentService:

    @staticmethod
    def assign_diet(
        member_id,
        diet_id
    ):

        conn = get_connection()

        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO diet_assignments
            (
                member_id,
                diet_id
            )
            VALUES
            (
                %s,
                %s
            )
            """,
            (
                member_id,
                diet_id
            )
        )

        conn.commit()

        conn.close()