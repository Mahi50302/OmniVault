import sqlite3

# Connect to the OmniVault database
connection = sqlite3.connect("omnivault.db")
 
# Create the files table if it does not exist
connection.execute("""
    CREATE TABLE IF NOT EXISTS files (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        file_name TEXT NOT NULL,
        size_mb REAL NOT NULL,
        is_encrypted INTEGER NOT NULL DEFAULT 0
    )
""")
#Save database changes
connection.commit()
print("Files tables is ready!")

#Close the database connection
connection.close()
