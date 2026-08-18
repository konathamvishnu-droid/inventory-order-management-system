from sqlalchemy.orm import Session

from app.models.file_upload import FileUpload


def save_file(
    db: Session,
    file: FileUpload
):
    db.add(file)

    db.commit()

    db.refresh(file)

    return file