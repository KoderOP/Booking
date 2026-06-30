from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.auth.dependencies import get_current_user
from app.models.user import User
from app.database import get_db
from app.models.property import Property

from app.schemas.property import (
    PropertyCreate, 
    PropertyUpdate, 
    PropertyResponse)

from fastapi import HTTPException

router = APIRouter()

@router.post(
    "/properties",
    response_model=PropertyResponse
)
def create_property(
    property: PropertyCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    new_property = Property(
        property_name=property.property_name,
        contact_number=property.contact_number,
        state=property.state,
        owner_id=current_user.id
)
    
    db.add(new_property)
    db.commit()
    db.refresh(new_property)
    return new_property

@router.get("/properties", response_model=list[PropertyResponse])
def get_properties(db: Session = Depends(get_db)):
    properties = db.query(Property).all()
    return properties


@router.get("/properties/{property_id}", response_model=PropertyResponse)
def get_property(
    property_id: int,
    db: Session = Depends(get_db)
):
    property = (
        db.query(Property)
        .filter(Property.id == property_id)
        .first()
    )

    if property is None:
        raise HTTPException(
            status_code=404,
            detail="Property not found"
        )

    return property


@router.put("/properties/{property_id}", response_model=PropertyResponse)
def update_property(
    property_id: int,
    property: PropertyUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    property_db = (
        db.query(Property)
        .filter(Property.id == property_id)
        .first()
    )

    if property_db.owner_id != current_user.id:
        raise HTTPException(
            status_code=403,
            detail="You are not the owner of this property"
        )

    property_db.property_name = property.property_name
    property_db.contact_number = property.contact_number
    property_db.state = property.state
    db.commit()
    db.refresh(property_db)
    return property_db

@router.delete("/properties/{property_id}")
def delete_property(
    property_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    property_db = (
        db.query(Property)
        .filter(Property.id == property_id)
        .first()
    )

    if property_db.owner_id != current_user.id:
        raise HTTPException(
            status_code=403,
            detail="You are not the owner of this property"
        )

    if property_db is None:
        raise HTTPException(
            status_code=404,
            detail="Property not found"
        )

    db.delete(property_db)
    db.commit()
    return {"message": "Property deleted successfully"}
