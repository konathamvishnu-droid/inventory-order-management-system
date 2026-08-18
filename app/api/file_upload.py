from fastapi import (
    APIRouter,
    Depends,
    File,
    UploadFile
)
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.file_upload import (
    FileUploadResponse
)
from app.services.file_upload import (
    upload_image
)

router = APIRouter(
    prefix="/upload",
    tags=["File Upload"]
)


@router.post(
    "/profile-image",
    response_model=FileUploadResponse
)
def upload_profile_image(
    user_id: int,
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):

    return upload_image(
        db,
        file,
        user_id=user_id
    )


@router.post(
    "/product-image",
    response_model=FileUploadResponse
)
def upload_product_image(
    product_id: int,
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):

    return upload_image(
        db,
        file,
        product_id=product_id
    )