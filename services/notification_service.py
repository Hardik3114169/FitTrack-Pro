from services.settings_service import SettingsService
import psycopg2.extras # type: ignore

from database.db import get_connection

# pyrefly: ignore [missing-import]
from plyer import notification



class NotificationService:

    # ======================================================
    # EXPIRING TODAY
    # ======================================================

    @staticmethod
    def get_expiring_today():

        conn = get_connection()

        cursor = conn.cursor()

        query = """
            SELECT name

            FROM members

            WHERE expiry_date = CURRENT_DATE
        """

        cursor.execute(query)

        rows = cursor.fetchall()

        conn.close()

        return rows

    # ======================================================
    # EXPIRING IN 3 DAYS
    # ======================================================

    @staticmethod
    def get_expiring_in_3_days():

        conn = get_connection()

        cursor = conn.cursor()

        query = """
            SELECT name

            FROM members

            WHERE expiry_date = CURRENT_DATE + INTERVAL '3 days'
        """

        cursor.execute(query)

        rows = cursor.fetchall()

        conn.close()

        return rows

    # ======================================================
    # EXPIRING IN 7 DAYS
    # ======================================================

    @staticmethod
    def get_expiring_in_7_days():

        conn = get_connection()

        cursor = conn.cursor()

        query = """
            SELECT name

            FROM members

            WHERE expiry_date = CURRENT_DATE + INTERVAL '7 days'
        """

        cursor.execute(query)

        rows = cursor.fetchall()

        conn.close()

        return rows

    # ======================================================
    # ALREADY EXPIRED
    # ======================================================

    @staticmethod
    def get_expired_members():

        conn = get_connection()

        cursor = conn.cursor()

        query = """
            SELECT name

            FROM members

            WHERE expiry_date < CURRENT_DATE
        """

        cursor.execute(query)

        rows = cursor.fetchall()

        conn.close()

        return rows

    # ======================================================
    # SHOW DESKTOP POPUP
    # ======================================================

    @staticmethod
    def show_notification(title, message):

        notification.notify(

            title=title,

            message=message,

            timeout=10
        )


    # ======================================================
    # TRAINER REMINDERS
    # ======================================================

    @staticmethod
    def get_trainer_reminders():

        conn = get_connection()

        cursor = conn.cursor()

        query = """
            SELECT
                trainer_id,
                COUNT(*)

        FROM members

            WHERE expiry_date <= CURRENT_DATE + INTERVAL '3 days'

            GROUP BY trainer_id
        """

        cursor.execute(query)

        rows = cursor.fetchall()

        conn.close()

        return rows 



    # ======================================================
    # CHECK ALL NOTIFICATIONS
    # ======================================================

    @staticmethod
    def check_membership_notifications():

        settings = (
            SettingsService.get_settings()
        )

        if settings[5]:

            # TODAY
            today = NotificationService.get_expiring_today()

            if settings[5] and today:

                names = ", ".join(
                    [row[0] for row in today]
                )

                NotificationService.show_notification(
                    "Membership Expiring Today",
                    names
                )

            # 3 DAYS
            three_days = (
                NotificationService.get_expiring_in_3_days()
            )

            if settings[6] and three_days:

                names = ", ".join(
                    [row[0] for row in three_days]
                )

                NotificationService.show_notification(
                    "Membership Expiring In 3 Days",
                    names
                )

            # 7 DAYS
            seven_days = (
                NotificationService.get_expiring_in_7_days()
            )

            if settings[7] and seven_days:

                names = ", ".join(
                    [row[0] for row in seven_days]
                )

                NotificationService.show_notification(
                    "Membership Expiring In 7 Days",
                    names
                )

        # EXPIRED       
        expired = (
            NotificationService.get_expired_members()
        )

        if expired:

            names = ", ".join(
                [row[0] for row in expired]
            )

            NotificationService.show_notification(
                "Expired Membership Alert",
                names
            )

        # ======================================================
        # PENDING PAYMENTS
        # ======================================================

        pending = (
            NotificationService.get_pending_payments()
        )

        if settings[8] and pending:

            names = ", ".join(
                [f"{row[0]} ₹{row[1]}" for row in pending]
            )

            NotificationService.show_notification(
                "Pending Payments",
                names
            )


        # ======================================================
        # BIRTHDAY MEMBERS
        # ======================================================

        birthdays = (
            NotificationService.get_birthday_members()
        )

        if settings[9] and birthdays:

            names = ", ".join(
                [row[0] for row in birthdays]
            )

            NotificationService.show_notification(
                "Today's Birthdays 🎂",
                names
            )


        # ======================================================
        # TRAINER REMINDERS
        # ======================================================

        trainers = (
            NotificationService.get_trainer_reminders()
        )

        if settings[10] and trainers:

            reminders = ", ".join(
                [
                    f"{row[0]} ({row[1]} members)"
                    for row in trainers
                ]
            )

            NotificationService.show_notification(
                "Trainer Reminders",
                reminders
            )

    # ======================================================
    # PENDING PAYMENTS
    # ======================================================

    @staticmethod
    def get_pending_payments():

        conn = get_connection()

        cursor = conn.cursor()

        query = """
            SELECT
                m.name,
                p.pending_due

            FROM payments p

            JOIN members m
            ON p.member_id = m.member_id

            WHERE p.pending_due > 0
        """

        cursor.execute(query)

        rows = cursor.fetchall()

        conn.close()

        return rows


    # ======================================================
    # BIRTHDAY MEMBERS
    # ======================================================

    @staticmethod
    def get_birthday_members():

        conn = get_connection()

        cursor = conn.cursor()

        query = """
            SELECT name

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
        