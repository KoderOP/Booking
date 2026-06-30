from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

from app.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    google_id = Column(String(255), unique=True, nullable=False)

    email = Column(String(255), unique=True, nullable=False)

    full_name = Column(String(255))

    picture = Column(String(500))

    role = Column(
    String(20),
    nullable=False,default="guest")

    properties = relationship("Property", back_populates="owner")

    default="guest"