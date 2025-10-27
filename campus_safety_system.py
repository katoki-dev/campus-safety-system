"""
AI-Based Campus Safety and Surveillance System
Main system integration
"""
import cv2
import numpy as np
from pathlib import Path
from loguru import logger
from typing import List, Dict, Optional
import time
from datetime import datetime

# Import detectors
from detectors.fall_detector import FallDetector
from detectors.crowd_monitor import CrowdMonitor
from detectors.violence_detector import ViolenceDetector
from detectors.anomaly_detector import AnomalyDetector
from detectors.weapon_detector import WeaponDetector

# Import YOLO
from ultralytics import YOLO
from config import *


class CampusSafetySystem:
    """Main Campus Safety and Surveillance System"""
    
    def __init__(self):
        """Initialize the system"""
        logger.info("Initializing Campus Safety System...")
        
        # Initialize YOLO model
        self.yolo_model = YOLO(YOLO_MODEL)
        logger.info(f"✅ YOLO Model loaded: {YOLO_MODEL}")
        
        # Initialize detectors
        self.fall_detector = FallDetector(
            fall_threshold=0.7,
            consecutive_frames=30
        )
        
        self.crowd_monitor = CrowdMonitor(
            low_threshold=5,
            medium_threshold=15,
            high_threshold=30,
            distance_threshold=50
        )
        
        self.violence_detector = ViolenceDetector(
            motion_threshold=2000,
            confidence=0.6
        )
        
        self.anomaly_detector = AnomalyDetector(
            sensitivity=0.7,
            training_samples=100
        )
        
        self.weapon_detector = WeaponDetector(
            confidence_threshold=0.7
        )
        
        # Video capture
        self.cap = None
        self.is_running = False
        
        # Statistics
        self.frame_count = 0
        self.detection_history = []
        
        logger.info("✅ System initialized successfully")
    
    def start(self, source: str = None):
        """
        Start the surveillance system
        
        Args:
            source: Video source (0 for camera, path for video file, or IP for network)
        """
        if source is None:
            source = CAMERA_INDEX
        
        logger.info(f"Starting video capture from source: {source}")
        self.cap = cv2.VideoCapture(source)
        
        if not self.cap.isOpened():
            logger.error(f"❌ Failed to open video source: {source}")
            return
        
        # Set resolution
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, RESOLUTION[0])
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, RESOLUTION[1])
        
        self.is_running = True
        logger.info("✅ Surveillance system started")
        
        # Main loop
        self._run()
    
    def _run(self):
        """Main processing loop"""
        try:
            while self.is_running:
                ret, frame = self.cap.read()
                
                if not ret:
                    logger.warning("Failed to read frame")
                    break
                
                # Process frame
                processed_frame, alerts = self._process_frame(frame)
                
                # Display frame
                cv2.imshow('Campus Safety System', processed_frame)
                
                # Handle keyboard input
                key = cv2.waitKey(1) & 0xFF
                if key == ord('q'):
                    logger.info("Stopping surveillance system...")
                    break
                elif key == ord('s'):
                    self._save_frame(processed_frame, alerts)
                
                self.frame_count += 1
                
        except KeyboardInterrupt:
            logger.info("System stopped by user")
        finally:
            self.stop()
    
    def _process_frame(self, frame: np.ndarray) -> tuple:
        """
        Process a single frame
        
        Args:
            frame: Input frame
            
        Returns:
            Tuple of (processed_frame, alerts)
        """
        current_time = time.time()
        alerts = []
        
        # Run YOLO detection (optimized)
        results = self.yolo_model(
            frame,
            conf=CONFIDENCE_THRESHOLD,
            iou=IOU_THRESHOLD,
            imgsz=YOLO_IMG_SIZE if 'YOLO_IMG_SIZE' in globals() else 640,
            verbose=YOLO_VERBOSE if 'YOLO_VERBOSE' in globals() else False
        )
        
        # Extract person detections
        person_bboxes = []
        person_ids = []
        
        for result in results:
            boxes = result.boxes
            for i, box in enumerate(boxes):
                # Filter person class only to reduce overhead
                if int(box.cls[0]) == DETECTION_CLASSES['person']:
                    # Get bounding box coordinates
                    x1, y1, x2, y2 = box.xyxy[0].cpu().numpy()
                    person_bboxes.append([x1, y1, x2, y2])
                    person_ids.append(i)
        
        # Fall detection
        for person_id, bbox in zip(person_ids, person_bboxes):
            is_fall, alert = self.fall_detector.detect_fall(person_id, bbox, current_time)
            if is_fall:
                alerts.append(alert)
                frame = self.fall_detector.draw_detection_info(frame, bbox, person_id, is_fall=True)
            else:
                frame = self.fall_detector.draw_detection_info(frame, bbox, person_id, is_fall=False)
        
        # Crowd monitoring
        crowd_info = self.crowd_monitor.analyze_crowd_density(len(person_bboxes))
        violations = self.crowd_monitor.check_social_distancing(person_bboxes)
        frame = self.crowd_monitor.draw_crowd_info(frame, len(person_bboxes), person_bboxes, violations)
        
        if crowd_info['alert']:
            alerts.append(f"⚠️ {crowd_info['message']}")
        
        if violations:
            alerts.append(f"⚠️ Social Distancing Violation: {len(violations)} pairs too close")
        
        # Violence detection
        if person_bboxes:
            violence_detected, alert = self.violence_detector.detect_violence(frame, person_bboxes)
            if violence_detected:
                alerts.append(alert)
                # Get violent persons
                violent_persons = list(range(len(person_bboxes)))  # Simplified
                frame = self.violence_detector.draw_violence_info(frame, person_bboxes, violent_persons)
        
        # Anomaly detection
        movement_intensity = self.violence_detector.calculate_motion_intensity(frame)
        self.anomaly_detector.learn_normal_behavior(len(person_bboxes), movement_intensity)
        
        anomaly_detected, alert = self.anomaly_detector.detect_anomaly(
            len(person_bboxes), movement_intensity
        )
        if anomaly_detected:
            alerts.append(alert)
        
        # Weapon detection
        weapons, alert = self.weapon_detector.detect_weapons(person_bboxes, frame)
        if weapons:
            alerts.append(alert)
            frame = self.weapon_detector.draw_weapon_info(frame, weapons)
        
        # Add system info overlay
        frame = self._draw_system_info(frame)
        
        return frame, alerts
    
    def _draw_system_info(self, frame: np.ndarray) -> np.ndarray:
        """Draw system information overlay"""
        # Training status
        training_info = self.anomaly_detector.get_training_status()
        status_text = f"Status: {training_info['status']}"
        
        # Draw info
        cv2.putText(frame, status_text, (10, frame.shape[0] - 40),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 1)
        
        # Timestamp
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        cv2.putText(frame, timestamp, (10, frame.shape[0] - 20),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 1)
        
        # Instructions
        cv2.putText(frame, "Press 'q' to quit, 's' to save frame", (10, frame.shape[0] - 5),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.4, (100, 100, 100), 1)
        
        return frame
    
    def _save_frame(self, frame: np.ndarray, alerts: List[str]):
        """Save current frame with timestamp"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = OUTPUT_DIR / f"alert_{timestamp}.jpg"
        cv2.imwrite(str(filename), frame)
        logger.info(f"💾 Saved frame: {filename}")
        
        # Save alert log
        if alerts:
            log_file = OUTPUT_DIR / f"alerts_{timestamp}.txt"
            with open(log_file, 'w') as f:
                f.write(f"Alert logged at {timestamp}\n")
                for alert in alerts:
                    f.write(f"{alert}\n")
            logger.info(f"💾 Saved alert log: {log_file}")
    
    def stop(self):
        """Stop the surveillance system"""
        self.is_running = False
        
        if self.cap is not None:
            self.cap.release()
        
        cv2.destroyAllWindows()
        logger.info("✅ System stopped")
    
    def get_statistics(self) -> Dict:
        """Get system statistics"""
        return {
            'frames_processed': self.frame_count,
            'detection_history': self.detection_history
        }


def main():
    """Main entry point"""
    # Configure logging
    logger.add(
        LOGS_DIR / "campus_safety_{time}.log",
        rotation=LOG_ROTATION,
        retention=LOG_RETENTION,
        level=LOG_LEVEL,
        format=LOG_FORMAT
    )
    
    logger.info("=" * 50)
    logger.info("Campus Safety and Surveillance System")
    logger.info("=" * 50)
    
    # Create and start system
    system = CampusSafetySystem()
    
    try:
        # Start with default camera (or specify source)
        system.start(source=0)  # Change to video file path or camera index
    except Exception as e:
        logger.error(f"❌ Error: {e}")
    finally:
        logger.info("System shutdown complete")


if __name__ == "__main__":
    main()
