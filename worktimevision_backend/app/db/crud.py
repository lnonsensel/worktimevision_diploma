from sqlalchemy.orm import Session
import app.db.models as models
import app.schemas.schemas as schemas
from datetime import datetime
from passlib.context import CryptContext
from sqlalchemy.exc import IntegrityError
from sqlalchemy import and_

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

def update_camera(db: Session, camera_id: int, camera_data: schemas.CameraUpdate):
    db_camera = get_camera(db, camera_id)
    if db_camera:
        for key, value in camera_data.model_dump(exclude_unset=True).items():
            setattr(db_camera, key, value)
        db.commit()
        db.refresh(db_camera)
    return db_camera

def create_activity(db: Session, activity: schemas.ActivityCreate):
    db_activity = models.Activity(**activity.model_dump())
    db.add(db_activity)
    db.commit()
    db.refresh(db_activity)
    return db_activity

def get_activities(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Activity).offset(skip).limit(limit).all()

def get_activity(db: Session, activity_id: int):
    return db.query(models.Activity).filter(models.Activity.id == activity_id).first()

def update_activity(db: Session, activity_id: int, activity_data: schemas.ActivityUpdate):
    db_activity = get_activity(db, activity_id)
    if db_activity:
        for key, value in activity_data.model_dump(exclude_unset=True).items():
            setattr(db_activity, key, value)
        db.commit()
        db.refresh(db_activity)
    return db_activity

def delete_activity(db: Session, activity_id: int):
    db_activity = get_activity(db, activity_id)
    if db_activity:
        db.delete(db_activity)
        db.commit()
        return True
    return False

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

def update_employee(db: Session, employee_id: int, employee_data: schemas.EmployeeUpdate):
    db_employee = get_employee(db, employee_id)
    if db_employee:
        for key, value in employee_data.model_dump(exclude_unset=True).items():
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

def update_report(db: Session, report_id: int, report_data: schemas.ReportUpdate):
    db_report = get_report(db, report_id)
    if db_report:
        for key, value in report_data.model_dump(exclude_unset=True).items():
            setattr(db_report, key, value)
        db.commit()
        db.refresh(db_report)
    return db_report

def delete_report(db: Session, report_id: int):
    db_report = get_report(db, report_id)
    if db_report:
        db.delete(db_report)
        db.commit()
        return True
    return False

def get_report_data(db: Session, employee_ids: list[int], start_date, end_date):
    employees = db.query(models.Employee).filter(models.Employee.id.in_(employee_ids)).all()
    result = {"period": f"{start_date.strftime('%Y-%m-%d')} <-> {end_date.strftime('%Y-%m-%d')}", "employees": []}
    for emp in employees:
        activities = db.query(models.Activity).filter(
            and_(
                models.Activity.camera_id == emp.camera_id,
                models.Activity.employee_id == emp.id,
                models.Activity.start_time >= start_date,
                models.Activity.end_time <= end_date
            )
        ).all()
        total_time = 0.0
        productive_time = 0.0
        for act in activities:
            duration = (act.end_time - act.start_time).total_seconds() / 3600.0
            total_time += duration
            if act.label in [1, 2]:
                productive_time += duration
        kpi = (productive_time / total_time) if total_time > 0 else 0.0
        result["employees"].append({
            "name": emp.full_name,
            "productive_time": productive_time,
            "total_time": total_time,
            "kpi": kpi,
            "activities": activities,
            "camera_id": emp.camera_id
        })
    return result

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
def create_user(db: Session, user: schemas.UserCreate):
    hashed_password = pwd_context.hash(user.password)
    db_user = models.User(
        username=user.username,
        email=user.email,
        hashed_password=hashed_password,
        role=user.role
    )
    db.add(db_user)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise ValueError("Username or email already exists")
    db.refresh(db_user)
    return db_user

def get_user_by_username(db: Session, username: str):
    return db.query(models.User).filter(models.User.username == username).first()

def get_users(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.User).offset(skip).limit(limit).all()

def get_user(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()