from app.core.permissions import (
    admin_required
)

from app.models.user import User
@router.post(
    "",
    response_model=CategoryResponse
)
def create(
    category: CategoryCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        admin_required
    )
):

    return add_category(
        db,
        category
    )