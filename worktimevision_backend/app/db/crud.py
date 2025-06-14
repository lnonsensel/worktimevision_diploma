# app/db/crud.py - CRUD операции с базой данных
from sqlalchemy.orm import Session
import app.db.models as models
import app.schemas.schemas as schemas
from datetime import datetime
from passlib.context import CryptContext

def create_camera(db: Session, camera: schemas.CameraCreate):
    db_camera = models.Camera(**camera.model_dump())
    db.add(db_camera)
    db.commit()
    db.refresh(db_camera)
    return db_camera

def get_cameras(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Camera).offset(skip).limit(limit).all()

def get_camera(db: Session, camera_id: int):
    return db.query(models.Camera).filter(models.Camera.id == camera_id).first()

def delete_camera(db: Session, camera_id: int):
    db_camera = get_camera(db, camera_id)
    if db_camera:
        db.delete(db_camera)
        db.commit()
        return True
    return False

def update_camera(db: Session, camera_id: int, camera_data: schemas.CameraCreate):
    db_camera = get_camera(db, camera_id)
    if db_camera:
        for key, value in camera_data.model_dump().items():
            setattr(db_camera, key, value)
        db.commit()
        db.refresh(db_camera)
    return db_camera


def create_action(db: Session, action: schemas.ActionCreate):
    db_action = models.Action(**action.model_dump())
    db.add(db_action)
    db.commit()
    db.refresh(db_action)
    return db_action

def get_employee_actions(db: Session, employee_id: int, start: datetime, end: datetime):
    return db.query(models.Action).filter(
        models.Action.employee_id == employee_id,
        models.Action.timestamp >= start,
        models.Action.timestamp <= end
    ).order_by(models.Action.timestamp).all()

def calculate_employee_activity(db: Session, employee_id: int, period: str):
    # Здесь должна быть сложная логика агрегации данных
    # Возвращаем заглушку для примера
    return {
        "employee_id": employee_id,
        "start_time": "2023-01-01T00:00:00",
        "end_time": "2023-01-01T23:59:59",
        "productive_time": 6.5,
        "total_time": 8.0,
        "kpi": 0.8125,
        "activities": [
            {"start": "09:00", "end": "11:30", "state": "working"},
            {"start": "11:30", "end": "12:00", "state": "break"},
            # ...
        ]
    }

def create_employee(db: Session, employee: schemas.EmployeeCreate):
    db_employee = models.Employee(**employee.model_dump())
    db.add(db_employee)
    db.commit()
    db.refresh(db_employee)
    return db_employee

def get_employees(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Employee).offset(skip).limit(limit).all()

def get_employee(db: Session, employee_id: int):
    return db.query(models.Employee).filter(models.Employee.id == employee_id).first()

def update_employee(db: Session, employee_id: int, employee_data: schemas.EmployeeCreate):
    db_employee = get_employee(db, employee_id)
    if db_employee:
        for key, value in employee_data.model_dump().items():
            setattr(db_employee, key, value)
        db.commit()
        db.refresh(db_employee)
    return db_employee

def delete_employee(db: Session, employee_id: int):
    db_employee = get_employee(db, employee_id)
    if db_employee:
        db.delete(db_employee)
        db.commit()
        return True
    return False

def create_report(db: Session, report: schemas.ReportCreate):
    db_report = models.Report(**report.model_dump())
    db.add(db_report)
    db.commit()
    db.refresh(db_report)
    return db_report

def get_reports(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Report).offset(skip).limit(limit).all()

def get_report(db: Session, report_id: int):
    return db.query(models.Report).filter(models.Report.id == report_id).first()

def calculate_kpi(db: Session, employee_id: int, start_date: str, end_date: str):
    # Реальная логика расчета KPI
    # Пример: запрос к БД для получения данных о времени работы
    productive_time = 6.5
    total_time = 8.0
    kpi_value = productive_time / total_time if total_time > 0 else 0
    
    return {
        "employee_id": employee_id,
        "start_date": start_date,
        "end_date": end_date,
        "productive_time": productive_time,
        "total_time": total_time,
        "kpi": kpi_value,
        "trend": "up" if kpi_value > 0.7 else "down"
    }

def get_report_data(db: Session, employee_ids: list[int], start_date: str, end_date: str):
    # Получение данных для отчета из БД
    # В реальной системе здесь будет сложный SQL-запрос
    return {
        "period": f"{start_date} to {end_date}",
        "employees": [
            {"id": 1, "name": "Иванов И.И.", "kpi": 0.85},
            {"id": 2, "name": "Петров П.П.", "kpi": 0.78}
        ],
        "departments": [
            {"name": "Отдел разработки", "avg_kpi": 0.82},
            {"name": "Техническая поддержка", "avg_kpi": 0.76}
        ]
    }

def get_heatmap_data(db: Session, employee_id: int, date: str):
    # Получение данных для heatmap
    # В реальной системе: запрос к таблице действий
    return {
        "employee_id": employee_id,
        "date": date,
        "activity_zones": [
            {"x": 100, "y": 200, "duration": 120, "activity": "working"},
            {"x": 300, "y": 150, "duration": 90, "activity": "meeting"}
        ]
    }
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
def create_user(db: Session, user: schemas.UserCreate):
    # В реальной системе здесь должно быть хеширование пароля!
    hashed_password = pwd_context.hash(user.password)
    db_user = models.User(
        username=user.username,
        email=user.email,
        hashed_password=user.password,  # Заглушка: в реальной системе использовать bcrypt
        role=user.role
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def get_user_by_username(db: Session, username: str):
    return db.query(models.User).filter(models.User.username == username).first()

def get_users(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.User).offset(skip).limit(limit).all()

def get_user(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()