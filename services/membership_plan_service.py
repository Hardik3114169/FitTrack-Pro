from database.db import get_connection


class MembershipPlanService:
    """Service for managing membership plans and plan details."""

    # ======================================================
    # ADD PLAN
    # ======================================================

    @staticmethod
    def add_plan(plan):

        conn = get_connection()

        cursor = conn.cursor()

        query = """
            INSERT INTO membership_plans
            (
                plan_name,
                duration_days,
                price,
                benefits
            )

            VALUES (%s,%s,%s,%s)
        """

        data = (
            plan.plan_name,
            plan.duration_days,
            plan.price,
            plan.benefits
        )

        cursor.execute(query, data)

        conn.commit()

        conn.close()

    # ======================================================
    # GET ALL PLANS
    # ======================================================

    @staticmethod
    def get_all_plans():

        conn = get_connection()

        cursor = conn.cursor()

        query = """
            SELECT
                plan_id,
                plan_name,
                duration_days,
                price,
                benefits

            FROM membership_plans

            ORDER BY plan_id ASC
        """

        cursor.execute(query)

        rows = cursor.fetchall()

        conn.close()

        return rows

    # ======================================================
    # UPDATE PLAN
    # ======================================================

    @staticmethod
    def update_plan(plan_id, plan):

        conn = get_connection()
        cursor = conn.cursor()

        query = """
            UPDATE membership_plans
            SET
                plan_name=%s,
                duration_days=%s,
                price=%s,
                benefits=%s
            WHERE plan_id=%s
        """

        data = (
            plan.plan_name,
            plan.duration_days,
            plan.price,
            plan.benefits,
            plan_id
        )

        cursor.execute(query, data)
        conn.commit()
        conn.close()

    # ======================================================
    # DELETE PLAN
    # ======================================================

    @staticmethod
    def delete_plan(plan_id):

        conn = get_connection()
        cursor = conn.cursor()

        query = """
            DELETE FROM membership_plans
            WHERE plan_id=%s
        """

        cursor.execute(query, (plan_id,))
        conn.commit()
        conn.close()

    # ======================================================
    # GET PLAN NAMES
    # ======================================================

    @staticmethod
    def get_plan_names():

        conn = get_connection()

        cursor = conn.cursor()

        query = """
            SELECT plan_name
            FROM membership_plans
            ORDER BY plan_name ASC
        """

        cursor.execute(query)

        rows = cursor.fetchall()

        conn.close()

        return [row[0] for row in rows]


    # ======================================================
    # GET PLAN DETAILS
    # ======================================================

    @staticmethod
    def get_plan_details(plan_name):

        conn = get_connection()

        cursor = conn.cursor()

        query = """
            SELECT
                duration_days,
                price

            FROM membership_plans

            WHERE plan_name=%s
        """

        cursor.execute(
            query,
            (plan_name,)
        )

        plan = cursor.fetchone()

        conn.close()

        return plan