from pydantic import BaseModel, ConfigDict

class PropertyCreate(BaseModel):
    property_name: str
    contact_number: str
    state: str

class PropertyUpdate(PropertyCreate):
    pass

from app.schemas.property_image import PropertyImageResponse
class PropertyResponse(BaseModel):
    id: int
    property_name: str
    contact_number: str
    state: str

    images: list[PropertyImageResponse] = []

    model_config = ConfigDict(
        from_attributes=True
    )