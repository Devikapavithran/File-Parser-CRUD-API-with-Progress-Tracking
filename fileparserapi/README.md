# File Parser CRUD API

This is a backend application that supports uploading, storing, parsing, and retrieving files, with real-time progress tracking for large uploads.

## Requirements

* Python 3.7+
* FastAPI
* uvicorn
* python-multipart

## Setup and Running

1.  **Clone the repository:**

    ```bash
    git clone <repository-url>
    cd <repository-directory>
    ```

2.  **Create and activate a virtual environment:**

    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

3.  **Install the dependencies:**

    ```bash
    pip install fastapi uvicorn python-multipart
    ```

4.  **Run the application:**

    The most reliable way to run the application is to use the `python -m` command, which ensures you are using the correct python environment:

    ```bash
    python -m uvicorn main:app --reload
    ```

    Alternatively, if `uvicorn` is in your system's PATH, you can use:

    ```bash
    uvicorn main:app --reload
    ```

    The application will be running at `http://127.0.0.1:8000`.

## API Endpoints

### File Upload

*   **Endpoint:** `POST /files`
*   **Description:** Uploads a file for processing.

#### using curl

*   **Sample Request:**

    ```bash
    curl -X POST -F "file=@/path/to/your/file.csv" http://127.0.0.1:8000/files
    ```

#### using Postman

1.  Set the method to **`POST`**.
2.  Enter the URL: `http://127.0.0.1:8000/files`
3.  Go to the **"Body"** tab and select **"form-data"**.
4.  In the "Key" field, enter `file`.
5.  Change the type from "Text" to **"File"**.
6.  Click **"Select Files"** and choose your file.
7.  Click **"Send"**.

*   **Sample Response:**

    ```json
    {
      "file_id": "some-uuid-string",
      "status": "uploading"
    }
    ```

### File Upload Progress

*   **Endpoint:** `GET /files/{file_id}/progress`
*   **Description:** Get the upload and processing progress of a file.

#### using curl

*   **Sample Request:**

    ```bash
    curl http://127.0.0.1:8000/files/some-uuid-string/progress
    ```

#### using Postman

1.  Set the method to **`GET`**.
2.  Enter the URL: `http://127.0.0.1:8000/files/your-file-id/progress`
3.  Click **"Send"**.

*   **Sample Response (In Progress):**

    ```json
    {
      "file_id": "some-uuid-string",
      "status": "processing",
      "progress": 42
    }
    ```

*   **Sample Response (Ready):**

    ```json
    {
      "file_id": "some-uuid-string",
      "status": "ready",
      "progress": 100
    }
    ```

### Get File Content

*   **Endpoint:** `GET /files/{file_id}`
*   **Description:** Get the parsed content of a file.

#### using curl

*   **Sample Request:**

    ```bash
    curl http://127.0.0.1:8000/files/some-uuid-string
    ```

#### using Postman

1.  Set the method to **`GET`**.
2.  Enter the URL: `http://127.0.0.1:8000/files/your-file-id`
3.  Click **"Send"**.

*   **Sample Response (Success):**

    ```json
    {
      "file_id": "some-uuid-string",
      "filename": "file.csv",
      "parsed_data": {
        "rows": 10,
        "columns": 5,
        "sample": "data"
      }
    }
    ```

*   **Sample Response (Processing):**

    ```json
    {
      "message": "File upload or processing in progress. Please try again later."
    }
    ```

### List Files

*   **Endpoint:** `GET /files`
*   **Description:** Get a list of all uploaded files.

#### using curl

*   **Sample Request:**

    ```bash
    curl http://127.0.0.1:8000/files
    ```

#### using Postman

1.  Set the method to **`GET`**.
2.  Enter the URL: `http://127.0.0.1:8000/files`
3.  Click **"Send"**.

*   **Sample Response:**

    ```json
    [
      {
        "file_id": "some-uuid-string",
        "filename": "file.csv",
        "status": "ready",
        "created_at": "2023-10-27T10:00:00.000Z"
      }
    ]
    ```

### Delete File

*   **Endpoint:** `DELETE /files/{file_id}`
*   **Description:** Deletes a file and its parsed content.

#### using curl

*   **Sample Request:**

    ```bash
    curl -X DELETE http://127.0.0.1:8000/files/some-uuid-string
    ```

#### using Postman

1.  Set the method to **`DELETE`**.
2.  Enter the URL: `http://127.0.0.1:8000/files/your-file-id`
3.  Click **"Send"**.

*   **Sample Response:**

    ```json
    {
      "message": "File deleted successfully"
    }
    ```