from fastapi import APIRouter
from sqlalchemy.orm import Session
from fastapi import Depends

from app.schemas.auth import (
    GoogleToken,
    TokenResponse
)

from app.database import get_db

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)
from app.auth.google_auth import verify_google_token
from app.auth.jwt_handler import create_access_token
from app.auth.dependencies import get_current_user
from app.schemas.user import UserResponse
from app.models.user import User

@router.post("/google", response_model=TokenResponse)
def google_login(
    payload: GoogleToken,
    db: Session = Depends(get_db),
):

    google_user = verify_google_token(payload.token)

    user = db.query(User).filter(
        User.google_id == google_user["sub"]
    ).first()

    if not user:

        user = User(
            google_id=google_user["sub"],
            email=google_user["email"],
            full_name=google_user.get("name"),
            picture=google_user.get("picture"),
            role="guest"
        )

        db.add(user)
        db.commit()
        db.refresh(user)

    token = create_access_token(
        {
            "user_id": user.id,
            "email": user.email,
            "role": user.role,
        }
    )

    return {
        "access_token": token,
        "token_type": "bearer",
        "user": user
    }


@router.get(
    "/me",
    response_model=UserResponse
)
def get_me(
    current_user: User = Depends(get_current_user),
):
    return current_user