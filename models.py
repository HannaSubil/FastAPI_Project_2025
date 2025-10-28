from sqlalchemy import Column, Integer, String, Float
from database import Base


class Procedure(Base):
    __tablename__ = "procedures"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    location = Column(String, nullable=False)
    price = Column(Integer, nullable=False)
    rating = Column(Float, nullable=False)
    
class Doctor(Base):
    __tablename__ = "doctors"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    specialty = Column(String, nullable=False)
    location = Column(String, nullable=False)
    experience = Column(Integer, nullable=False)
    consultation_fee = Column(Integer, nullable=False)
    availability = Column(String, nullable=False)