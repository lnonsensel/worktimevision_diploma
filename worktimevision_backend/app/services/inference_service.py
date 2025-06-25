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
        self.update_visions()
        self.last_update_visions = None
        self.last_save_activities = None

    def save_activities(self):
        for camera_id, vision in self.visions.items():
            activities = vision.get_activities()
            db = next(get_db())
            activity_creates = []
            for activity in activities:
                start_time = activity.time_start
                end_time = activity.time_end
                label = activity.label
                zones_filepath = activity.boxes_filepath
                camera_id = camera_id
                activity_creates.append(ActivityCreate(
                    start_time=start_time,
                    end_time=end_time,
                    label=label,
                    zones_filepath=zones_filepath,
                    camera_id=camera_id
                ))

            for activity in activity_creates:
                create_activity(db, activity)

    def update_visions(self):
        if time.time() - self.last_update_visions < 4:
            return
        init_db = get_db()
        cameras = get_cameras(next(init_db))
        self.cameras = {camera.id:camera for camera in cameras}
        for camera in cameras:
            if self.visions.get(camera.id) is None:
                self.visions[camera.id] = WorkTimeVisionAI(camera.rtsp_url, use_boxes=False, use_heatmap=False)
            elif camera.rtsp_url != self.visions[camera.id].rtsp_url:
                self.visions[camera.id] = WorkTimeVisionAI(camera.rtsp_url, use_boxes=False, use_heatmap=False)
        visions_keys = list(self.visions.keys())
        for vision_key in visions_keys:
            if self.cameras.get(vision_key) is None:
                self.visions.pop(vision_key)

    def get_camera(self, camera_id: int):
        db = next(get_db())
        return get_camera(db, camera_id)
    
    def get_vision(self, camera_id: int, use_boxes: bool, use_heatmap: bool):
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