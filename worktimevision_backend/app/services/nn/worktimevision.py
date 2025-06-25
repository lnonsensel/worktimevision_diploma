import torchvision.transforms as T
import torch
import cv2
import numpy as np
from app.services.nn.nn_open import get_model
from app.services.nn import config
from app.services.nn.rtsp_client import RTSPClient
import json
import albumentations as A
import time
import os
import re
import json
from dataclasses import dataclass, field
from app.db.database import get_db
from app.db.crud import create_activity
from app.schemas.schemas import ActivityCreate

@dataclass
class Activity:
    time_start: int
    time_end: int = None
    label: int = 0
    boxes: list = field(default_factory=list)
    boxes_filepath: str = ''

def sanitize_filename(filename):
    return re.sub(r'[^a-zA-Z0-9._-]', '_', filename)

class WorkTimeVisionAI:
    def __init__(self,
                 camera_rtsp: str,
                 camera_id :int,
                 employee_id: int = None,
                 score_min: float = 70.,
                 video_width: int = 1280,
                 video_height: int = 720,
                 skip_frames: int | None = 10,
                 use_heatmap: bool = False,
                 use_boxes: bool = False
                 ):
        self.labels_captions = config.labels_captions
        self.camera_id = camera_id
        self.employee_id = employee_id
        self.colors = config.colors
        self.model, self.device = get_model()
        self.rtsp_url = camera_rtsp
        self.rtsp_client = RTSPClient(camera_rtsp)
        self.score_min = score_min
        self.skip_frames = skip_frames
        self.vid_shape = (video_width, video_height)
        self.use_heatmap = use_heatmap
        self.use_boxes = use_boxes

        self.region_points: list[tuple[tuple[int, int], tuple[int, int]]] = []
        self.heatmap = np.zeros(self.vid_shape[::-1], dtype=np.float32)
        self.evals: dict[str, list] = {}
        self.heatmaps = {}

    def get_model_eval(self, frame: cv2.typing.MatLike):
        img_size = (720, 1280)
        transform = A.Compose([
                        A.Resize(img_size[0], img_size[1]),
                        A.LongestMaxSize(max_size=img_size[0], p=1),
                        A.PadIfNeeded(
                            min_height=img_size[0],
                            min_width=img_size[1],
                            border_mode=cv2.BORDER_CONSTANT,
                            p=1
                        ),
                        A.Normalize(
                            mean=[0.485, 0.456, 0.406],
                            std=[0.229, 0.224, 0.225]
                        ),
                        A.ToTensorV2(),
                    ])

        img_tensor = transform(image=frame)['image'].unsqueeze(0)
        responce = self.model(img_tensor.to(self.device))[0]
        labels: torch.Tensor = responce["labels"]
        boxes: torch.Tensor = responce["boxes"]
        scores: torch.Tensor = responce['scores']
        labels = [label.round().item() for label in labels]
        boxes = [list(map(int, box)) for box in boxes]
        scores = [round(score.item() * 100, 1) for score in scores]
        return boxes, labels, scores
    
    def draw_box(self, frame, box, label, score):
        cv2.putText(
            frame,
            f'{self.labels_captions.get(int(label))} | {score}',
            (box[0], box[1] - 15),
            0,
            1,
            color=self.colors[int(label)],
        )
        pt1 = (box[0], box[1])
        pt2 = (box[2], box[3])
        cv2.rectangle(
            frame,
            pt1,
            pt2,
            self.colors[int(label)],
            2,
        )
        return frame

    def draw_boxes(self, frame, boxes: list[list[int]], labels: list[int], scores: list[float]):
        drawed_cnter = 0
        for box, label, score in zip(boxes, labels, scores):
            if score > self.score_min:
                frame = self.draw_box(frame, box, label, score)
                drawed_cnter += 1
        if drawed_cnter == 0:
            cv2.putText(
                frame, self.labels_captions[0], (10, 50), 0, 1, color=self.colors[0]
            )
        return frame

    def calculate_heatmap(self, boxes: list[list[int]], labels: list[int], scores: list[float], labels_to_show=config.labels_captions.keys()):
        heatmap = np.zeros(self.vid_shape[::-1], dtype=np.float32)
        for box, label, score in zip(boxes, labels, scores):
            if score > self.score_min and label in labels_to_show:
                circle_rad = int(min(box[2] // 2, box[3] // 2) * 0.3)
                heatmap = cv2.circle(heatmap, ((box[0] + box[2]) // 2, (box[1] + box[3]) // 2), circle_rad, 10, -1)
                heatmap = cv2.GaussianBlur(heatmap, (141, 141), 0)
                self.heatmap += heatmap
        self.heatmap[self.heatmap > 255] = 255
        
    def draw_heatmap(self, frame: cv2.typing.MatLike):
        colored_map = cv2.applyColorMap(self.heatmap.astype(np.uint8), cv2.COLORMAP_JET)
        frame = cv2.addWeighted(frame, 1, colored_map, 0.6, 0)
        return frame
    
    def save_boxes(self, activity: Activity):
        boxes = {'boxes': activity.boxes}
        # Гарантируем, что директория существует
        save_dir = os.path.dirname(activity.boxes_filepath)
        os.makedirs(save_dir, exist_ok=True)
        filename = os.path.basename(activity.boxes_filepath)
        filename = sanitize_filename(filename)
        filepath = os.path.join(save_dir, filename)
        with open(filepath, 'w') as f:
            json.dump(boxes, f)
        activity.boxes = []
        activity.boxes_filepath = filepath
        return activity.boxes_filepath

    def get_activities(self):
        activities: list[Activity] = []
        cur_activity = None
        change_activity_rate = 0
        for timest, data  in self.evals.items():
            data = [(box, label, score) for box, label, score in zip(*data) if score > self.score_min]
            mean_label = round(np.mean([i for _,i,_ in data])) if len(data) != 0 else 0
            boxes = [i for i,_,_ in data]
            if cur_activity is None:
                cur_activity = Activity(time_start=timest, label=mean_label, boxes=boxes)
            else:
                if cur_activity.label == mean_label:
                    if mean_label != 0:
                        cur_activity.boxes.extend(data[0])
                    change_activity_rate = 0
                elif change_activity_rate >= 10:
                    cur_activity.time_end = timest
                    cur_activity.boxes_filepath = f'{config.SAVES_PATH}/{cur_activity.time_start}-{cur_activity.time_end}-{sanitize_filename(self.rtsp_url)}.json'
                    self.save_boxes(cur_activity)
                    activities.append(cur_activity)
                    cur_activity = None
                else:
                    change_activity_rate += 1
        if cur_activity is not None:
            cur_activity.time_end=timest
            activities.append(cur_activity)
        self.evals = {}
        self.heatmaps = {}
        return activities

    def save_activities(self):
        activities = self.get_activities()
        db = next(get_db())
        activity_creates = []
        for activity in activities:
            start_time = activity.time_start
            end_time = activity.time_end
            label = activity.label
            zones_filepath = activity.boxes_filepath
            camera_id = self.camera_id
            employee_id = self.employee_id
            activity_creates.append(ActivityCreate(
                start_time=start_time,
                end_time=end_time,
                label=label,
                zones_filepath=zones_filepath,
                camera_id=camera_id,
                employee_id=employee_id
            ))

        for activity in activity_creates:
            create_activity(db, activity)

    def proceed_frame(self, frame) -> cv2.typing.MatLike:
        boxes, labels, scores = self.get_model_eval(frame)
        cur_time = int(time.time())
        self.evals[cur_time] = [boxes, labels, scores]
        # self.heatmaps[cur_time] = self.heatmap.copy()
        self.calculate_heatmap(boxes, labels, scores)
        if self.use_heatmap:
            frame = self.draw_heatmap(frame)
        if self.use_boxes:
            frame = self.draw_boxes(frame, boxes, labels, scores)
        return frame
    
    def get_proceeded_cam_view(self):
        target_fps = 15
        frame_interval = 1.0 / target_fps
        boundary = "frame"
        
        while True:
            start_time = time.time()
            
            try:
                frame = self.rtsp_client.get_latest_frame()
            except Exception as e:
                print(f"Ошибка получения кадра: {e}")
                frame = None
                
            if frame is None:
                frame = np.zeros((*self.vid_shape, 3), dtype=np.uint8)
                frame = cv2.putText(frame, config.error_msg, (100, 100), 
                                cv2.FONT_HERSHEY_COMPLEX, 1, (0,0,255))
            else:
                frame = self.proceed_frame(frame)                                                
                self.save_activities()

            _, buffer = cv2.imencode('.jpg', frame, 
                                    [int(cv2.IMWRITE_JPEG_QUALITY), 80])
            jpeg_data = buffer.tobytes()
            
            part = (
                b"--" + boundary.encode() + b"\r\n" +
                b"Content-Type: image/jpeg\r\n" +
                b"Content-Length: " + str(len(jpeg_data)).encode() + b"\r\n\r\n" +
                jpeg_data + b"\r\n"
            )
            
            yield part
            
            elapsed = time.time() - start_time
            if elapsed < frame_interval:
                time.sleep(frame_interval - elapsed)