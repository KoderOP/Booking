from pydantic import BaseModel, ConfigDict

class UserResponse(BaseModel):
    id: int
    full_name: str
    email: str
    picture: str | None = None
    role: str

    model_config = ConfigDict(from_attributes=True)