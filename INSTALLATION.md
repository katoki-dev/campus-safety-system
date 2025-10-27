# Campus Safety System - Installation Guide

This guide will help you install and set up the Campus Safety System on your machine.

## 📋 Prerequisites

### System Requirements

- **Operating System**: Windows 10/11, macOS 10.14+, or Linux Ubuntu 18.04+
- **Python**: Version 3.8 or higher
- **RAM**: 4GB minimum, 8GB recommended
- **Storage**: 2GB free space
- **Camera**: USB webcam or IP camera (optional for demo mode)

### Hardware Requirements

- **CPU**: Dual-core 2.0GHz minimum, Quad-core 3.0GHz recommended
- **GPU**: CUDA-capable GPU optional but recommended for faster AI processing
- **Network**: Stable internet connection for initial model download

## 🚀 Installation Methods

### Method 1: Quick Install (Recommended)

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/campus-safety-system.git
cd campus-safety-system
```

2. **Create virtual environment**
```bash
python -m venv venv
```

3. **Activate virtual environment**
```bash
# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

4. **Install dependencies**
```bash
pip install -r requirements.txt
```

5. **Run the system**
```bash
python launch_ui.py
```

### Method 2: Manual Installation

1. **Download Python dependencies**
```bash
pip install opencv-python ultralytics numpy torch torchvision pillow customtkinter psutil loguru pydantic fastapi uvicorn python-multipart websockets python-dotenv paho-mqtt scipy scikit-learn matplotlib requests
```

2. **Download YOLO model**
The system will automatically download `yolov8n.pt` on first run, or you can download it manually:
```bash
wget https://github.com/ultralytics/assets/releases/download/v0.0.0/yolov8n.pt
mv yolov8n.pt models/
```

3. **Run the system**
```bash
python campus_safety_system.py
```

### Method 3: Docker Installation (Coming Soon)

```bash
# Build Docker image
docker build -t campus-safety-system .

# Run container
docker run -it --rm -p 8000:8000 campus-safety-system
```

## 🔧 Configuration

### Basic Configuration

Edit `config.py` to customize:

```python
# Camera settings
CAMERA_INDEX = 0  # Change to your camera index
RESOLUTION = (640, 480)  # Adjust resolution
FPS = 30  # Adjust frame rate

# Detection settings
CONFIDENCE_THRESHOLD = 0.5  # YOLO confidence
FALL_THRESHOLD = 0.7  # Fall detection sensitivity
CROWD_LOW_THRESHOLD = 5  # Crowd density thresholds
```

### Advanced Configuration

```python
# Performance settings
YOLO_IMG_SIZE = 640  # Inference image size
YOLO_DEVICE = "cpu"  # "cpu" or "cuda"
YOLO_VERBOSE = False  # Disable verbose logs

# Alert settings
ALERT_COOLDOWN = 30  # Seconds between alerts
AUTHORITY_EMAIL = "security@campus.edu"
AUTHORITY_PHONE = "+1234567890"
```

## 🎮 Usage Options

### 1. Modern UI Interface
```bash
python launch_ui.py
```
- Futuristic dark theme
- Multiple camera support
- Real-time monitoring
- System controls

### 2. Basic System
```bash
python campus_safety_system.py
```
- Command-line interface
- Single camera support
- Basic detection features

### 3. Demo Mode
```bash
python demo.py
```
- No camera required
- Synthetic data testing
- All features demonstration

## 🔍 Troubleshooting

### Common Issues

#### Camera Not Detected
```bash
# Check available cameras
python -c "import cv2; print([i for i in range(10) if cv2.VideoCapture(i).isOpened()])"

# Try different camera indices
python campus_safety_system.py  # Uses camera 0
```

#### Permission Errors
```bash
# On Linux/Mac, you might need to add user to video group
sudo usermod -a -G video $USER

# On Windows, run as administrator if needed
```

#### High CPU Usage
- Reduce resolution in `config.py`
- Lower FPS setting
- Use smaller YOLO model
- Disable unnecessary detection modules

#### Memory Issues
- Close other applications
- Reduce number of cameras
- Lower video quality settings
- Increase system RAM

### Performance Optimization

#### For Better Performance
1. **Use GPU acceleration** (if available):
```python
YOLO_DEVICE = "cuda"  # In config.py
```

2. **Optimize camera settings**:
```python
RESOLUTION = (320, 240)  # Lower resolution
FPS = 15  # Lower frame rate
```

3. **Disable verbose logging**:
```python
YOLO_VERBOSE = False
LOG_LEVEL = "WARNING"
```

#### For Multiple Cameras
1. **Use USB 3.0 cameras**
2. **Distribute cameras across different USB controllers**
3. **Use lower resolution for multiple feeds**
4. **Consider using IP cameras for better performance**

## 📊 System Monitoring

### Check System Resources
```bash
# Monitor CPU and memory usage
python -c "import psutil; print(f'CPU: {psutil.cpu_percent()}%, RAM: {psutil.virtual_memory().percent}%')"
```

### View Logs
```bash
# Check system logs
tail -f logs/campus_safety_*.log
```

### Test Detection Modules
```bash
# Test individual detectors
python -c "from detectors.fall_detector import FallDetector; print('Fall detector OK')"
python -c "from detectors.crowd_monitor import CrowdMonitor; print('Crowd monitor OK')"
```

## 🔒 Security Considerations

### Privacy Settings
- All processing happens locally
- No data sent to external servers
- Configure encryption keys in `config.py`
- Set up proper access controls

### Network Security
- Use secure connections for IP cameras
- Configure firewall rules
- Use VPN for remote access
- Regular security updates

## 📱 Mobile Access (Future)

The system is designed to support mobile applications for:
- Remote monitoring
- Alert notifications
- System control
- Analytics viewing

## 🆘 Getting Help

### Support Channels
- 📧 **Email**: support@campus-safety-system.com
- 🐛 **Issues**: [GitHub Issues](https://github.com/yourusername/campus-safety-system/issues)
- 💬 **Discussions**: [GitHub Discussions](https://github.com/yourusername/campus-safety-system/discussions)
- 📖 **Documentation**: [Wiki](https://github.com/yourusername/campus-safety-system/wiki)

### Community
- Join our Discord server
- Follow us on Twitter
- Subscribe to our newsletter

## 🔄 Updates

### Check for Updates
```bash
git pull origin main
pip install -r requirements.txt --upgrade
```

### Version Information
```bash
python -c "import sys; print(f'Python: {sys.version}')"
python -c "import cv2; print(f'OpenCV: {cv2.__version__}')"
python -c "import ultralytics; print(f'Ultralytics: {ultralytics.__version__}')"
```

---

**Need more help?** Check out our [FAQ](FAQ.md) or [contact support](mailto:support@campus-safety-system.com).
