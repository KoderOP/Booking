from datetime import date

from pydantic import BaseModel, ConfigDict


class BookingCreate(BaseModel):
    guest_name: str
    guest_phone: str
    guest_email: str | None = None

    check_in: date
    check_out: date


class BookingResponse(BookingCreate):
    id: int
    room_id: int
    number_of_nights: int

    model_config = ConfigDict(from_attributes=True)