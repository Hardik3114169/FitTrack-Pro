from database.db import get_connection

class TrainerService:

    @staticmethod
    def add_trainer(trainer):

        conn = get_connection()

        cursor = conn.cursor()

        query = """
            INSERT INTO trainers
            (
                trainer_name,
                specialization,
                experience,
                contact_number,
                salary
            )

            VALUES (%s,%s,%s,%s,%s)
        """

        data = (
            trainer.trainer_name,
            trainer.specialization,
            trainer.experience,
            trainer.contact_number,
            trainer.salary
        )

        cursor.execute(query, data)

        conn.commit()

        conn.close()

    # get all trainers
    @staticmethod
    def get_all_trainers():

        conn = get_connection()

        cursor = conn.cursor()

        query = """
            SELECT
                trainer_id,
                trainer_name,
                specialization,
                experience,
                contact_number,
                salary
            FROM trainers
            ORDER BY trainer_id ASC
        """

        cursor.execute(query)

        rows = cursor.fetchall()

        conn.close()

        return rows

    # delete trainer
    @staticmethod
    def delete_trainer(trainer_id):

        conn = get_connection()

        cursor = conn.cursor()

        query = """
            DELETE FROM trainers
            WHERE trainer_id=%s
        """

        cursor.execute(
            query,
            (trainer_id,)
        )

        conn.commit()

        conn.close()

    # update trainer
    @staticmethod
    def update_trainer(trainer_id, trainer):

        conn = get_connection()

        cursor = conn.cursor()

        query = """
            UPDATE trainers

            SET
                trainer_name=%s,
                specialization=%s,
                experience=%s,
                contact_number=%s,
                salary=%s

            WHERE trainer_id=%s
        """

        data = (
            trainer.trainer_name,
            trainer.specialization,
            trainer.experience,
            trainer.contact_number,
            trainer.salary,
            trainer_id
        )

        cursor.execute(query, data)

        conn.commit()

        conn.close()

    # dropdown trainer list
    @staticmethod
    def get_trainers_for_dropdown():

        conn = get_connection()

        cursor = conn.cursor()

        query = """
            SELECT trainer_id, trainer_name
            FROM trainers
            ORDER BY trainer_name ASC
        """

        cursor.execute(query)

        rows = cursor.fetchall()

        conn.close()

        return rows

    

    # Check duplicate trainer
    @staticmethod
    def trainer_exists(phone, email):

        conn = get_connection()

        cursor = conn.cursor()

        query = """
            SELECT * FROM trainers
            WHERE contact_number = %s
            OR email = %s
        """

        cursor.execute(
            query,
            (phone, email)
        )

        trainer = cursor.fetchone()

        conn.close()

        return trainer