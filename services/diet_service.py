from database.db import get_connection

class DietService:
   
    # Adds the diet into the database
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

    # Fetches all the diets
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

    # Updates the diet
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

    # Deletes the diet
    @staticmethod
    def delete_diet(diet_id):

        conn = get_connection()
        cursor = conn.cursor()

        # Delete related assignments first (foreign key constraint)
        cursor.execute(
            "DELETE FROM diet_assignments WHERE diet_id=%s",
            (diet_id,)
        )

        # Now safe to delete the diet plan
        cursor.execute(
            "DELETE FROM diet_plans WHERE diet_id=%s",
            (diet_id,)
        )

        conn.commit()
        conn.close()
