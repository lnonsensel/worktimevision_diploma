from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import app.schemas.schemas as schemas
import app.db.crud as crud
from app.db.database import get_db
from datetime import datetime, timedelta

router = APIRouter()

@router.post("/actions", response_model=schemas.Activity)
def create_action(action: schemas.ActivityCreate, db: Session = Depends(get_db)):
    return crud.create_action(db, action)

@router.get("/actions/cameras/{camera_id}", response_model=list[schemas.Activity])
def get_camera_actions(
    employee_id: int,
    start: datetime = datetime.utcnow() - timedelta(days=1),
    end: datetime = datetime.utcnow(),
    db: Session = Depends(get_db)
):
    return crud.get_employee_actions(db, employee_id, start, end)

@router.get("/actions/activity/{employee_id}")
def get_employee_activity(
    employee_id: int,
    period: str = "daily",
    db: Session = Depends(get_db)
):
    from datetime import datetime, timedelta
    now = datetime.utcnow()
    if period == "daily":
        start = now.replace(hour=0, minute=0, second=0, microsecond=0)
        end = now
    elif period == "weekly":
        start = now - timedelta(days=7)
        end = now
    elif period == "monthly":
        start = now - timedelta(days=30)
        end = now
    else:
        start = now - timedelta(days=1)
        end = now
    # Получаем активности сотрудника
    activities = db.query(crud.models.Activity).filter(
        crud.models.Activity.start_time >= start,
        crud.models.Activity.end_time <= end
    ).all()
    # TODO: если появится связь Activity <-> Employee, добавить фильтр по employee_id
    total_time = 0.0
    productive_time = 0.0
    for act in activities:
        duration = (act.end_time - act.start_time).total_seconds() / 3600.0
        total_time += duration
        if act.label in [1, 2]:
            productive_time += duration
    kpi = (productive_time / total_time) if total_time > 0 else 0.0
    return {
        "employee_id": employee_id,
        "start_time": start.isoformat(),
        "end_time": end.isoformat(),
        "productive_time": productive_time,
        "total_time": total_time,
        "kpi": kpi,
        "activities": [
            {"start": act.start_time.isoformat(), "end": act.end_time.isoformat(), "state": act.label} for act in activities
        ]
    }