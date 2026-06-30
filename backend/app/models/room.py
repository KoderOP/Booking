from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from app.database import Base


class Room(Base):
    __tablename__ = "rooms"

    id = Column(Integer, primary_key=True, index=True)

    property_id = Column(
        Integer,
        ForeignKey("properties.id"),
        nullable=False
    )

    room_name = Column(String(100), nullable=False)

    number_of_rooms = Column(Integer, nullable=False)

    price_room_only = Column(Integer, nullable=False)

    price_breakfast = Column(Integer, nullable=False)
    price_breakfast_dinner = Column(Integer, nullable=False)
    price_all_meals = Column(Integer, nullable=False)

    property = relationship(
    "Property",
    back_populates="rooms"
    )
    

    bookings = relationship(
    "Booking",
    back_populates="room",
    cascade="all, delete"
    )