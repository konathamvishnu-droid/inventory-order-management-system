from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.core.security import (
    create_access_token,
    hash_password,
    verify_password,
)
from app.models.user import User
from app.repositories.user import (
    create_user,
    get_user_by_email,
)
from app.schemas.auth import (
    Token,
    UserLogin,
    UserRegister,
)


def register_user(
    db: Session,
    user_data: UserRegister
):
    existing_user = get_user_by_email(
        db,
        user_data.email,
    )

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Email already registered",
        )

    user = User(
        full_name=user_data.full_name,
        email=user_data.email,
        hashed_password=hash_password(
            user_data.password
        ),
    )

    return create_user(
        db,
        user,
    )


def login_user(
    db: Session,
    user_data: UserLogin,
):
    user = get_user_by_email(
        db,
        user_data.email,
    )

    if not user:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password",
        )

    if not verify_password(
        user_data.password,
        user.hashed_password,
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password",
        )

    token = create_access_token(
        {
            "sub": user.email,
            "role": str(user.role),
        }
    )

    return Token(
        access_token=token,
        token_type="bearer",
    )