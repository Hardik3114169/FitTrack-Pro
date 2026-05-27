from database.db import get_connection

from datetime import datetime


class PaymentService:
    """Service for recording payments and calculating revenue summaries."""

    # ======================================================
    # ADD PAYMENT
    # ======================================================

    @staticmethod
    def add_payment(payment):

        conn = get_connection()

        cursor = conn.cursor()

        query = """
            INSERT INTO payments
    (
        member_id,
        amount,
        payment_date,
        payment_method,
        total_fee,
        pending_due,
        gst_amount,
        invoice_number,
        is_renewal
    )

    VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)
"""

        data = (
                payment.member_id,
                payment.amount,
                datetime.now(),
                payment.payment_method,
                payment.total_fee,
                payment.pending_due,
                payment.gst_amount,
                payment.invoice_number,
                payment.is_renewal
        )

        cursor.execute(query, data)

        conn.commit()

        conn.close()

    # ======================================================
    # GET ALL PAYMENTS
    # ======================================================

    @staticmethod
    def get_all_payments():

        conn = get_connection()

        cursor = conn.cursor()

        query = """
           SELECT
                p.payment_id,
                m.name,
                p.amount,
                p.gst_amount,
                p.pending_due,
                p.payment_method,
                p.invoice_number,
                p.payment_date,
                p.is_renewal

            FROM payments p

            JOIN members m
            ON p.member_id = m.member_id

            ORDER BY p.payment_id DESC
        """

        cursor.execute(query)

        rows = cursor.fetchall()

        conn.close()

        return rows

    # ======================================================
    # TOTAL REVENUE
    # ======================================================

    @staticmethod
    def get_total_revenue():

        conn = get_connection()

        cursor = conn.cursor()

        query = """
            SELECT COALESCE(SUM(amount), 0)
            FROM payments
        """

        cursor.execute(query)

        total = cursor.fetchone()[0]

        conn.close()

        return total

    @staticmethod
    def get_latest_payment(member_id):

        conn = get_connection()

        cursor = conn.cursor()

        query = """
            SELECT
                amount,
                payment_method

            FROM payments

            WHERE member_id=%s

            ORDER BY payment_id DESC

            LIMIT 1
        """

        cursor.execute(
            query,
            (member_id,)
        )

        payment = cursor.fetchone()

        conn.close()

        return payment