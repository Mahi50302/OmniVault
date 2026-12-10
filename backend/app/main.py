
from fastapi import FastAPI
from pydantic import BaseModel

from app.file_operations import list_files, add_file


# Blueprint for file information
class File(BaseModel):
    file_name: str
    size_mb: float


# Create FastAPI application
app = FastAPI(
    title="OmniVault",
    description="My private cloud storage API",
    version="0.1"
)


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to OmniVault!",
        "version": "0.1",
        "status": "Running"
    }


# Health check endpoint
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "project": "OmniVault"
    }


# Get all files from database
@app.get("/files")
def get_files():

    files = list_files()

    return {
        "files": [
            File(file_name=file[0], size_mb=file[1])
            for file in files
        ]
    }


# Add a new file to database
@app.post("/files")
def create_file(file: File):

    add_file(file.file_name, file.size_mb)

    return {
        "message": "File added successfully!",
        "file_name": file.file_name,
        "size_mb": file.size_mb
    }
