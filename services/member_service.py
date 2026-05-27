from database.db import get_connection


class MemberService:
    """Service layer for member operations, including CRUD and membership lifecycle."""

    @staticmethod
    def add_member(member):

        conn = get_connection()

        cursor = conn.cursor()

        query = """
            INSERT INTO members
            (
                name,
                age,
                gender,
                phone,
                email,
                address,
                height,
                weight,
                bmi,
                join_date,
                membership_plan,
                expiry_date,
                trainer_id,
                medical_notes,
                photo_path
            )

            VALUES
            (
                %s,%s,%s,%s,%s,
                %s,%s,%s,%s,%s,
                %s,%s,%s,%s,%s
            )
        """

        data = (
            member.name,
            member.age,
            member.gender,
            member.phone,
            member.email,
            member.address,
            member.height,
            member.weight,
            member.bmi,
            member.join_date,
            member.membership_plan,
            member.expiry_date,
            member.trainer_id,
            member.medical_notes,
            member.photo_path
        )

        cursor.execute(query, data)

        conn.commit()

        conn.close()

    @staticmethod
    def get_all_members():

        conn = get_connection()

        cursor = conn.cursor()

        query = """
            SELECT
                member_id,
                name,
                phone,
                membership_plan,
                join_date,
                expiry_date,
                trainer_id,
                medical_notes,
                photo_path
            FROM members
            ORDER BY member_id ASC
        """

        cursor.execute(query)

        rows = cursor.fetchall()

        conn.close()

        return rows

    @staticmethod
    def delete_member(member_id):

        conn = get_connection()

        cursor = conn.cursor()

        query = """
            DELETE FROM members
            WHERE member_id=%s
        """

        cursor.execute(query, (member_id,))

        conn.commit()

        conn.close()

    @staticmethod
    def update_member(member_id, member):

        conn = get_connection()

        cursor = conn.cursor()

        query = """
            UPDATE members

            SET
                name=%s,
                age=%s,
                gender=%s,
                phone=%s,
                email=%s,
                address=%s,
                height=%s,
                weight=%s,
                bmi=%s,
                join_date=%s,
                membership_plan=%s,
                expiry_date=%s,
                trainer_id=%s,
                medical_notes=%s,
                photo_path=%s

            WHERE member_id=%s
        """

        data = (
            member.name,
            member.age,
            member.gender,
            member.phone,
            member.email,
            member.address,
            member.height,
            member.weight,
            member.bmi,
            member.join_date,
            member.membership_plan,
            member.expiry_date,
            member.trainer_id,
            member.medical_notes,
            member.photo_path,
            member_id
        )

        cursor.execute(query, data)

        conn.commit()

        conn.close()
        
    @staticmethod
    def get_member_by_id(member_id):

        conn = get_connection()

        cursor = conn.cursor()

        query = """
            SELECT
                member_id,
                name,
                age,
                gender,
                phone,
                email,
                address,
                height,
                weight,
                bmi,
                join_date,
                membership_plan,
                expiry_date,
                trainer_id,
                medical_notes,
                photo_path

            FROM members

            WHERE member_id=%s
        """

        cursor.execute(
            query,
            (member_id,)
        )

        member = cursor.fetchone()

        conn.close()

        return member

    # Check duplicate member
    @staticmethod
    def member_exists(phone, email):

        conn = get_connection()

        cursor = conn.cursor()

        query = """
            SELECT *
            FROM members
            WHERE phone=%s
            OR email=%s
        """

        cursor.execute(
            query,
            (phone, email)
        )

        member = cursor.fetchone()

        conn.close()

        return member

    @staticmethod
    def get_latest_member():

        conn = get_connection()

        cursor = conn.cursor()

        query = """
            SELECT member_id
            FROM members
            ORDER BY member_id DESC
            LIMIT 1
        """

        cursor.execute(query)

        member = cursor.fetchone()

        conn.close()

        return member


    # ======================================================
# TOTAL MEMBERS
# ======================================================

    @staticmethod
    def get_total_members():

        conn = get_connection()

        cursor = conn.cursor()

        query = """
            SELECT COUNT(*)
            FROM members
        """

        cursor.execute(query)

        total = cursor.fetchone()[0]

        conn.close()

        return total


    # ======================================================
    # ACTIVE MEMBERS
    # ======================================================

    @staticmethod
    def get_active_members():

        conn = get_connection()

        cursor = conn.cursor()

        query = """
            SELECT COUNT(*)
            FROM members
            WHERE expiry_date >= CURRENT_DATE
        """

        cursor.execute(query)

        total = cursor.fetchone()[0]

        conn.close()

        return total


    # ======================================================
# EXPIRING MEMBERS
# ======================================================

    @staticmethod
    def get_expiring_members():

        conn = get_connection()

        cursor = conn.cursor()

        query = """
            SELECT
                member_id,
                name,
                phone,
                membership_plan,
                expiry_date

            FROM members

            WHERE expiry_date <= CURRENT_DATE + INTERVAL '2 days'

            ORDER BY expiry_date ASC
        """

        cursor.execute(query)

        rows = cursor.fetchall()

        conn.close()

        return rows


    # ======================================================
    # RENEW MEMBERSHIP
    # ======================================================

    @staticmethod
    def renew_membership(

        member_id,

        membership_plan,

        new_expiry_date
    ):

        conn = get_connection()

        cursor = conn.cursor()

        query = """
            UPDATE members

            SET
                membership_plan=%s,
                expiry_date=%s

            WHERE member_id=%s
        """

        cursor.execute(
            query,
            (
                membership_plan,
                new_expiry_date,
                member_id
            )
        )

        conn.commit()            
        conn.close()


        