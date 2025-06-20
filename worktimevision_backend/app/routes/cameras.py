from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import app.schemas.schemas as schemas
import app.db.crud as crud
import app.db.models as models
from app.db.database import get_db
from app.services.inference_service import get_inference
router = APIRouter()

@router.post("/cameras/", response_model=schemas.Camera)
def create_camera(camera: schemas.CameraCreate, db: Session = Depends(get_db)):
    inference = get_inference()
    inference.update_visions()
    return crud.create_camera(db, camera)

@router.get("/cameras/", response_model=list[schemas.Camera])
def read_cameras(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_cameras(db, skip=skip, limit=limit)

@router.get("/cameras/{camera_id}", response_model=schemas.Camera)
def read_camera(camera_id: int, db: Session = Depends(get_db)):
    db_camera = crud.get_camera(db, camera_id)
    if db_camera is None:
        raise HTTPException(status_code=404, detail="Camera not found")
    return db_camera

@router.put("/cameras/{camera_id}", response_model=schemas.Camera)
def update_camera(
    camera_id: int, 
    camera: schemas.CameraCreate,
    db: Session = Depends(get_db)
):
    inference = get_inference()
    inference.update_visions()
    db_camera = crud.update_camera(db, camera_id, camera)
    if db_camera is None:
        raise HTTPException(status_code=404, detail="camera not found")
    return db_camera

@router.delete("/cameras/{camera_id}")
def delete_camera(camera_id: int, db: Session = Depends(get_db)):
    inference = get_inference()
    inference.update_visions()
    if not crud.delete_camera(db, camera_id):
        raise HTTPException(status_code=404, detail="Camera not found")
    return {"message": "Camera deleted"}