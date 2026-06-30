from pydantic import BaseModel, ConfigDict


class RoomCreate(BaseModel):
    room_name: str
    number_of_rooms: int
    price_room_only: int
    price_breakfast: int
    price_breakfast_dinner: int
    price_all_meals: int


class RoomUpdate(RoomCreate):
    pass

class RoomResponse(RoomCreate):
    id: int
    property_id: int
    model_config = ConfigDict(from_attributes=True)

from datetime import date
class RoomSearch(BaseModel):
    check_in: date
    check_out: date