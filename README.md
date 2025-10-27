# AI-Based Campus Safety and Surveillance System

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![OpenCV](https://img.shields.io/badge/OpenCV-4.8+-green.svg)](https://opencv.org)
[![YOLO](https://img.shields.io/badge/YOLO-v8-orange.svg)](https://ultralytics.com)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A comprehensive AI-powered campus safety and surveillance system using computer vision, YOLO object detection, and deep learning techniques. The system automatically detects emergencies, monitors crowd density, detects anomalies, and alerts authorities in real-time.

## 🎯 Features

### Core Capabilities

- **🔍 Real-time Video Processing**: Multi-camera support with high-performance frame processing
- **🚨 Emergency Detection**: Automatic fall detection using posture analysis
- **👥 Crowd Monitoring**: Real-time density analysis and social distancing violation detection
- **⚠️ Anomaly Detection**: Behavioral anomaly identification with learned normal patterns
- **🥊 Violence Detection**: Motion intensity-based aggressive behavior identification
- **🔫 Weapon Detection**: Framework for weapon detection (requires custom training)
- **🖥️ Modern UI**: Futuristic, minimalist interface with multiple camera feeds

### Detection Modules

1. **Fall Detection**: Aspect ratio-based posture analysis
2. **Crowd Monitoring**: Density classification and social distancing
3. **Violence Detection**: Motion intensity thresholding
4. **Anomaly Detection**: Statistical deviation analysis
5. **Weapon Detection**: Placeholder for custom-trained models

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- Webcam or IP camera
- CUDA-capable GPU (optional, for faster inference)

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/campus-safety-system.git
cd campus-safety-system
```

2. **Create virtual environment** (recommended)
```bash
python -m venv venv
venv\Scripts\activate  # On Windows
# or
source venv/bin/activate  # On Linux/Mac
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Run the system**
```bash
# Launch with modern UI
python launch_ui.py

# Or run basic system
python campus_safety_system.py

# Or test with demo
python demo.py
```

## 🖥️ User Interface

The system includes a modern, futuristic UI with:

- **Multiple Camera Support**: Add/remove cameras dynamically
- **Real-time Monitoring**: Live feeds with AI overlays
- **System Controls**: Master switch, emergency stop, detection toggles
- **Performance Monitoring**: CPU, memory, and FPS tracking
- **Alert Management**: Comprehensive logging and alert display
- **Settings Export/Import**: Save and load configurations

### UI Features

- 🎨 **Dark Theme**: Modern, minimalist design
- 📱 **Responsive Layout**: Adapts to different screen sizes
- ⚡ **Resource Optimized**: Low CPU usage with efficient processing
- 🔧 **Easy Configuration**: Intuitive controls and settings
- 📊 **Analytics Dashboard**: Real-time system metrics

## 📁 Project Structure

```
campus-safety-system/
├── 📄 campus_safety_system.py    # Main system integration
├── ⚙️ config.py                   # Configuration settings
├── 🎮 ui_enhanced.py             # Advanced UI interface
├── 🎮 ui_main.py                 # Basic UI interface
├── 🚀 launch_ui.py               # Smart UI launcher
├── 🧪 demo.py                    # Demo mode
├── 📋 requirements.txt           # Python dependencies
├── 📖 README.md                  # This file
├── 📚 docs/                      # Documentation
├── 🔍 detectors/                 # Detection modules
│   ├── __init__.py
│   ├── fall_detector.py         # Fall detection
│   ├── crowd_monitor.py         # Crowd monitoring
│   ├── violence_detector.py     # Violence detection
│   ├── anomaly_detector.py      # Anomaly detection
│   └── weapon_detector.py       # Weapon detection
├── 🤖 models/                    # AI model files
├── 📝 logs/                      # System logs
├── 🎬 videos/                    # Input videos
└── 💾 output/                    # Output files
```

## 🔧 Configuration

Edit `config.py` to customize:

- **Camera Settings**: Index, resolution, FPS
- **Detection Thresholds**: Confidence, IOU thresholds
- **Alert Settings**: Cooldowns, notification methods
- **Performance**: Quality settings, resource limits
- **Security**: Encryption keys, JWT secrets

## 📊 Performance

- **Processing Speed**: ~30 FPS (640x480) on CPU
- **Accuracy**: High on YOLO person detection
- **Model Size**: ~6 MB (YOLOv8n)
- **Resource Usage**: Optimized for low CPU/memory consumption
- **Scalability**: Supports multiple simultaneous camera feeds

## 🎮 Usage Examples

### Basic Usage
```python
from campus_safety_system import CampusSafetySystem

# Initialize system
system = CampusSafetySystem()

# Start with webcam
system.start(source=0)

# Start with video file
system.start(source="path/to/video.mp4")

# Start with IP camera
system.start(source="rtsp://ip_address:port/stream")
```

### UI Usage
```bash
# Launch modern UI
python launch_ui.py

# Or launch specific UI
python ui_enhanced.py
python ui_main.py
```

### Demo Mode
```bash
# Test without camera
python demo.py
```

## 🔒 Privacy & Security

- **Local Processing**: All video processing happens locally
- **No Cloud Upload**: No data sent to external servers
- **Secure Logs**: Encrypted log storage
- **Access Control**: Configurable user permissions
- **GDPR Compliant**: Privacy-focused data handling

## 🚨 Alert System

The system generates alerts for:

- 🚨 Fall detection
- 👥 High crowd density
- 📏 Social distancing violations
- 🥊 Violence detection
- ⚠️ Anomalous behavior
- 🔫 Weapon detection (when implemented)

## 🔄 IoT Integration

Designed to integrate with:

- MQTT brokers for IoT sensors
- Access control systems
- Alarm systems
- Emergency response systems
- Mobile applications

## 🧪 Testing

```bash
# Test with webcam
python campus_safety_system.py

# Test with video file
python -c "from campus_safety_system import CampusSafetySystem; s = CampusSafetySystem(); s.start('test_video.mp4')"

# Test UI
python ui_enhanced.py
```

## 📈 Future Enhancements

- [ ] Custom weapon detection model training
- [ ] Face recognition for access control
- [ ] Mobile app for alerts
- [ ] Cloud integration for multi-campus monitoring
- [ ] Analytics dashboard
- [ ] Multi-language support
- [ ] Advanced person re-identification
- [ ] Real-time notifications
- [ ] Database integration
- [ ] API endpoints

## 🤝 Contributing

Contributions are welcome! Please feel free to submit pull requests.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## ⚠️ Important Notes

1. **Weapon Detection**: Requires custom-trained YOLO model on weapon datasets
2. **Privacy**: Ensure compliance with local privacy laws and regulations
3. **Accuracy**: Detection accuracy depends on camera quality, lighting, and model training
4. **Legal**: Always obtain proper permissions before deploying surveillance systems

## 📞 Support

- 📧 Email: support@campus-safety-system.com
- 🐛 Issues: [GitHub Issues](https://github.com/yourusername/campus-safety-system/issues)
- 📖 Documentation: [Wiki](https://github.com/yourusername/campus-safety-system/wiki)

## 🙏 Acknowledgments

- [Ultralytics](https://ultralytics.com) for YOLOv8
- [OpenCV](https://opencv.org) community
- [PyTorch](https://pytorch.org) team
- [CustomTkinter](https://github.com/TomSchimansky/CustomTkinter) for modern UI

---

**Developed for: Campus Safety and Emergency Response**

*Last Updated: 2024*

[![GitHub stars](https://img.shields.io/github/stars/yourusername/campus-safety-system.svg?style=social&label=Star)](https://github.com/yourusername/campus-safety-system)
[![GitHub forks](https://img.shields.io/github/forks/yourusername/campus-safety-system.svg?style=social&label=Fork)](https://github.com/yourusername/campus-safety-system/fork)