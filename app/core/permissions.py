from fastapi import (
    Depends,
    HTTPException
)

from app.core.security import (
    get_current_user
)

from app.models.user import (
    User,
    UserRole
)


def admin_required(
    current_user: User = Depends(
        get_current_user
    )
):

    if current_user.role != UserRole.ADMIN:

        raise HTTPException(
            status_code=403,
            detail="Admin access required"
        )

    return current_user


def staff_required(
    current_user: User = Depends(
        get_current_user
    )
):

    if current_user.role not in (
        UserRole.ADMIN,
        UserRole.STAFF
    ):

        raise HTTPException(
            status_code=403,
            detail="Staff access required"
        )

    return current_user


def customer_required(
    current_user: User = Depends(
        get_current_user
    )
):

    if current_user.role != UserRole.CUSTOMER:

        raise HTTPException(
            status_code=403,
            detail="Customer access required"
        )

    return current_user