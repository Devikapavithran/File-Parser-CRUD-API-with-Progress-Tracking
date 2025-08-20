import requests
import os

file_path = "C:\\Users\\DEVIKA.S\\Desktop\\sample.txt"
url = "http://127.0.0.1:8000/files"

if os.path.exists(file_path):
    with open(file_path, 'rb') as f:
        files = {'file': (os.path.basename(file_path), f, 'text/plain')}
        response = requests.post(url, files=files)
    print(response.json())
else:
    print(f"File not found at: {file_path}")

