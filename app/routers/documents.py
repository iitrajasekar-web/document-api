import os
import shutil
from uuid import uuid4

from fastapi import (
    APIRouter,
    Depends,
    UploadFile,
    File,
    HTTPException,
    BackgroundTasks
)

from fastapi.responses import FileResponse
from sqlalchemy.orm import Session

from .. import crud, schemas
from ..database import get_db
from ..auth import get_current_user
from ..models import User


router = APIRouter(
    prefix="/documents",
    tags=["Documents"]
)


UPLOAD_FOLDER = "app/uploads"


# Create upload folder if not exists
os.makedirs(
    UPLOAD_FOLDER,
    exist_ok=True
)


# ==========================
# Background Task
# ==========================

def save_upload_log(filename: str):

    with open(
        "upload_log.txt",
        "a"
    ) as file:

        file.write(
            f"{filename} uploaded\n"
        )


# ==========================
# Upload Document
# ==========================

@router.post(
    "/upload",
    response_model=schemas.DocumentResponse
)
async def upload_document(
    background_tasks: BackgroundTasks,
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    allowed_types = [
        "application/pdf",
        "image/jpeg",
        "image/png",
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
    ]


    if file.content_type not in allowed_types:

        raise HTTPException(
            status_code=400,
            detail="File type not supported"
        )


    # Create unique filename

    file_extension = file.filename.split(".")[-1]

    new_filename = (
        f"{uuid4()}.{file_extension}"
    )


    file_path = os.path.join(
        UPLOAD_FOLDER,
        new_filename
    )


    # Save file

    with open(
        file_path,
        "wb"
    ) as buffer:

        shutil.copyfileobj(
            file.file,
            buffer
        )


    file_size = os.path.getsize(
        file_path
    )


    # Save database record

    document = crud.create_document(
        db=db,
        filename=new_filename,
        original_name=file.filename,
        file_type=file.content_type,
        file_size=file_size,
        owner_id=current_user.id
    )


    # Run in background

    background_tasks.add_task(
        save_upload_log,
        file.filename
    )


    return document



# ==========================
# Get All Documents
# ==========================

@router.get(
    "/",
    response_model=list[schemas.DocumentResponse]
)
def get_documents(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    return crud.get_user_documents(
        db,
        current_user.id
    )



# ==========================
# Download Document
# ==========================

@router.get(
    "/download/{document_id}"
)
def download_document(
    document_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    document = crud.get_document(
        db,
        document_id
    )


    if not document:
        raise HTTPException(
            status_code=404,
            detail="Document not found"
        )


    file_path = os.path.join(
        UPLOAD_FOLDER,
        document.filename
    )


    if not os.path.exists(file_path):

        raise HTTPException(
            status_code=404,
            detail="File missing"
        )


    return FileResponse(
        path=file_path,
        filename=document.original_name
    )



# ==========================
# Delete Document
# ==========================

@router.delete(
    "/{document_id}"
)
def delete_document(
    document_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    document = crud.delete_document(
        db,
        document_id
    )


    if not document:

        raise HTTPException(
            status_code=404,
            detail="Document not found"
        )


    return {
        "message": "Document deleted successfully"
    }