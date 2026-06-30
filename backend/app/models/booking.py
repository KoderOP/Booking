from sqlalchemy import Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import relationship

from app.database import Base

class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True, index=True)

    room_id = Column(
        Integer,
        ForeignKey("rooms.id"),
        nullable=False
    )

    guest_name = Column(String(100), nullable=False)

    guest_phone = Column(String(20), nullable=False)

    guest_email = Column(String(255))

    check_in = Column(Date, nullable=False)

    check_out = Column(Date, nullable=False)

    number_of_nights = Column(Integer, nullable=False)

    room = relationship(
    "Room",
    back_populates="bookings"
)