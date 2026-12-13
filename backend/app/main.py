
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, StringConstraints
from typing import Annotated

from app.file_operations import (
    list_files,
    add_file,
    search_file,
    delete_file,
    update_file
)

# Model for incoming file information
class FileCreate(BaseModel):
    file_name: Annotated[
        str,
        StringConstraints(strip_whitespace=True, min_length=1)
    ]
    size_mb: float = Field(gt=0, le=100)
    # Model for updating file information
class FileUpdate(BaseModel):
    size_mb: float = Field(gt=0, le=100)


# Model for file information returned by the API
class FileResponse(BaseModel):
    id: int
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


# Get all files
@app.get("/files", response_model=list[FileResponse])
def get_files():

    files = list_files()

    return [
        FileResponse(
            id=file[0],
            file_name=file[1],
            size_mb=file[2]
        )
        for file in files
    ]


# Add a new file
@app.post("/files", status_code=201)
def create_file(file: FileCreate):

    add_file(file.file_name, file.size_mb)

    return {
        "message": "File added successfully!",
        "file_name": file.file_name,
        "size_mb": file.size_mb
    }


# Search for files by name
@app.get("/files/search/{file_name}")
def find_file(file_name: str):

    files = search_file(file_name)

    if not files:
        return {"message": "File not found!"}

    return [
        FileResponse(
            id=file[0],
            file_name=file[1],
            size_mb=file[2]
        )
        for file in files
    ]


# Delete a file using its ID
@app.delete("/files/{file_id}")
def remove_file(file_id: int):

    deleted_count = delete_file(file_id)

    if deleted_count == 0:
        raise HTTPException(
            status_code=404,
            detail="File not found!"
        )

    return {
        "message": "File deleted successfully!",
        "file_id": file_id,
        "deleted_records": deleted_count
    }

# Update a file using its ID
# Update a file using its ID
@app.put("/files/{file_id}")
def modify_file(file_id: int, file: FileUpdate):

    updated_count = update_file(file_id, file.size_mb)

    if updated_count == 0:
        raise HTTPException(
            status_code=404,
            detail="File not found!"
        )

    return {
        "message": "File updated successfully!",
        "file_id": file_id,
        "new_size_mb": file.size_mb,
        "updated_records": updated_count
    }