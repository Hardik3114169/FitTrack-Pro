from database.db import get_connection

# function for quick dashboard metrics and day-to-day summaries and actions
class DailyUpdateService:
    """."""

    # ======================================================
    # TODAY NEW MEMBERS
    # ======================================================

    @staticmethod
    def get_today_new_members():

        conn = get_connection()

        cursor = conn.cursor()

        query = """
            SELECT COUNT(*)

            FROM members

            WHERE join_date = CURRENT_DATE
        """

        cursor.execute(query)

        total = cursor.fetchone()[0]

        conn.close()

        return total

    # ======================================================
    # TODAY ATTENDANCE
    # ======================================================

    @staticmethod
    def get_today_attendance():

        conn = get_connection()

        cursor = conn.cursor()

        query = """
            SELECT COUNT(*)

            FROM attendance

            WHERE attendance_date = CURRENT_DATE
        """

        cursor.execute(query)

        total = cursor.fetchone()[0]

        conn.close()

        return total

    # ======================================================
    # TODAY PAYMENTS
    # ======================================================

    @staticmethod
    def get_today_payments():

        conn = get_connection()

        cursor = conn.cursor()

        query = """
            SELECT COALESCE(SUM(amount),0)

            FROM payments

            WHERE DATE(payment_date)=CURRENT_DATE
        """

        cursor.execute(query)

        total = cursor.fetchone()[0]

        conn.close()

        return total

    
    # EXPIRING MEMBERSHIPS TODAY
    

    @staticmethod
    def get_expiring_today():

        conn = get_connection()

        cursor = conn.cursor()

        query = """
            SELECT COUNT(*)

            FROM members

            WHERE expiry_date = CURRENT_DATE
        """

        cursor.execute(query)

        total = cursor.fetchone()[0]

        conn.close()

        return total

    
    # BIRTHDAY MEMBERS
    
    @staticmethod
    def get_birthday_members():

        conn = get_connection()

        cursor = conn.cursor()

        query = """
            SELECT
                name

            FROM members

            WHERE
                EXTRACT(MONTH FROM date_of_birth)
                =
                EXTRACT(MONTH FROM CURRENT_DATE)

            AND

                EXTRACT(DAY FROM date_of_birth)
                =
                EXTRACT(DAY FROM CURRENT_DATE)
        """

        cursor.execute(query)

        rows = cursor.fetchall()

        conn.close()

        return rows

    
    # PENDING PAYMENTS
    
    @staticmethod
    def get_pending_payments():

        conn = get_connection()

        cursor = conn.cursor()

        query = """
            SELECT COUNT(*)

            FROM payments

            WHERE pending_due > 0
        """

        cursor.execute(query)

        total = cursor.fetchone()[0]

        conn.close()

        return total
    
    # ======================================================
    # EXPIRED MEMBERS
    # ======================================================

    @staticmethod
    def get_expired_members():

        conn = get_connection()

        cursor = conn.cursor()

        query = """
            SELECT COUNT(*)

            FROM members

            WHERE expiry_date < CURRENT_DATE
        """

        cursor.execute(query)

        total = cursor.fetchone()[0]

        conn.close()

        return total
    
    
    # ======================================================
    # MONTHLY REVENUE
    # ======================================================

    @staticmethod
    def get_monthly_revenue():

        conn = get_connection()

        cursor = conn.cursor()

        query = """
            SELECT COALESCE(SUM(amount),0)

            FROM payments

            WHERE
                EXTRACT(MONTH FROM payment_date)
                =
                EXTRACT(MONTH FROM CURRENT_DATE)
        """

        cursor.execute(query)

        total = cursor.fetchone()[0]

        conn.close()

        return total