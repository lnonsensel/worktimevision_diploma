import cv2
import typing as tp
import threading
from collections import deque
import time

class RTSPClient:
    def __init__(self, url, buffer_size=5):
        try:
            self.cap = cv2.VideoCapture(url, cv2.CAP_FFMPEG)
        except:
            self.cap = None

        self.buffer = deque(maxlen=buffer_size)
        self.lock = threading.Lock()
        self.running = True
        
        self.thread = threading.Thread(target=self.update_frame)
        self.thread.daemon = True
        self.thread.start()
    
    def update_frame(self):
        while self.running:
            ret = None
            if self.cap is not None:
                ret, frame = self.cap.read()
            if ret:
                with self.lock:
                    self.buffer.append(frame)
    
    def get_latest_frame(self):
        with self.lock:
            return self.buffer[-1] if self.buffer else None
    
    def stop(self):
        self.running = False
        self.thread.join()
        if self.cap is not None:
            self.cap.release()
