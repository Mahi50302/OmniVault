
import sqlite3


# Function to display all files
def list_files():

    connection = sqlite3.connect("omnivault.db")

    cursor = connection.execute(
        "SELECT file_name, size_mb FROM files"
    )

    files = cursor.fetchall()

    connection.close()

    return files


# Function to add a new file
def add_file(file_name, size_mb):

    connection = sqlite3.connect("omnivault.db")

    connection.execute("""
        INSERT INTO files (file_name, size_mb, is_encrypted)
        VALUES (?, ?, ?)
    """, (file_name, size_mb, 0))

    connection.commit()

    print("File added successfully!")

    connection.close()


# Function to search for a file
def search_file(file_name):

    connection = sqlite3.connect("omnivault.db")

    cursor = connection.execute("""
        SELECT file_name, size_mb
        FROM files
        WHERE file_name = ?
    """, (file_name,))

    results = cursor.fetchall()

    connection.close()

    if results:
        print("File found:")

        for file in results:
            print(file)

    else:
        print("File not found!")


# Function to delete a file record
def delete_file(file_name):

    connection = sqlite3.connect("omnivault.db")

    cursor = connection.execute("""
        DELETE FROM files
        WHERE file_name = ?
    """, (file_name,))

    connection.commit()

    if cursor.rowcount > 0:
        print("File deleted successfully!")
    else:
        print("File not found!")

    connection.close()


# Test the functions
if __name__ == "__main__":

    print("Testing OmniVault file operations")

    files = list_files()

    for file in files:
        print(file)
