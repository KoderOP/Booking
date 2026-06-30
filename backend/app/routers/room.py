from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models.property import Property
from app.models.room import Room
from app.models.booking import Booking
from app.schemas.room import RoomCreate, RoomResponse, RoomSearch
from fastapi import HTTPException

from app.auth.dependencies import get_current_user
from app.models.user import User
from app.models.property import Property

router = APIRouter(prefix="/properties", tags=["Rooms"])

@router.post("/{property_id}/rooms", response_model=RoomResponse)
def create_room(
    property_id: int,
    room: RoomCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    # Check if the property exists
    property_db = db.query(Property).filter(
        Property.id == property_id
    ).first()

    if property_db is None:
        raise HTTPException(
            status_code=404,
            detail="Property not found"
        )

    # Check if the logged-in user owns this property
    if property_db.owner_id != current_user.id:
        raise HTTPException(
            status_code=403,
            detail="You are not allowed to add rooms to this property"
        )

    room_db = Room(
        property_id=property_id,
        room_name=room.room_name,
        number_of_rooms=room.number_of_rooms,
        price_room_only=room.price_room_only,
        price_breakfast=room.price_breakfast,
        price_breakfast_dinner=room.price_breakfast_dinner,
        price_all_meals=room.price_all_meals
    )

    db.add(room_db)
    db.commit()
    db.refresh(room_db)

    return room_db

@router.get(
    "/{property_id}/rooms",
    response_model=List[RoomResponse]
)
def get_rooms(
    property_id: int,
    db: Session = Depends(get_db)
):
    # Check if the property exists
    property_db = db.query(Property).filter(Property.id == property_id).first()
    if property_db is None:
        raise HTTPException(status_code=404, detail="Property not found")

    return property_db.rooms

@router.post("/search", response_model=list[RoomResponse])
def search_rooms(
    search: RoomSearch,
    db: Session = Depends(get_db)
):
    
    if search.check_out <= search.check_in:
        raise HTTPException(status_code=400, detail="Checkout must be after check-in.")
    
    rooms = db.query(Room).all()
    
    available_rooms = []

    for room in rooms:
        overlap = (
            db.query(Booking)
            .filter(
                Booking.room_id == room.id,
                Booking.check_in < search.check_out,
                Booking.check_out > search.check_in
            )
            .count()
        )

        if overlap < room.number_of_rooms:
            available_rooms.append(room)

    
    return available_rooms