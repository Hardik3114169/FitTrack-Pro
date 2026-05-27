from database.db import get_connection


class DietService:
    """Service for diet plan data access and updates."""

    # ======================================================
    # ADD DIET
    # ======================================================

    @staticmethod
    def add_diet(diet):

        conn = get_connection()

        cursor = conn.cursor()

        query = """
            INSERT INTO diet_plans
            (
                diet_name,
                calories,
                meal_plan,
                goal_type
            )

            VALUES (%s,%s,%s,%s)
        """

        data = (
            diet.diet_name,
            diet.calories,
            diet.meal_plan,
            diet.goal_type
        )

        cursor.execute(query, data)

        conn.commit()

        conn.close()

    # ======================================================
    # GET ALL DIETS
    # ======================================================

    @staticmethod
    def get_all_diets():

        conn = get_connection()

        cursor = conn.cursor()

        query = """
            SELECT
                diet_id,
                diet_name,
                calories,
                goal_type,
                meal_plan

            FROM diet_plans

            ORDER BY diet_id ASC
        """

        cursor.execute(query)

        rows = cursor.fetchall()

        conn.close()

        return rows

    # ======================================================
    # UPDATE DIET
    # ======================================================

    @staticmethod
    def update_diet(diet_id, diet):

        conn = get_connection()
        cursor = conn.cursor()

        query = """
            UPDATE diet_plans
            SET
                diet_name=%s,
                calories=%s,
                meal_plan=%s,
                goal_type=%s
            WHERE diet_id=%s
        """

        data = (
            diet.diet_name,
            diet.calories,
            diet.meal_plan,
            diet.goal_type,
            diet_id
        )

        cursor.execute(query, data)
        conn.commit()
        conn.close()

    # ======================================================
    # DELETE DIET
    # ======================================================

    @staticmethod
    def delete_diet(diet_id):

        conn = get_connection()
        cursor = conn.cursor()

        query = """
            DELETE FROM diet_plans
            WHERE diet_id=%s
        """

        cursor.execute(query, (diet_id,))
        conn.commit()
        conn.close()
