
from app.database import get_connection


# Function to display all files
def list_files():

    connection = get_connection()

    cursor = connection.execute(
        "SELECT id ,file_name, size_mb FROM files"
    )

    files = cursor.fetchall()

    connection.close()

    return files


# Function to add a new file
def add_file(file_name, size_mb):

    connection = get_connection()

    connection.execute("""
        INSERT INTO files (file_name, size_mb, is_encrypted)
        VALUES (?, ?, ?)
    """, (file_name, size_mb, 0))

    connection.commit()

    connection.close()

    return True


# Function to search for a file
def search_file(file_name):

    connection = get_connection()

    cursor = connection.execute("""
        SELECT id, file_name, size_mb
        FROM files
        WHERE file_name = ?
    """, (file_name,))

    results = cursor.fetchall()

    connection.close()

    return results



# Function to delete a file using its unique ID
def delete_file(file_id):

    connection = get_connection()

    cursor = connection.execute("""
        DELETE FROM files
        WHERE id = ?
    """, (file_id,))

    deleted_count = cursor.rowcount

    connection.commit()

    connection.close()

    return deleted_count


# Function to update file information using its unique ID
def update_file(file_id, new_size_mb):

    connection = get_connection()

    cursor = connection.execute("""
        UPDATE files
        SET size_mb = ?
        WHERE id = ?
    """, (new_size_mb, file_id))

    updated_count = cursor.rowcount

    connection.commit()

    connection.close()

    return updated_count
if __name__ == "__main__":

    print("Testing OmniVault file operations")

    files = list_files()

    for file in files:
        print(file)