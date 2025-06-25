from pydantic import BaseModel
from datetime import datetime
from typing import List, Optional

class CameraBase(BaseModel):
    name: str
    rtsp_url: str
    processing_fps: int = 5

class CameraCreate(CameraBase):
    pass

class CameraUpdate(BaseModel):
    name: Optional[str] = None
    rtsp_url: Optional[str] = None
    processing_fps: Optional[int] = None
    is_active: Optional[bool] = None

class Camera(CameraBase):
    id: int
    is_active: bool
    
    model_config = {"from_attributes": True}

class EmployeeBase(BaseModel):
    full_name: str
    department: str
    position: Optional[str] = None

class EmployeeCreate(EmployeeBase):
    pass

class EmployeeUpdate(BaseModel):
    full_name: Optional[str] = None
    department: Optional[str] = None
    position: Optional[str] = None
    is_active: Optional[bool] = None

class Employee(EmployeeBase):
    id: int
    is_active: bool
    
    model_config = {"from_attributes": True}

class ActivityBase(BaseModel):
    start_time: datetime
    end_time: datetime
    label: int
    zones_filepath: str
    camera_id: int
    employee_id: Optional[int] = None

class ActivityCreate(ActivityBase):
    pass

class ActivityUpdate(BaseModel):
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None
    label: Optional[int] = None
    zones_filepath: Optional[str] = None
    camera_id: Optional[int] = None
    employee_id: Optional[int] = None

class Activity(ActivityBase):
    id: int
    
    model_config = {"from_attributes": True}

class ReportBase(BaseModel):
    name: str
    period_start: datetime
    period_end: datetime
    report_type: str

class ReportCreate(ReportBase):
    generated_by: Optional[int] = None

class ReportUpdate(BaseModel):
    name: Optional[str] = None
    period_start: Optional[datetime] = None
    period_end: Optional[datetime] = None
    report_type: Optional[str] = None
    download_url: Optional[str] = None

class Report(ReportBase):
    id: int
    generated_at: datetime
    download_url: Optional[str] = None
    author: Optional['User'] = None
    
    model_config = {"from_attributes": True}

class ReportRequest(BaseModel):
    employee_ids: List[int]
    start_date: datetime
    end_date: datetime
    report_format: str = "pdf"

class KPIReport(BaseModel):
    employee_id: int
    start_date: datetime
    end_date: datetime
    productive_time: float
    total_time: float
    kpi: float
    trend: str

class HeatmapRequest(BaseModel):
    date: datetime
    resolution: str = "hourly"

class UserBase(BaseModel):
    username: str
    email: str
    role: Optional[str] = "manager"

class UserCreate(UserBase):
    password: str

class UserUpdate(BaseModel):
    username: Optional[str] = None
    email: Optional[str] = None
    password: Optional[str] = None
    role: Optional[str] = None
    is_active: Optional[bool] = None

class User(UserBase):
    id: int
    is_active: bool
    
    model_config = {"from_attributes": True}