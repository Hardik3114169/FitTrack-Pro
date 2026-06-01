from database.db import get_connection

from datetime import datetime

class AttendanceService:
   
    
    @staticmethod
    def mark_checkin(member_id):
        

        conn = get_connection()

        cursor = conn.cursor()

        query = """
            INSERT INTO attendance
            (
                member_id,
                checkin_time,
                attendance_date
            )

            VALUES (%s, %s, %s)
        """

        now = datetime.now()

        data = (
            member_id,
            now,
            now.date()
        )

        cursor.execute(query, data)

        conn.commit()

        conn.close()


    # Updates the check-out time for a specific attendance record.
    @staticmethod
    def mark_checkout(attendance_id):
        
        conn = get_connection()

        cursor = conn.cursor()

        query = """
            UPDATE attendance

            SET checkout_time=%s

            WHERE attendance_id=%s
        """

        cursor.execute(
            query,
            (
                datetime.now(),
                attendance_id
            )
        )

        conn.commit()

        conn.close()


    # Retrieves all check-in/check-out records for today.
    @staticmethod
    def get_today_attendance():
        

        conn = get_connection()

        cursor = conn.cursor()

        query = """
            SELECT
                a.attendance_id,
                m.name,
                TO_CHAR(
                    a.checkin_time,
                    'HH12:MI AM'
                ),
                COALESCE(
                    TO_CHAR(
                        a.checkout_time,
                        'HH12:MI AM'
                    ),
                    '-'
                ),
                a.attendance_date
            FROM attendance a
            JOIN members m
            ON a.member_id = m.member_id
            WHERE a.attendance_date = CURRENT_DATE
            ORDER BY a.attendance_id DESC
        """

        cursor.execute(query)

        rows = cursor.fetchall()

        conn.close()

        return rows


    # Counts the total number of members who checked in today
    @staticmethod
    def get_today_attendance_count():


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