from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.db.models import Employee
from app.db.dependencies import get_session
from validation import EmployeeCreate, EmployeeResponse

employee_routes = APIRouter(prefix="/api/v1/employees", tags=["Employees"])

@employee_routes.get("/", response_model=List[EmployeeResponse])
def get_all_employees(db: Session = Depends(get_session)):
    employees = db.query(Employee).all()
    return employees

@employee_routes.get("/{employee_id}", response_model=EmployeeResponse)
def get_employee_by_id(employee_id: str, db: Session = Depends(get_session)):
    employee = db.query(Employee).filter(Employee.id == employee_id).first()
    if not employee:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Employé non trouvé"
        )
    return employee

@employee_routes.post("/", response_model=EmployeeResponse, status_code=status.HTTP_201_CREATED)
def create_employee(employee_data: EmployeeCreate, db: Session = Depends(get_session)):
    existing_employee = db.query(Employee).filter(Employee.email == employee_data.email).first()
    if existing_employee:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cet email est déjà utilisé"
        )
    
    new_employee = Employee(
        nom=employee_data.nom,
        prenom=employee_data.prenom,
        email=employee_data.email,
        poste=employee_data.poste,
        departement=employee_data.departement,
        salaire=employee_data.salaire,
        date_embauche=employee_data.date_embauche
    )
    
    db.add(new_employee)
    db.commit()
    db.refresh(new_employee)
    return new_employee

@employee_routes.put("/{employee_id}", response_model=EmployeeResponse)
def update_employee(employee_id: str, employee_data: EmployeeCreate, db: Session = Depends(get_session)):
    employee = db.query(Employee).filter(Employee.id == employee_id).first()
    if not employee:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Employé non trouvé"
        )
    
    existing_employee = db.query(Employee).filter(
        Employee.email == employee_data.email,
        Employee.id != employee_id
    ).first()
    if existing_employee:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cet email est déjà utilisé par un autre employé"
        )
    
    employee.nom = employee_data.nom
    employee.prenom = employee_data.prenom
    employee.email = employee_data.email
    employee.poste = employee_data.poste
    employee.departement = employee_data.departement
    employee.salaire = employee_data.salaire
    employee.date_embauche = employee_data.date_embauche
    
    db.commit()
    db.refresh(employee)
    return employee

@employee_routes.delete("/{employee_id}")
def delete_employee(employee_id: str, db: Session = Depends(get_session)):
    employee = db.query(Employee).filter(Employee.id == employee_id).first()
    if not employee:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Employé non trouvé"
        )
    
    db.delete(employee)
    db.commit()
    return {"message": "Employé licencié avec succès", "id": employee_id}