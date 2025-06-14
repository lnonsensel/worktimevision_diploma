# app/schemas/schemas.py - Pydantic схемы для валидации данных
from pydantic import BaseModel
from datetime import datetime
from typing import List, Optional

class CameraBase(BaseModel):
    name: str
    rtsp_url: str
    processing_fps: int = 5

class CameraCreate(CameraBase):
    pass

class Camera(CameraBase):
    id: int
    is_active: bool
    
    class Config:
        orm_mode = True

class EmployeeBase(BaseModel):
    full_name: str
    department: str
    position: Optional[str] = None

class EmployeeCreate(EmployeeBase):
    pass

class Employee(EmployeeBase):
    id: int
    is_active: bool
    
    class Config:
        orm_mode = True

class ActionBase(BaseModel):
    timestamp: datetime
    state: str
    zone: Optional[str] = None
    camera_id: int
    employee_id: int

class ActionCreate(ActionBase):
    pass

class Action(ActionBase):
    id: int
    
    class Config:
        orm_mode = True

class ActivityReport(BaseModel):
    employee_id: int
    start_time: datetime
    end_time: datetime
    productive_time: float
    total_time: float
    kpi: float
    activities: List[dict]

# Дополнение к app/schemas/schemas.py

# ... предыдущие схемы ...

class ReportBase(BaseModel):
    name: str
    period_start: datetime
    period_end: datetime
    report_type: str  # daily, weekly, monthly

class ReportCreate(ReportBase):
    generated_by: int  # ID пользователя, сгенерировавшего отчет

class Report(ReportBase):
    id: int
    generated_at: datetime
    download_url: Optional[str] = None
    
    class Config:
        orm_mode = True

class ReportRequest(BaseModel):
    employee_ids: List[int]
    start_date: str
    end_date: str
    report_format: str = "pdf"  # pdf/csv

class KPIReport(BaseModel):
    employee_id: int
    start_date: str
    end_date: str
    productive_time: float
    total_time: float
    kpi: float
    trend: str  # up/down/stable

class HeatmapRequest(BaseModel):
    date: str
    resolution: str = "hourly"  # hourly/15min

# app/schemas/schemas.py
# ... предыдущий код ...

class UserBase(BaseModel):
    username: str
    email: str
    role: Optional[str] = "manager"

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: int
    is_active: bool
    
    class Config:
        orm_mode = True

class ReportBase(BaseModel):
    name: str
    period_start: datetime
    period_end: datetime
    report_type: str

class ReportCreate(ReportBase):
    generated_by: int

class Report(ReportBase):
    id: int
    generated_at: datetime
    download_url: Optional[str] = None
    author: Optional[User] = None
    
    class Config:
        orm_mode = True