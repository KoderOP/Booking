from sqlalchemy import Column, Integer, String 
from sqlalchemy.orm import relationship
from app.database import Base 
from sqlalchemy import ForeignKey
from sqlalchemy.orm import relationship

class Property(Base): 
    __tablename__ = "properties" 
    id = Column(Integer, primary_key=True, index=True) 
    property_name = Column(String(255), nullable=False) 
    contact_number = Column(String(20), nullable=False) 
    state = Column(String(100), nullable=False)
    rooms = relationship(
    "Room",
    back_populates="property",
    cascade="all, delete"
    )
    owner_id = Column( Integer, ForeignKey("users.id"), nullable=False )
    owner = relationship("User", back_populates="properties")


    images = relationship(
    "PropertyImage",
    back_populates="property",
    cascade="all, delete-orphan"
)