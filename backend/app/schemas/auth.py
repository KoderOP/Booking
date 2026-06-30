from pydantic import BaseModel
from app.schemas.user import UserResponse

class GoogleToken(BaseModel):
    token: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserResponse