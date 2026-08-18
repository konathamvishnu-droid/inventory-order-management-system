from fastapi import (
    APIRouter,
    Depends
)
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.notification import (
    NotificationResponse
)
from app.services.notification import (
    list_notifications,
    mark_as_read
)

router = APIRouter(
    prefix="/notifications",
    tags=["Notifications"]
)


@router.get(
    "/{user_id}",
    response_model=list[NotificationResponse]
)
def read_notifications(
    user_id: int,
    db: Session = Depends(get_db)
):

    return list_notifications(
        db,
        user_id
    )


@router.put(
    "/{notification_id}/read",
    response_model=NotificationResponse
)
def read_notification(
    notification_id: int,
    db: Session = Depends(get_db)
):

    return mark_as_read(
        db,
        notification_id
    )