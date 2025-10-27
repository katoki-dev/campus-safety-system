"""
Configuration file for AI-Based Campus Safety and Surveillance System
"""
import os
from pathlib import Path

# Base paths
BASE_DIR = Path(__file__).parent
MODELS_DIR = BASE_DIR / "models"
LOGS_DIR = BASE_DIR / "logs"
VIDEOS_DIR = BASE_DIR / "videos"
OUTPUT_DIR = BASE_DIR / "output"

# Create necessary directories
for directory in [MODELS_DIR, LOGS_DIR, VIDEOS_DIR, OUTPUT_DIR]:
    directory.mkdir(exist_ok=True)

# YOLO Model Configuration
YOLO_MODEL = "yolov8n.pt"  # Using YOLOv8 nano for faster inference
CONFIDENCE_THRESHOLD = 0.5
IOU_THRESHOLD = 0.45
YOLO_IMG_SIZE = 640  # Inference image size
YOLO_DEVICE = "cpu"  # "cpu" or "cuda"; auto-detected if available
YOLO_VERBOSE = False  # Disable verbose logs for speed

# Camera Configuration
CAMERA_INDEX = 0  # Default camera (use IP for network cameras)
RESOLUTION = (640, 480)
FPS = 30

# Detection Configuration
DETECTION_CLASSES = {
    'person': 0,
    'weapon': 1,  # Will use custom model
}

# Fall Detection Configuration
FALL_THRESHOLD = 0.7  # Aspect ratio threshold for fall detection
FALL_FRAMES = 30  # Consecutive frames to confirm fall
MOTION_THRESHOLD = 1000  # Minimum motion for activity detection

# Crowd Monitoring Configuration
CROWD_LOW_THRESHOLD = 5
CROWD_MEDIUM_THRESHOLD = 15
CROWD_HIGH_THRESHOLD = 30
DISTANCE_THRESHOLD = 50  # Minimum pixel distance for social distancing

# Violence Detection Configuration
VIOLENCE_CONFIDENCE = 0.6
MOTION_INTENSITY_THRESHOLD = 2000

# Anomaly Detection Configuration
ANOMALY_SENSITIVITY = 0.7
TRAINING_SAMPLES = 100  # Frames to learn normal behavior

# Notification Configuration
ALERT_COOLDOWN = 30  # Seconds between alerts
AUTHORITY_EMAIL = "security@campus.edu"
AUTHORITY_PHONE = "+1234567890"

# Security Configuration
ENCRYPTION_KEY = os.getenv("ENCRYPTION_KEY", "change-this-key-in-production")
JWT_SECRET = os.getenv("JWT_SECRET", "change-this-secret-in-production")

# Database Configuration (if needed)
DATABASE_URL = "sqlite:///campus_safety.db"

# IoT Configuration
MQTT_BROKER = os.getenv("MQTT_BROKER", "localhost")
MQTT_PORT = 1883
MQTT_TOPIC = "campus/safety"

# Logging Configuration
LOG_LEVEL = "INFO"
LOG_FORMAT = "{time} | {level} | {message}"
LOG_ROTATION = "10 MB"
LOG_RETENTION = "7 days"
