# app/routes/actions.py - Роутер для работы с действиями сотрудников
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import app.schemas.schemas as schemas
import app.db.crud as crud
from app.db.database import get_db
from datetime import datetime, timedelta

router = APIRouter()

@router.post("/actions/", response_model=schemas.Action)
def create_action(action: schemas.ActionCreate, db: Session = Depends(get_db)):
    return crud.create_action(db, action)

@router.get("/actions/employee/{employee_id}", response_model=list[schemas.Action])
def get_employee_actions(
    employee_id: int, 
    start: datetime = datetime.utcnow() - timedelta(days=1),
    end: datetime = datetime.utcnow(),
    db: Session = Depends(get_db)
):
    return crud.get_employee_actions(db, employee_id, start, end)

@router.get("/actions/activity/{employee_id}", response_model=schemas.ActivityReport)
def get_employee_activity(
    employee_id: int,
    period: str = "daily",  # daily, weekly, monthly
    db: Session = Depends(get_db)
):
    activity_data = crud.calculate_employee_activity(db, employee_id, period)
    if not activity_data:
        raise HTTPException(status_code=404, detail="Activity data not found")
    return activity_data