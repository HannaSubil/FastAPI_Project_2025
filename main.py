from fastapi import FastAPI, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import and_
from database import get_db
from typing import List, Optional
from database import SessionLocal, engine 
import models
from models import Procedure, Doctor
from schemas import ProcedureOut, DoctorOut



models.Base.metadata.create_all(bind=engine)
app = FastAPI(
    title="Healthcare Search API",
    description="APIs for searching medical procedures and doctors.",
    
)


# Dependency for DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# -----------------------------
# API Endpoints
# -----------------------------
# -------------------- PROCEDURES--------------------
@app.get("/api/procedures/search", response_model=List[ProcedureOut])
def search_procedures(
    q: Optional[str] = Query(None),
    location: Optional[str] = Query(None),
    max_price: Optional[int] = Query(None),
    min_rating: Optional[float] = Query(None),
    db: Session = Depends(get_db)
):
    query = db.query(Procedure)

    if q:
        query = query.filter(Procedure.name.ilike(f"%{q}%"))
    if location:
        query = query.filter(Procedure.location.ilike(f"%{location}%"))
    if max_price is not None:
        query = query.filter(Procedure.price <= max_price)
    if min_rating is not None:
        query = query.filter(Procedure.rating >= min_rating)

    return query.all()

# -------------------- DOCTORS --------------------

@app.get("/api/doctors/search", response_model=List[DoctorOut])
def search_doctors(
    specialty: Optional[str] = Query(None),
    location: Optional[str] = Query(None),
    experience_min: Optional[int] = Query(None),
    consultation_fee_max: Optional[int] = Query(None),
    availability: Optional[str] = Query(None),
    db: Session = Depends(get_db)
):
    query = db.query(Doctor)

    if specialty:
        query = query.filter(Doctor.specialty.ilike(f"%{specialty}%"))
    if location:
        query = query.filter(Doctor.location.ilike(f"%{location}%"))
    if experience_min is not None:
        query = query.filter(Doctor.experience >= experience_min)
    if consultation_fee_max is not None:
        query = query.filter(Doctor.consultation_fee <= consultation_fee_max)
    if availability:
        query = query.filter(Doctor.availability.ilike(f"%{availability}%"))

    return query.all()


