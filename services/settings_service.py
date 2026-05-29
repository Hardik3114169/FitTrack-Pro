from database.db import get_connection


class SettingsService:

    # ======================================================
    # GET SETTINGS
    # ======================================================

    @staticmethod
    def get_settings():

        conn = get_connection()

        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM settings LIMIT 1"
        )

        data = cursor.fetchone()

        conn.close()

        return data

    # ======================================================
    # UPDATE GYM NAME
    # ======================================================

    @staticmethod
    def update_gym_name(name):

        conn = get_connection()

        cursor = conn.cursor()

        cursor.execute(
            """
            UPDATE settings

            SET gym_name=%s

            WHERE setting_id=1
            """,
            (name,)
        )

        conn.commit()

        conn.close()

    # ======================================================
    # UPDATE LOGO
    # ======================================================

    @staticmethod
    def update_logo(path):

        conn = get_connection()

        cursor = conn.cursor()

        cursor.execute(
            """
            UPDATE settings

            SET gym_logo=%s

            WHERE setting_id=1
            """,
            (path,)
        )

        conn.commit()

        conn.close()

    # ======================================================
    # UPDATE GST
    # ======================================================

    @staticmethod
    def update_gst(gst):

        conn = get_connection()

        cursor = conn.cursor()

        cursor.execute(
            """
            UPDATE settings

            SET gst_number=%s

            WHERE setting_id=1
            """,
            (gst,)
        )

        conn.commit()

        conn.close()

    # ======================================================
    # UPDATE ADDRESS
    # ======================================================

    @staticmethod
    def update_address(address):

        conn = get_connection()

        cursor = conn.cursor()

        cursor.execute(
            """
            UPDATE settings

            SET gym_address=%s

            WHERE setting_id=1
            """,
            (address,)
        )

        conn.commit()

        conn.close()

    # ======================================================
    # UPDATE NOTIFICATION
    # ======================================================

    @staticmethod
    def update_notification(
        column,
        value
    ):

        conn = get_connection()

        cursor = conn.cursor()

        query = f"""
            UPDATE settings

            SET {column}=%s

            WHERE setting_id=1
        """

        cursor.execute(
            query,
            (value,)
        )

        conn.commit()

        conn.close()