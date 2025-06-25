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
    activities = relationship("Activity", back_populates="camera", cascade="all, delete-orphan")

class Activity(Base):
    __tablename__ = "activities"
    
    id = Column(Integer, primary_key=True, index=True)
    start_time = Column(DateTime, nullable=False)
    end_time = Column(DateTime, nullable=False)
    label = Column(Integer, nullable=False)
    zones_filepath = Column(String(150))
    camera_id = Column(Integer, ForeignKey("cameras.id", ondelete="CASCADE"))
    camera = relationship("Camera", back_populates="activities")

class Employee(Base):
    __tablename__ = "employees"
    
    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(100), nullable=False)
    department = Column(String(50), nullable=False)
    position = Column(String(50))
    is_active = Column(Boolean, default=True)
    camera_id = Column(Integer, ForeignKey("cameras.id", ondelete="CASCADE"))

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    is_active = Column(Boolean, default=True)
    role = Column(String(20), default="manager")
    
    reports = relationship("Report", back_populates="author", cascade="all, delete-orphan")

class Report(Base):
    __tablename__ = "reports"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    period_start = Column(DateTime, nullable=False)
    period_end = Column(DateTime, nullable=False)
    report_type = Column(String(20), nullable=False)
    generated_at = Column(DateTime, default=datetime.now)
    download_url = Column(String(255))
    
    generated_by = Column(Integer, ForeignKey("users.id", ondelete="SET NULL"))
    author = relationship("User", back_populates="reports")

# Action (если требуется отдельная сущность)
# class Action(Base):
#     __tablename__ = "actions"
#     id = Column(Integer, primary_key=True, index=True)
#     employee_id = Column(Integer, ForeignKey("employees.id", ondelete="CASCADE"))
#     timestamp = Column(DateTime, nullable=False)
#     action_type = Column(String(50), nullable=False)
#     description = Column(String(255))