from fastapi import FastAPI, Query
from typing import Optional, List
from pydantic import BaseModel

app = FastAPI(
    title="Healthcare Search API",
    description="APIs for searching medical procedures and doctors.",
    version="1.0.0"
)

# -----------------------------
# Mock data 
# -----------------------------
procedures_data = [
    {"id": 1, "name": "Cataract Surgery", "location": "Kochi", "price": 45000, "rating": 4.3},
    {"id": 2, "name": "Lasik Surgery", "location": "Kochi", "price": 60000, "rating": 4.5},
    {"id": 3, "name": "Cataract Surgery", "location": "Chennai", "price": 48000, "rating": 4.0},
]

doctors_data = [
    {"id": 1, "name": "Dr. Divya Narayan", "specialty": "Cardiology", "location": "Mumbai", "experience": 10, "consultation_fee": 1200, "availability": "today"},
    {"id": 2, "name": "Dr.  Nirav Babu", "specialty": "Cardiology", "location": "Mumbai", "experience": 4, "consultation_fee": 1000, "availability": "tomorrow"},
    {"id": 3, "name": "Dr. Sneha Sajeesh", "specialty": "Dermatology", "location": "Mumbai", "experience": 8, "consultation_fee": 1500, "availability": "today"},
]

# -----------------------------
# Models for Responses
# -----------------------------
class Procedure(BaseModel):
    id: int
    name: str
    location: str
    price: int
    rating: float

class Doctor(BaseModel):
    id: int
    name: str
    specialty: str
    location: str
    experience: int
    consultation_fee: int
    availability: str

# -----------------------------
# API Endpoints
# -----------------------------

@app.get("/api/procedures/search", response_model=List[Procedure])
def search_procedures(
    q: Optional[str] = Query(None, description="Search keyword for procedure name"),
    location: Optional[str] = Query(None, description="City or region name"),
    radius: Optional[str] = Query(None, description="Search radius (e.g., 25km)"),
    max_price: Optional[int] = Query(None, description="Maximum price in INR"),
    min_rating: Optional[float] = Query(None, description="Minimum average rating")
):
    results = procedures_data

    if q:
        results = [p for p in results if q.lower() in p["name"].lower()]
    if location:
        results = [p for p in results if p["location"].lower() == location.lower()]
    if max_price:
        results = [p for p in results if p["price"] <= max_price]
    if min_rating:
        results = [p for p in results if p["rating"] >= min_rating]

    return results


@app.get("/api/doctors/search", response_model=List[Doctor])
def search_doctors(
    specialty: Optional[str] = Query(None, description="Doctor's specialty"),
    location: Optional[str] = Query(None, description="City or region name"),
    experience_min: Optional[int] = Query(None, description="Minimum years of experience"),
    consultation_fee_max: Optional[int] = Query(None, description="Maximum consultation fee"),
    availability: Optional[str] = Query(None, description="Availability status (e.g., today, tomorrow)")
):
    results = doctors_data

    if specialty:
        results = [d for d in results if d["specialty"].lower() == specialty.lower()]
    if location:
        results = [d for d in results if d["location"].lower() == location.lower()]
    if experience_min:
        results = [d for d in results if d["experience"] >= experience_min]
    if consultation_fee_max:
        results = [d for d in results if d["consultation_fee"] <= consultation_fee_max]
    if availability:
        results = [d for d in results if d["availability"].lower() == availability.lower()]

    return results

# -----------------------------
# Run using:
# uvicorn main:app --reload
# -----------------------------
