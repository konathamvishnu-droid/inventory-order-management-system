from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.notification import Notification
from app.repositories.notification import (
    create_notification,
    get_notification_by_id,
    get_notifications_by_user
)


def send_notification(
    db: Session,
    user_id: int,
    title: str,
    message: str
):

    notification = Notification(
        user_id=user_id,
        title=title,
        message=message
    )

    create_notification(
        db,
        notification
    )


def list_notifications(
    db: Session,
    user_id: int
):

    return get_notifications_by_user(
        db,
        user_id
    )


def mark_as_read(
    db: Session,
    notification_id: int
):

    notification = get_notification_by_id(
        db,
        notification_id
    )

    if not notification:

        raise HTTPException(
            status_code=404,
            detail="Notification not found"
        )

    notification.is_read = True

    db.commit()

    db.refresh(notification)

    return notification