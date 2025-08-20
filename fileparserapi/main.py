import os
import uuid
from fastapi import FastAPI, UploadFile, BackgroundTasks, HTTPException
from fastapi.responses import JSONResponse
from typing import Dict
from datetime import datetime, timezone

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Welcome to the File Parser API"}

# Simulated in-memory "database"
FILES_DB: Dict[str, Dict] = {}

UPLOAD_DIR = "./uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

def fake_parse_file(file_path: str) -> Dict:
    """
    Pretend we're parsing the file.
    Real parsing logic would go here (CSV, Excel, PDF, etc.)
    """
    print(f"Starting to parse {file_path}")
    # simulate heavy work
    import time; time.sleep(2)
    parsed_content = {"rows": 10, "columns": 5, "sample": "data"}
    print(f"Parsing done for {file_path}")
    return parsed_content

def update_progress(file_id: str, progress: int):
    if file_id in FILES_DB:
        FILES_DB[file_id]['progress'] = progress

def parse_file_background(file_id: str, file_path: str):
    try:
        # Update status to processing
        FILES_DB[file_id]['status'] = "processing"
        update_progress(file_id, 10)

        # Fake parsing
        parsed_data = fake_parse_file(file_path)

        # Save parsed data
        FILES_DB[file_id]['parsed_data'] = parsed_data
        update_progress(file_id, 100)
        FILES_DB[file_id]['status'] = "ready"
    except Exception as e:
        FILES_DB[file_id]['status'] = "failed"
        FILES_DB[file_id]['error'] = str(e)
        print(f"Error parsing file {file_id}: {e}")

@app.post("/files")
async def upload_file(file: UploadFile, background_tasks: BackgroundTasks):
    file_id = str(uuid.uuid4())
    file_location = os.path.join(UPLOAD_DIR, f"{file_id}_{file.filename}")

    # Save file to disk in chunks
    with open(file_location, "wb") as f:
        while content := await file.read(1024):  # Read 1KB chunks
            f.write(content)

    # Store file metadata
    FILES_DB[file_id] = {
        "filename": file.filename,
        "status": "uploading",
        "progress": 0,
        "created_at": datetime.now(timezone.utc),
    }

    # Start background parsing task
    background_tasks.add_task(parse_file_background, file_id, file_location)

    return {"file_id": file_id, "status": "uploading"}

@app.get("/files/{file_id}/progress")
def file_progress(file_id: str):
    file_record = FILES_DB.get(file_id)
    if not file_record:
        raise HTTPException(status_code=404, detail="File not found")
    return {
        "file_id": file_id,
        "status": file_record['status'],
        "progress": file_record['progress']
    }

@app.get("/files/{file_id}")
def get_file(file_id: str):
    file_record = FILES_DB.get(file_id)
    if not file_record:
        raise HTTPException(status_code=404, detail="File not found")
    if file_record['status'] != "ready":
        return JSONResponse(content={"message": "File upload or processing in progress. Please try again later."})
    return {"file_id": file_id, "filename": file_record['filename'], "parsed_data": file_record['parsed_data']}

@app.get("/files")
def list_files():
    return [{"file_id": k, "filename": v['filename'], "status": v['status'], "created_at": v['created_at']}
            for k, v in FILES_DB.items()]

@app.delete("/files/{file_id}")
def delete_file(file_id: str):
    file_record = FILES_DB.pop(file_id, None)
    if not file_record:
        raise HTTPException(status_code=404, detail="File not found")
    # Optionally remove file from disk
    file_path = os.path.join(UPLOAD_DIR, f"{file_id}_{file_record['filename']}")
    if os.path.exists(file_path):
        os.remove(file_path)
    return {"message": "File deleted successfully"}
