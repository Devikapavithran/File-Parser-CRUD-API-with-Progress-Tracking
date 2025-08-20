from fastapi.testclient import TestClient
from main import app
import os

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to the File Parser API"}

def test_upload_file():
    with open("test.txt", "w") as f:
        f.write("test content")
    with open("test.txt", "rb") as f:
        response = client.post("/files", files={"file": ("test.txt", f, "text/plain")})
    os.remove("test.txt")
    assert response.status_code == 200
    data = response.json()
    assert "file_id" in data
    assert data["status"] == "uploading"

def test_list_files():
    response = client.get("/files")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_get_file():
    # First, upload a file
    with open("test.txt", "w") as f:
        f.write("test content")
    with open("test.txt", "rb") as f:
        response = client.post("/files", files={"file": ("test.txt", f, "text/plain")})
    os.remove("test.txt")
    file_id = response.json()["file_id"]

    # Wait for the file to be processed
    import time
    time.sleep(3)

    # Get the file
    response = client.get(f"/files/{file_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["file_id"] == file_id
    assert data["filename"] == "test.txt"
    assert data["parsed_data"] == {"rows": 10, "columns": 5, "sample": "data"}

def test_file_progress():
    # First, upload a file
    with open("test.txt", "w") as f:
        f.write("test content")
    with open("test.txt", "rb") as f:
        response = client.post("/files", files={"file": ("test.txt", f, "text/plain")})
    os.remove("test.txt")
    file_id = response.json()["file_id"]

    # Get the progress
    response = client.get(f"/files/{file_id}/progress")
    assert response.status_code == 200
    data = response.json()
    assert data["file_id"] == file_id
    assert data["status"] in ["uploading", "processing", "ready"]
    assert "progress" in data

def test_delete_file():
    # First, upload a file
    with open("test.txt", "w") as f:
        f.write("test content")
    with open("test.txt", "rb") as f:
        response = client.post("/files", files={"file": ("test.txt", f, "text/plain")})
    os.remove("test.txt")
    file_id = response.json()["file_id"]

    # Delete the file
    response = client.delete(f"/files/{file_id}")
    assert response.status_code == 200
    assert response.json() == {"message": "File deleted successfully"}

    # Verify the file is deleted
    response = client.get(f"/files/{file_id}")
    assert response.status_code == 404