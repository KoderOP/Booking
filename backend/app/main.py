from fastapi import FastAPI
from app.schemas.property import PropertyCreate, PropertyResponse
from app.routers.property import router as property_router
from app.models import property
from app.models import room
import app.models.property
import app.models.room
import app.models.booking
import app.models.user
from app.routers.room import router as room_router
from app.routers.auth import router as auth_router
import app.models.property_image

from fastapi.staticfiles import StaticFiles

from app.database import Base, engine
app = FastAPI( title="Tripkraftr Homestay Booking API",
    description="Backend API for managing homestays, rooms and bookings.",
    version="1.0.0"
)

app.include_router(property_router)
app.include_router(room_router)
app.include_router(auth_router)
Base.metadata.create_all(bind=engine)


@app.get("/")
def home():
    return {
        "message": "Welcome to Homestay Booking API!"
    }

@app.get("/about")
def about():
    return {
        "project": "Homestay Booking",
        "backend": "FastAPI",
        "database": "MySQL"
    }





@app.get("/rooms")
def rooms():
    return {
        "project": "Homestay Booking",
        "backend": "FastAPI",
        "database": "MySQL"
    }

@app.get("/bookings")
def bookings():
    return {
        "project": "Homestay Booking",
        "backend": "FastAPI",
        "database": "MySQL"
    }

@app.get("/availability")
def availability():
    return {
        "project": "Homestay Booking",
        "backend": "FastAPI",
        "database": "MySQL"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }

'''
@app.post("/properties")
def create_property(property: PropertyCreate):

    print("Function executed ")

    return{
        "message" : "Property received successfully!",
        "data": property
    }
'''

app.mount(
    "/uploads",
    StaticFiles(directory="uploads"),
    name="uploads"
)