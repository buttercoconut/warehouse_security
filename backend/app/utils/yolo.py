# YOLOv8 inference utility
# Requires ultralytics package

from ultralytics import YOLO
import cv2
import numpy as np

class YOLODetector:
    def __init__(self, model_path: str = "yolov8n.pt"):
        self.model = YOLO(model_path)

    def detect(self, frame: np.ndarray):
        """Detect objects in a frame.
        Returns list of detections with class, confidence, and bbox.
        """
        results = self.model(frame)
        detections = []
        for r in results:
            for box in r.boxes:
                cls = int(box.cls[0])
                conf = float(box.conf[0])
                xyxy = box.xyxy[0].cpu().numpy().tolist()
                detections.append({"class": cls, "confidence": conf, "bbox": xyxy})
        return detections

    def draw_detections(self, frame: np.ndarray, detections):
        for det in detections:
            x1, y1, x2, y2 = map(int, det["bbox"])
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
            cv2.putText(frame, f"{det['class']} {det['confidence']:.2f}",
                        (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
        return frame
