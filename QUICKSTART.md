# Quick Start Guide

## 🚀 Getting Started in 5 Minutes

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

**Note**: This will automatically download the YOLO model on first run.

### Step 2: Run the System

```bash
python campus_safety_system.py
```

### Step 3: Controls

- **Press 'q'**: Quit the application
- **Press 's'**: Save current frame with alerts

## 📹 Testing Without Camera

If you don't have a webcam, test with a video file:

1. Place your video in the `videos/` folder
2. Modify `campus_safety_system.py`:
   ```python
   system.start(source="videos/your_video.mp4")
   ```

## 🎯 What You'll See

- **Person Detection**: Yellow boxes around detected persons
- **Fall Detection**: Red boxes with "FALL ALERT" text
- **Crowd Density**: Shows density level and person count
- **Social Distancing**: Red lines between people too close
- **Violence Detection**: Red boxes for aggressive behavior
- **Anomaly Status**: Training progress or ready status

## ⚙️ Basic Configuration

Edit `config.py` to adjust:

- **Camera Index**: Change `CAMERA_INDEX = 0` to your camera (0, 1, 2...)
- **Resolution**: Modify `RESOLUTION = (640, 480)`
- **Detection Threshold**: Change `CONFIDENCE_THRESHOLD = 0.5`
- **Crowd Thresholds**: Adjust `CROWD_LOW_THRESHOLD`, `CROWD_MEDIUM_THRESHOLD`, etc.

## 🐛 Troubleshooting

### Issue: "Failed to open video source"
- Solution: Check camera permissions or change `CAMERA_INDEX`

### Issue: Slow performance
- Solution: Lower resolution in `config.py` or use smaller YOLO model

### Issue: Model download fails
- Solution: Manually download `yolov8n.pt` from Ultralytics and place in `models/` folder

## 💡 Tips

1. **First Run**: Anomaly detection needs ~100 frames to learn normal behavior
2. **Lighting**: Good lighting improves detection accuracy
3. **Camera Position**: Top-down or slightly angled views work best
4. **Multiple People**: System handles multiple people in the same frame

## 📚 Next Steps

- Read `README.md` for detailed documentation
- Explore `config.py` for advanced configuration
- Check `logs/` folder for system logs
- Review `output/` folder for saved alerts

## 🎓 Understanding the System

The system runs 7 detection modules in parallel:
1. YOLO person detection (base detector)
2. Fall detection (posture analysis)
3. Crowd monitoring (density + distancing)
4. Violence detection (motion intensity)
5. Anomaly detection (behavioral analysis)
6. Weapon detection (placeholder for custom model)
7. Full surveillance integration

All results are combined and displayed in real-time!
