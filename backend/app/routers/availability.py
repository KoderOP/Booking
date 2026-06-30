from datetime import date

from fastapi import APIRouter, Depends, HTTPException

from sqlalchemy.orm import Session

from app.database import get_db

from app.models.property import Property

from app.models.booking import Booking

from app.schemas.availability import (
    PropertyAvailability,
    RoomAvailability,
)

router = APIRouter(
    prefix="/properties",
    tags=["Availability"]
)
@router.get(
    "/{property_id}/availability",
    response_model=PropertyAvailability
)
def get_availability(
    property_id: int,
    check_in: date,
    check_out: date,
    db: Session = Depends(get_db)
):
    

    if check_out <= check_in:
        raise HTTPException(status_code=400, detail="Invalid dates." )
    
    property_db = db.query(Property).filter(Property.id == property_id).first()
    if property_db is None:
        raise HTTPException(status_code=404, detail="Property not found")
    
    rooms=[]
    for room in property_db.rooms:
        overlap = (
            db.query(Booking)
            .filter(
                Booking.room_id == room.id,
                Booking.check_in < check_out,
                Booking.check_out > check_in
            )
            .count()
        )
        available = room.number_of_rooms - overlap
        available = max(available, 0)
        rooms.append(
        RoomAvailability(
            room_name=room.room_name,
            available_rooms=available,
            price_room_only=room.price_room_only,
            price_breakfast=room.price_breakfast,
            price_breakfast_dinner=room.price_breakfast_dinner,
            price_all_meals=room.price_all_meals
        )
    )

    return PropertyAvailability(

    property_name=property_db.property_name,

    state=property_db.state,

    region=property_db.region,

    address=property_db.address,

    rooms=rooms
    )
