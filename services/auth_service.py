from database.db import get_connection


class AuthService:

    # ======================================================
    # LOGIN
    # ======================================================

    @staticmethod
    def login(username, password):

        conn = get_connection()

        cursor = conn.cursor()

        query = """
            SELECT
                username,
                role

            FROM users

            WHERE
                username=%s
            AND
                password=%s
        """

        cursor.execute(
            query,
            (
                username,
                password
            )
        )

        user = cursor.fetchone()

        conn.close()

        return user