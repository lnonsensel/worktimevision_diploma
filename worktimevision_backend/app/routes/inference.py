from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
import app.schemas.schemas as schemas
import app.db.crud as crud
from app.db.database import get_db
from app.services.inference_service import get_inference

router = APIRouter()

@router.post("/inference", response_model=schemas.Activity)
def inferences_menu(db: Session = Depends(get_db)):
    return crud.get_cameras(db)

@router.get("/inference/{camera_id}")
def get_employee_actions(camera_id: int, db: Session = Depends(get_db)):
    if not crud.get_camera(db, camera_id):
        raise HTTPException(status_code=404, detail="Camera not found")
    inference = get_inference()
    inference.update_visions()
    frame_generator = inference.get_vision(camera_id, True, True)
    return StreamingResponse(
        frame_generator,
        media_type="multipart/x-mixed-replace; boundary=frame",
        headers={
            "Cache-Control": "no-store, no-cache, must-revalidate, max-age=0",
            "Pragma": "no-cache",
            "Expires": "0",
            "Connection": "keep-alive"
        }
    )