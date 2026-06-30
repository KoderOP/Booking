from datetime import date

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.room import Room
from app.models.booking import Booking
from app.models.property import Property
from app.models.user import User
from app.schemas.booking import BookingCreate, BookingResponse
from app.auth.dependencies import get_current_user

router = APIRouter(
    prefix="/rooms",
    tags=["Bookings"]
)

@router.post(
    "/{room_id}/bookings",response_model=BookingResponse)

def create_booking(
    room_id: int,
    booking: BookingCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
): 
    room_db = (
    db.query(Room)
    .filter(Room.id == room_id)
    .first()
    )

    property_db = (db.query(Property).filter(Property.id == room_db.property_id).first())

    if property_db.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="You are not allowed to create bookings for this room.")

    if room_db is None:
        raise HTTPException(
            status_code=404,
            detail="Room not found"
        )

    if booking.check_out <= booking.check_in:
        raise HTTPException(
            status_code=400,
            detail="Checkout must be after check-in."
        )
    
    number_of_nights = (
    booking.check_out - booking.check_in
    ).days

    overlap = (
    db.query(Booking)
    .filter(
        Booking.room_id == room_id,
        Booking.check_in < booking.check_out,
        Booking.check_out > booking.check_in
    )
    .count()
    )

    if overlap >= room_db.number_of_rooms:
        raise HTTPException(
            status_code=400,
            detail="No available rooms for the selected dates."
        )
    
    booking_db = Booking(
    room_id=room_id,
    guest_name=booking.guest_name,
    guest_phone=booking.guest_phone,
    guest_email=booking.guest_email,
    check_in=booking.check_in,
    check_out=booking.check_out,
    number_of_nights=number_of_nights
    )

    db.add(booking_db)
    db.commit()
    db.refresh(booking_db)
    return booking_db