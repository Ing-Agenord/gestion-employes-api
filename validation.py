from pydantic import BaseModel, Field, field_validator
from typing import Optional
from datetime import date

class EmployeeCreate(BaseModel):
    nom: str = Field(..., min_length=2, max_length=50)
    prenom: str = Field(..., min_length=2, max_length=50)
    email: str = Field(..., pattern=r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$')
    poste: str = Field(..., min_length=2, max_length=100)
    departement: str = Field(..., min_length=2, max_length=50)
    salaire: float = Field(..., gt=0, description="Salaire doit être strictement positif")
    date_embauche: date
    
    @field_validator('email')
    def validate_email(cls, v):
        if '@' not in v:
            raise ValueError('Email invalide')
        return v.lower()

class EmployeeResponse(EmployeeCreate):
    id: str  # Chanje de uuid.UUID a str
    
    class Config:
        from_attributes = True