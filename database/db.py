import psycopg2 # type: ignore
from config import DB_CONFIG

# Helper function to create a new PostgreSQL connection
# This is used across the service layer to talk to the database.
def get_connection():
    try:
        conn = psycopg2.connect(           
            host=DB_CONFIG["host"],         
            database=DB_CONFIG["database"],
            user=DB_CONFIG["user"],
            password=DB_CONFIG["password"],
            port=DB_CONFIG["port"]
        )
        return conn

    except Exception as e:
        print("Database Connection Error:", e)
        return None