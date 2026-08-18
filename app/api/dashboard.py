from fastapi import (
    APIRouter,
    Depends
)
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.permissions import (
    admin_required,
    customer_required,
    staff_required
)
from app.models.user import User
from app.schemas.dashboard import (
    AdminDashboard,
    CustomerDashboard,
    StaffDashboard
)
from app.services.dashboard import (
    get_admin_dashboard,
    get_customer_dashboard,
    get_staff_dashboard
)

router = APIRouter(
    prefix="/dashboard",
    tags=["Dashboard"]
)


@router.get(
    "/admin",
    response_model=AdminDashboard
)
def admin_dashboard(
    db: Session = Depends(get_db),
    current_user: User = Depends(
        admin_required
    )
):

    return get_admin_dashboard(
        db
    )


@router.get(
    "/staff",
    response_model=StaffDashboard
)
def staff_dashboard(
    db: Session = Depends(get_db),
    current_user: User = Depends(
        staff_required
    )
):

    return get_staff_dashboard(
        db
    )


@router.get(
    "/customer",
    response_model=CustomerDashboard
)
def customer_dashboard(
    db: Session = Depends(get_db),
    current_user: User = Depends(
        customer_required
    )
):

    return get_customer_dashboard(
        db,
        current_user.id
    )