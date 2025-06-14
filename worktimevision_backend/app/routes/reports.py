# app/routes/reports.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import app.schemas.schemas as schemas
import app.db.crud as crud
from app.db.database import get_db
from app.services.report_service import generate_pdf_report
from datetime import datetime

router = APIRouter()

@router.post("/reports/", response_model=schemas.Report)
def create_report(report: schemas.ReportCreate, db: Session = Depends(get_db)):
    return crud.create_report(db, report)

@router.get("/reports/", response_model=list[schemas.Report])
def read_reports(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_reports(db, skip=skip, limit=limit)

@router.get("/reports/{report_id}", response_model=schemas.Report)
def read_report(report_id: int, db: Session = Depends(get_db)):
    db_report = crud.get_report(db, report_id)
    if db_report is None:
        raise HTTPException(status_code=404, detail="Report not found")
    return db_report

@router.post("/reports/generate/{report_type}")
def generate_report(
    report_type: str,  # pdf или csv
    request: schemas.ReportRequest,
    db: Session = Depends(get_db)
):
    report_data = crud.get_report_data(
        db, 
        request.employee_ids, 
        request.start_date, 
        request.end_date
    )
    
    if report_type == "pdf":
        report_content = generate_pdf_report(report_data)
        content_type = "application/pdf"
        filename = f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
    else:
        raise HTTPException(status_code=400, detail="Invalid report type")
    
    return {
        "filename": filename,
        "content": report_content,
        "content_type": content_type
    }

@router.get("/reports/heatmap/{employee_id}")
def generate_heatmap(
    employee_id: int,
    date: str,
    db: Session = Depends(get_db)
):
    heatmap_data = crud.get_heatmap_data(db, employee_id, date)
    if not heatmap_data:
        raise HTTPException(status_code=404, detail="Heatmap data not available")
    
    # Здесь будет преобразование данных в изображ