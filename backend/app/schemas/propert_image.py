from pydantic import BaseModel, ConfigDict


class PropertyImageResponse(BaseModel):
    id: int
    image_url: str

    model_config = ConfigDict(
        from_attributes=True
    )