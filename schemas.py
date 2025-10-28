from pydantic import BaseModel
from typing import Optional

class ProcedureOut(BaseModel):
    id: int
    name: str
    location: str
    price: int
    rating: float

    class Config:
        from_attributes = True  


class DoctorOut(BaseModel):
    id: int
    name: str
    specialty: str
    location: str
    experience: int
    consultation_fee: int
    availability: str
    class Config:
       from_attributes = True