from pydantic import BaseModel


class RoomAvailability(BaseModel):

    room_name: str

    available_rooms: int

    price_room_only: int

    price_breakfast: int

    price_breakfast_dinner: int

    price_all_meals: int


class PropertyAvailability(BaseModel):

    property_name: str

    state: str

    region: str

    address: str

    rooms: list[RoomAvailability]