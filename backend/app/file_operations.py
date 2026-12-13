
from app.database import get_connection


# Function to display all files
def list_files():

    with get_connection() as connection:

        cursor = connection.execute(
            "SELECT id, file_name, size_mb FROM files"
        )

        files = cursor.fetchall()

    return files


# Function to add a new file
def add_file(file_name, size_mb):

    with get_connection() as connection:

        connection.execute("""
            INSERT INTO files (file_name, size_mb, is_encrypted)
            VALUES (?, ?, ?)
        """, (file_name, size_mb, 0))

    return True


# Function to search for a file
def search_file(file_name):

    with get_connection() as connection:

        cursor = connection.execute("""
            SELECT id, file_name, size_mb
            FROM files
            WHERE file_name = ?
        """, (file_name,))

        results = cursor.fetchall()

    return results


# Function to delete a file using its unique ID
def delete_file(file_id):

    with get_connection() as connection:

        cursor = connection.execute("""
            DELETE FROM files
            WHERE id = ?
        """, (file_id,))

        deleted_count = cursor.rowcount

    return deleted_count


# Function to update file information using its unique ID
def update_file(file_id, new_size_mb):

    with get_connection() as connection:

        cursor = connection.execute("""
            UPDATE files
            SET size_mb = ?
            WHERE id = ?
        """, (new_size_mb, file_id))

        updated_count = cursor.rowcount

    return updated_count


# Test file operations when this file is run directly
if __name__ == "__main__":

    print("Testing OmniVault file operations")

    files = list_files()

    for file in files:
        print(file)
