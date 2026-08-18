import os
import shutil
import uuid

from fastapi import (
    HTTPException,
    UploadFile
)
from sqlalchemy.orm import Session

from app.models.file_upload import FileUpload
from app.repositories.file_upload import (
    save_file
)

ALLOWED_TYPES = [
    "image/jpeg",
    "image/png"
]

MAX_FILE_SIZE = 5 * 1024 * 1024


def upload_image(
    db: Session,
    file: UploadFile,
    user_id: int = None,
    product_id: int = None
):

    if file.content_type not in ALLOWED_TYPES:

        raise HTTPException(
            status_code=400,
            detail="Invalid file type"
        )

    content = file.file.read()

    if len(content) > MAX_FILE_SIZE:

        raise HTTPException(
            status_code=400,
            detail="File size exceeds 5 MB"
        )

    file.file.seek(0)

    extension = os.path.splitext(
        file.filename
    )[1]

    filename = (
        f"{uuid.uuid4()}"
        f"{extension}"
    )

    path = os.path.join(
        "uploads",
        filename
    )

    with open(
        path,
        "wb"
    ) as buffer:

        shutil.copyfileobj(
            file.file,
            buffer
        )

    uploaded_file = FileUpload(
        user_id=user_id,
        product_id=product_id,
        original_filename=file.filename,
        stored_filename=filename,
        file_path=path,
        content_type=file.content_type,
        file_size=len(content)
    )

    return save_file(
        db,
        uploaded_file
    )