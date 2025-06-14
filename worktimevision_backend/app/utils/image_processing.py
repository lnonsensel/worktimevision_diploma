# app/utils/image_processing.py - Утилиты обработки изображений
import cv2
import numpy as np

def anonymize_face(image, x1, y1, x2, y2, blur_strength=15):
    """Размытие области лица"""
    face_roi = image[int(y1):int(y2), int(x1):int(x2)]
    
    # Применение размытия Гаусса
    blurred = cv2.GaussianBlur(face_roi, (blur_strength, blur_strength), 0)
    
    # Замена области в оригинальном изображении
    image[int(y1):int(y2), int(x1):int(x2)] = blurred
    return image