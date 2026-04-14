from sqlalchemy import Column, String, Float, Date
from sqlalchemy.ext.declarative import declarative_base
import uuid

Base = declarative_base()

class Employee(Base):
    __tablename__ = "employees"
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    nom = Column(String(50), nullable=False)
    prenom = Column(String(50), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    poste = Column(String(100), nullable=False)
    departement = Column(String(50), nullable=False)
    salaire = Column(Float, nullable=False)
    date_embauche = Column(Date, nullable=False)