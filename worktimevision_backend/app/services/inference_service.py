# app/services/inference_service.py - Сервис ИИ-обработки
import cv2
import torch
import numpy as np
from app.utils.image_processing import anonymize_face
from app.utils.logger import setup_logger
from datetime import datetime
from ultralytics import YOLO


logger = setup_logger("inference")

class InferenceService:
    models = {}
    
    @classmethod
    def load_models(cls):
        """Загрузка предварительно обученных моделей"""
        # Загрузка моделей (в реальной системе пути к моделям из конфига)
        cls.models['detection'] = YOLO('yolo11n.pt')
        logger.info("Detection model loaded")
        
        # Здесь должна быть загрузка модели классификации состояний
        # cls.models['classification'] = torch.load('resnet50.pth')
        logger.info("Classification model loaded")
    
    @staticmethod
    def process_frame(frame, anonymize=True):
        """Обработка одного кадра"""
        if not InferenceService.models:
            raise RuntimeError("Models not loaded")
        
        # Детекция людей
        results = InferenceService.models['detection'](frame)
        detections = results.xyxy[0].cpu().numpy()
        
        processed_data = []
        for det in detections:
            x1, y1, x2, y2, conf, cls_id = det[:6]
            if int(cls_id) == 0:  # Класс 'person' в YOLO
                # Вырезаем область с человеком
                person_roi = frame[int(y1):int(y2), int(x1):int(x2)]
                
                # Классификация состояния (заглушка)
                state = "working"  # Реальная классификация здесь
                
                # Анонимизация при необходимости
                if anonymize:
                    frame = anonymize_face(frame, (int(x1), int(y1), int(x2), int(y2)))
                
                processed_data.append({
                    "timestamp": datetime.utcnow(),
                    "bbox": [x1, y1, x2, y2],
                    "state": state,
                    "confidence": float(conf)
                })
        
        return frame, processed_data