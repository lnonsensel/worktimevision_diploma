from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Float, Boolean
from sqlalchemy.orm import relationship
from app.db.database import Base
from datetime import datetime

class Camera(Base):
    __tablename__ = "cameras"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    rtsp_url = Column(String(255), nullable=False)
    is_active = Column(Boolean, default=True)
    processing_fps = Column(Integer, default=5)
    actions = relationship("Action", back_populates="camera")

class Employee(Base):
    __tablename__ = "employees"
    
    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(100), nullable=False)
    department = Column(String(50), nullable=False)
    position = Column(String(50))
    is_active = Column(Boolean, default=True)
    actions = relationship("Action", back_populates="employee")

class Action(Base):
    __tablename__ = "actions"
    
    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime, nullable=False)
    state = Column(String(20), nullable=False)  # working, meeting, etc.
    zone = Column(String(50))
    camera_id = Column(Integer, ForeignKey("cameras.id"))
    employee_id = Column(Integer, ForeignKey("employees.id"))
    
    camera = relationship("Camera", back_populates="actions")
    employee = relationship("Employee", back_populates="actions")

class Activity(Base):
    __tablename__ = "activities"
    
    id = Column(Integer, primary_key=True, index=True)
    employee_id = Column(Integer, ForeignKey("employees.id"))
    start_time = Column(DateTime, nullable=False)
    end_time = Column(DateTime, nullable=False)
    productive_time = Column(Float, default=0.0)
    total_time = Column(Float, nullable=False)
    kpi = Column(Float, nullable=False)

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    is_active = Column(Boolean, default=True)
    role = Column(String(20), default="manager")  # admin, manager, employee
    
    reports = relationship("Report", back_populates="author")

class Report(Base):
    __tablename__ = "reports"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    period_start = Column(DateTime, nullable=False)
    period_end = Column(DateTime, nullable=False)
    report_type = Column(String(20), nullable=False)
    generated_at = Column(DateTime, default=datetime.utcnow)
    download_url = Column(String(255))
    
    generated_by = Column(Integer, ForeignKey("users.id"))
    author = relationship("User", back_populates="reports")