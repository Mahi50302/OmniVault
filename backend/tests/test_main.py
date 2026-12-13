
import pytest
import app.database as database

from app.file_operations import add_file, list_files
from fastapi.testclient import TestClient
from app.main import app


# Temporary database fixture
@pytest.fixture
def test_database(tmp_path, monkeypatch):

    db_path = tmp_path / "test_omnivault.db"

    monkeypatch.setenv("OMNIVAULT_DB", str(db_path))

    database.initialize_database()

    yield


client = TestClient(app)


# Test home endpoint
def test_home():

    response = client.get("/")

    assert response.status_code == 200

    assert response.json() == {
        "message": "Welcome to OmniVault!",
        "version": "0.1",
        "status": "Running"
    }


# Test health endpoint
def test_health():

    response = client.get("/health")

    assert response.status_code == 200

    assert response.json() == {
        "status": "healthy",
        "project": "OmniVault"
    }


# Test getting all files
def test_get_files(test_database):

    response = client.get("/files")

    assert response.status_code == 200

    assert isinstance(response.json(), list)

    for file in response.json():
        assert "id" in file
        assert "file_name" in file
        assert "size_mb" in file


# Test adding a file
def test_add_file(test_database):

    response = client.post(
        "/files",
        json={
            "file_name": "test_document.pdf",
            "size_mb": 5
        }
    )

    assert response.status_code == 201

    assert response.json()["message"] == "File added successfully!"

    assert response.json()["file_name"] == "test_document.pdf"


# Test updating a file
def test_update_file(test_database):

    add_file("update_test.pdf", 5)

    files = list_files()
    file_id = files[0][0]

    response = client.put(
        f"/files/{file_id}",
        json={
            "size_mb": 10
        }
    )

    assert response.status_code == 200

    assert response.json()["message"] == "File updated successfully!"

    assert response.json()["new_size_mb"] == 10


# Test deleting a file
def test_delete_file(test_database):

    add_file("delete_test.pdf", 5)

    files = list_files()
    file_id = files[0][0]

    response = client.delete(
        f"/files/{file_id}"
    )

    assert response.status_code == 200

    assert response.json()["message"] == "File deleted successfully!"

    remaining_files = list_files()

    assert len(remaining_files) == 0
