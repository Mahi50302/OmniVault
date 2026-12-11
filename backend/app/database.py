
import sqlite3
import os


# Select the database location
DB_NAME = os.getenv("OMNIVAULT_DB", "omnivault.db")


# Create a reusable database connection
# Create a reusable database connection
def get_connection():
    db_name = os.getenv("OMNIVAULT_DB", "omnivault.db")
    return sqlite3.connect(db_name)

# Create the database table
def initialize_database():

    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS files (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            file_name TEXT NOT NULL,
            size_mb REAL NOT NULL,
            is_encrypted INTEGER NOT NULL DEFAULT 0
        )
    """)

    connection.commit()
    connection.close()


# Initialize database when this file is run directly
if __name__ == "__main__":
    initialize_database()
    print("OmniVault database is ready!")
