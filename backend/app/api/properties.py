from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.api.deps import require_role
from app.db.session import get_db
from app.models import AuditLog, Property, User
from app.schemas.schemas import PropertyIn, PropertyOut

router = APIRouter(prefix="/properties", tags=["properties"])
landlord = require_role("landlord")

@router.post("", response_model=PropertyOut, status_code=201)
def create(body: PropertyIn, user: User = Depends(landlord), db: Session = Depends(get_db)):
    prop = Property(owner_id=user.id, **body.model_dump())
    db.add(prop)
    db.flush()
    db.add(AuditLog(user_id=user.id, action="property.create", entity_id=prop.id))
    db.commit()
    return prop

@router.get("", response_model=list[PropertyOut])
def list_all(user: User = Depends(landlord), db: Session = Depends(get_db)):
    return db.scalars(select(Property).where(Property.owner_id == user.id).order_by(Property.id)).all()

@router.get("/{property_id}", response_model=PropertyOut)
def get_one(property_id: int, user: User = Depends(landlord), db: Session = Depends(get_db)):
    prop = db.scalar(select(Property).where(Property.id == property_id, Property.owner_id == user.id))
    if not prop:
        raise HTTPException(404, "Property not found")
    return prop
