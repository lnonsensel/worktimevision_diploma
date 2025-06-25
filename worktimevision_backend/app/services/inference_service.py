from app.utils.logger import setup_logger
from app.services.nn.worktimevision import WorkTimeVisionAI
from app.db.database import get_db
from app.db.crud import get_cameras, get_camera, create_activity
from app.schemas.schemas import ActivityCreate
from dataclasses import asdict
import time
logger = setup_logger("inference")

class InferenceService:
    def __init__(self):
        self.visions: dict[int, WorkTimeVisionAI] = {}
        self.last_update_visions = time.time()
        self.update_visions()
        self.last_save_activities = None

    def save_activities(self):
        for camera_id, vision in self.visions.items():
            vision.save_activities()

    def update_visions(self):
        if time.time() - self.last_update_visions < 4:
            return
        init_db = get_db()
        cameras = get_cameras(next(init_db))
        self.cameras = {camera.id:camera for camera in cameras}
        for camera in cameras:
            if self.visions.get(camera.id) is None:
                self.visions[camera.id] = WorkTimeVisionAI(camera.rtsp_url, camera.id, use_boxes=False, use_heatmap=False)
            elif camera.rtsp_url != self.visions[camera.id].rtsp_url:
                self.visions[camera.id] = WorkTimeVisionAI(camera.rtsp_url, camera.id, use_boxes=False, use_heatmap=False)
        visions_keys = list(self.visions.keys())
        for vision_key in visions_keys:
            if self.cameras.get(vision_key) is None:
                self.visions.pop(vision_key)
        self.last_update_visions = time.time()

    def get_camera(self, camera_id: int):
        db = next(get_db())
        return get_camera(db, camera_id)
    
    def get_vision(self, camera_id: int, use_boxes: bool, use_heatmap: bool):
        self.update_visions()
        camera = self.get_camera(camera_id)
        if camera is None:
            return
        vision = self.visions[camera_id]
        vision.use_boxes = use_boxes
        vision.use_heatmap = use_heatmap

        frame_generator = vision.get_proceeded_cam_view()
        
        return frame_generator

inference = None

def get_inference() -> InferenceService:
    global inference
    if inference is None:
        inference = InferenceService()
    if inference.last_save_activities is None:
        inference.last_save_activities = time.time()
    elif int(time.time()) - inference.last_save_activities > 1 * 60:
        inference.save_activities()
        inference.last_save_activities = int(time.time())
    return inference