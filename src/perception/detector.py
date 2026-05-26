import cv2
import torch
import numpy as np
from ultralytics import YOLO
import supervision as sv
from loguru import logger

class TargetDetector:
    def __init__(self, model_path="yolov8n.pt", conf=0.5, iou=0.45):
        logger.info(f"Initializing YOLOv8 detector with model: {model_path}")
        self.model = YOLO(model_path)
        self.tracker = sv.ByteTrack()
        self.conf = conf
        self.iou = iou
        
        # Bounding box annotator for visualization
        self.box_annotator = sv.BoxAnnotator()
        self.label_annotator = sv.LabelAnnotator()

    def process_frame(self, frame):
        """
        Detect and track objects in a single frame.
        Returns:
            detections (sv.Detections): ByteTrack filtered detections.
            annotated_frame (np.ndarray): Frame with visual overlays.
        """
        results = self.model(frame, conf=self.conf, iou=self.iou, verbose=False)[0]
        
        # Convert to supervision detections
        detections = sv.Detections.from_ultralytics(results)
        
        # Update tracker
        detections = self.tracker.update_with_detections(detections)
        
        # Annotate frame
        labels = [
            f"#{track_id} {results.names[class_id]} {confidence:.2f}"
            for confidence, class_id, track_id 
            in zip(detections.confidence, detections.class_id, detections.tracker_id)
        ]
        
        annotated_frame = self.box_annotator.annotate(scene=frame.copy(), detections=detections)
        annotated_frame = self.label_annotator.annotate(scene=annotated_frame, detections=detections, labels=labels)
        
        return detections, annotated_frame

    def get_target_offset(self, detections, target_id=None, frame_shape=(640, 480)):
        """
        Calculate the center offset of the target from the center of the frame.
        """
        if len(detections) == 0:
            return None

        # Pick the target: either by ID or the largest bounding box
        if target_id is not None and target_id in detections.tracker_id:
            idx = np.where(detections.tracker_id == target_id)[0][0]
        else:
            # Default to the largest box (usually the closest target)
            areas = (detections.xyxy[:, 2] - detections.xyxy[:, 0]) * (detections.xyxy[:, 3] - detections.xyxy[:, 1])
            idx = np.argmax(areas)

        bbox = detections.xyxy[idx]
        target_center_x = (bbox[0] + bbox[2]) / 2
        target_center_y = (bbox[1] + bbox[3]) / 2
        
        frame_center_x = frame_shape[1] / 2
        frame_center_y = frame_shape[0] / 2
        
        offset_x = (target_center_x - frame_center_x) / frame_center_x  # Normalized [-1, 1]
        offset_y = (target_center_y - frame_center_y) / frame_center_y  # Normalized [-1, 1]
        
        # Estimate distance factor based on bounding box height relative to frame height
        bbox_height = bbox[3] - bbox[1]
        height_ratio = bbox_height / frame_shape[0]
        
        return {
            "offset_x": offset_x,
            "offset_y": offset_y,
            "height_ratio": height_ratio,
            "tracker_id": detections.tracker_id[idx]
        }

if __name__ == "__main__":
    # Test script for detector
    cap = cv2.VideoCapture(0)
    detector = TargetDetector()
    
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break
            
        detections, annotated = detector.process_frame(frame)
        offset_info = detector.get_target_offset(detections, frame_shape=frame.shape)
        
        if offset_info:
            cv2.putText(annotated, f"Offset X: {offset_info['offset_x']:.2f}", (20, 40), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        
        cv2.imshow("AeroTracker Perception Test", annotated)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
            
    cap.release()
    cv2.destroyAllWindows()
