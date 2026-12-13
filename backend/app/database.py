
import sqlite3
import os
from contextlib import contextmanager


# Select the default database location
DB_NAME = os.getenv("OMNIVAULT_DB", "omnivault.db")


# Manage database connections automatically
@contextmanager
def get_connection():

    # Read the database location whenever a connection is opened
    db_name = os.getenv("OMNIVAULT_DB", DB_NAME)

    connection = sqlite3.connect(db_name)

    try:
        yield connection
        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


# Create the database table
def initialize_database():

    with get_connection() as connection:

        connection.execute("""
            CREATE TABLE IF NOT EXISTS files (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                file_name TEXT NOT NULL,
                size_mb REAL NOT NULL,
                is_encrypted INTEGER NOT NULL DEFAULT 0
            )
        """)


# Initialize database when this file is run directly
if __name__ == "__main__":

    initialize_database()

    print("OmniVault database is ready!")
