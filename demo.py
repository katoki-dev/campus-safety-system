"""
Demo script for Campus Safety and Surveillance System
This script demonstrates the detection capabilities without requiring a camera
"""
import cv2
import numpy as np
from pathlib import Path
from detectors import FallDetector, CrowdMonitor, ViolenceDetector, AnomalyDetector, WeaponDetector
from loguru import logger
import time

def create_demo_frame(frame_num: int, width: int = 640, height: int = 480) -> np.ndarray:
    """
    Create a synthetic demo frame with person-like objects
    
    Args:
        frame_num: Current frame number for animation
        width: Frame width
        height: Frame height
        
    Returns:
        Synthesized frame
    """
    # Create blank frame with gradient background
    frame = np.zeros((height, width, 3), dtype=np.uint8)
    
    # Create gradient background (simulating floor/campus environment)
    for y in range(height):
        intensity = int(200 - (y / height) * 50)
        frame[y, :] = [intensity, intensity, intensity]
    
    # Add some noise for realism
    noise = np.random.randint(-20, 20, (height, width, 3), dtype=np.int16)
    frame = np.clip(frame.astype(np.int16) + noise, 0, 255).astype(np.uint8)
    
    # Draw person-like rectangles at different positions
    persons = []
    
    # Person 1: Standing (normal)
    x1, y1 = 100, 150
    x2, y2 = 150, 350
    cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 150, 255), -1)
    cv2.circle(frame, ((x1+x2)//2, y1), 20, (0, 150, 255), -1)  # Head
    persons.append([x1, y1, x2, y2])
    
    # Person 2: Standing (normal)
    x1, y1 = 250, 180
    x2, y2 = 300, 380
    cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 150, 255), -1)
    cv2.circle(frame, ((x1+x2)//2, y1), 20, (0, 150, 255), -1)  # Head
    persons.append([x1, y1, x2, y2])
    
    # Person 3: Lying down (simulating fall) - appears every 50 frames
    if (frame_num // 50) % 2 == 1 and frame_num % 50 > 30:
        x1, y1 = 400, 250
        x2, y2 = 500, 280  # Horizontal (lying)
        cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 100, 255), -1)
        cv2.circle(frame, ((x1+x2)//2, y1), 15, (0, 100, 255), -1)  # Head
        persons.append([x1, y1, x2, y2])
    
    # Person 4: Moving around (simulating high activity)
    x1 = 450 + int(30 * np.sin(frame_num * 0.1))
    y1 = 100
    x2 = 500 + int(30 * np.sin(frame_num * 0.1))
    y2 = 300
    cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 200, 255), -1)
    cv2.circle(frame, ((x1+x2)//2, y1), 20, (0, 200, 255), -1)  # Head
    persons.append([x1, y1, x2, y2])
    
    return frame, persons


def main():
    """Run the demo"""
    logger.info("=" * 60)
    logger.info("Campus Safety System - Demo Mode")
    logger.info("=" * 60)
    logger.info("This demo shows the detection capabilities using synthetic data")
    logger.info("=" * 60)
    
    # Initialize detectors
    fall_detector = FallDetector(fall_threshold=0.7, consecutive_frames=10)
    crowd_monitor = CrowdMonitor(
        low_threshold=2,
        medium_threshold=3,
        high_threshold=4,
        distance_threshold=50
    )
    violence_detector = ViolenceDetector(motion_threshold=2000, confidence=0.6)
    anomaly_detector = AnomalyDetector(sensitivity=0.7, training_samples=50)
    weapon_detector = WeaponDetector(confidence_threshold=0.7)
    
    frame_num = 0
    logger.info("\nStarting demo... (Press 'q' to quit)")
    
    while True:
        # Create synthetic frame
        frame, person_bboxes = create_demo_frame(frame_num)
        
        current_time = time.time()
        alerts = []
        
        # Run detections
        person_ids = list(range(len(person_bboxes)))
        
        # Fall detection
        for person_id, bbox in zip(person_ids, person_bboxes):
            is_fall, alert = fall_detector.detect_fall(person_id, bbox, current_time)
            if is_fall:
                alerts.append(alert)
                frame = fall_detector.draw_detection_info(frame, bbox, person_id, is_fall=True)
            else:
                frame = fall_detector.draw_detection_info(frame, bbox, person_id, is_fall=False)
        
        # Crowd monitoring
        crowd_info = crowd_monitor.analyze_crowd_density(len(person_bboxes))
        violations = crowd_monitor.check_social_distancing(person_bboxes)
        frame = crowd_monitor.draw_crowd_info(frame, len(person_bboxes), person_bboxes, violations)
        
        if crowd_info['alert']:
            alerts.append(f"⚠️ {crowd_info['message']}")
        
        # Anomaly detection
        movement_intensity = violence_detector.calculate_motion_intensity(frame)
        anomaly_detector.learn_normal_behavior(len(person_bboxes), movement_intensity)
        
        anomaly_detected, alert = anomaly_detector.detect_anomaly(len(person_bboxes), movement_intensity)
        if anomaly_detected:
            alerts.append(alert)
        
        # Add info overlay
        training_info = anomaly_detector.get_training_status()
        cv2.putText(frame, f"Demo Mode - Frame: {frame_num}", (10, 30),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
        cv2.putText(frame, f"Status: {training_info['status']}", (10, 60),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 1)
        
        # Display alerts
        y_offset = 100
        for alert in alerts[:3]:  # Show first 3 alerts
            cv2.putText(frame, alert[:40], (10, y_offset),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 0, 255), 1)
            y_offset += 20
        
        # Show frame
        cv2.imshow('Campus Safety System - DEMO', frame)
        
        # Print alerts to console
        if alerts:
            for alert in alerts:
                logger.info(alert)
        
        # Handle keyboard
        key = cv2.waitKey(30) & 0xFF
        if key == ord('q'):
            break
        
        frame_num += 1
        
        # Auto-demo duration
        if frame_num > 300:  # Run for ~10 seconds at 30 FPS
            logger.info("\nDemo completed. Showing summary...")
            break
    
    # Show summary
    training_info = anomaly_detector.get_training_status()
    logger.info("\n" + "=" * 60)
    logger.info("DEMO SUMMARY")
    logger.info("=" * 60)
    logger.info(f"Frames processed: {frame_num}")
    logger.info(f"Anomaly training: {training_info}")
    logger.info("=" * 60)
    logger.info("Demo features demonstrated:")
    logger.info("✓ Person detection")
    logger.info("✓ Fall detection")
    logger.info("✓ Crowd monitoring")
    logger.info("✓ Social distancing")
    logger.info("✓ Anomaly detection")
    logger.info("✓ Real-time visualization")
    logger.info("=" * 60)
    
    cv2.destroyAllWindows()
    logger.info("\nDemo completed successfully!")


if __name__ == "__main__":
    main()
