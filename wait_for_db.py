import time
import psycopg2
import os

while True:
    try:
        conn = psycopg2.connect(
            dbname=os.environ.get("POSTGRES_DB"),
            user=os.environ.get("POSTGRES_USER"),
            password=os.environ.get("POSTGRES_PASSWORD"),
            host=os.environ.get("POSTGRES_HOST"),
            port=5432,
        )
        conn.close()
        print("Database is ready ✅")
        break
    except psycopg2.OperationalError:
        print("Waiting for database...")
        time.sleep(2)