from datetime import datetime

from pydantic import BaseModel


class FileUploadResponse(BaseModel):

    id: int
    original_filename: str
    file_path: str
    content_type: str
    file_size: int
    created_at: datetime

    class Config:
        from_attributes = True