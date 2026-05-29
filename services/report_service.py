from database.db import get_connection


class ReportService:

    # ======================================================
    # DAILY REPORT
    # ======================================================

    @staticmethod
    def get_daily_report():

        conn = get_connection()

        cursor = conn.cursor()

        query = """
            SELECT
                name,
                membership_plan,
                join_date

            FROM members

            WHERE join_date = CURRENT_DATE
        """

        cursor.execute(query)

        rows = cursor.fetchall()

        conn.close()

        return rows

    # ======================================================
    # MONTHLY REVENUE REPORT
    # ======================================================

    @staticmethod
    def get_monthly_revenue_report():

        conn = get_connection()

        cursor = conn.cursor()

        query = """
            SELECT
                payment_date,
                amount,
                payment_method

            FROM payments

            WHERE
                EXTRACT(MONTH FROM payment_date)
                =
                EXTRACT(MONTH FROM CURRENT_DATE)
        """

        cursor.execute(query)

        rows = cursor.fetchall()

        conn.close()

        return rows

    # ======================================================
    # ATTENDANCE REPORT
    # ======================================================

    @staticmethod
    def get_attendance_report():

        conn = get_connection()

        cursor = conn.cursor()

        query = """
            SELECT
                member_id,
                attendance_date,
                TO_CHAR(
                    checkin_time,
                    'HH24:MI:SS'
                ),
                TO_CHAR(
                    checkout_time,
                    'HH24:MI:SS'
                )

            FROM attendance

            ORDER BY attendance_date DESC
        """

        cursor.execute(query)

        rows = cursor.fetchall()

        conn.close()

        return rows

    # ======================================================
    # EXPIRY REPORT
    # ======================================================

    @staticmethod
    def get_expiry_report():

        conn = get_connection()

        cursor = conn.cursor()

        query = """
            SELECT
                name,
                membership_plan,
                expiry_date

            FROM members

            WHERE expiry_date <= CURRENT_DATE + INTERVAL '7 days'
        """

        cursor.execute(query)

        rows = cursor.fetchall()

        conn.close()

        return rows

    # ======================================================
    # PAYMENT REPORT
    # ======================================================

    @staticmethod
    def get_payment_report():

        conn = get_connection()

        cursor = conn.cursor()

        query = """
            SELECT
                payment_id,
                member_id,
                amount,
                payment_method,
                payment_date

            FROM payments

            ORDER BY payment_date DESC
        """

        cursor.execute(query)

        rows = cursor.fetchall()

        conn.close()

        return rows