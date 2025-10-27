# Campus Safety System - API Documentation

This document describes the API endpoints and integration options for the Campus Safety System.

## 🔌 API Overview

The Campus Safety System provides REST API endpoints for integration with external systems, mobile applications, and third-party services.

### Base URL
```
http://localhost:8000/api/v1
```

### Authentication
```http
Authorization: Bearer <your-jwt-token>
```

## 📡 Endpoints

### System Status

#### Get System Status
```http
GET /status
```

**Response:**
```json
{
  "status": "online",
  "uptime": "2h 30m 15s",
  "active_cameras": 2,
  "detection_modules": {
    "fall_detection": true,
    "crowd_monitoring": true,
    "violence_detection": true,
    "anomaly_detection": true,
    "weapon_detection": false
  },
  "performance": {
    "cpu_usage": 45.2,
    "memory_usage": 67.8,
    "fps": 28.5
  }
}
```

### Camera Management

#### List Cameras
```http
GET /cameras
```

**Response:**
```json
{
  "cameras": [
    {
      "id": "camera_0",
      "name": "Main Entrance",
      "status": "active",
      "source": 0,
      "resolution": [640, 480],
      "fps": 30
    },
    {
      "id": "camera_1", 
      "name": "Parking Lot",
      "status": "active",
      "source": "rtsp://192.168.1.100:554/stream",
      "resolution": [1280, 720],
      "fps": 25
    }
  ]
}
```

#### Add Camera
```http
POST /cameras
Content-Type: application/json

{
  "name": "New Camera",
  "source": 1,
  "resolution": [640, 480],
  "fps": 30
}
```

#### Remove Camera
```http
DELETE /cameras/{camera_id}
```

### Detection Control

#### Update Detection Settings
```http
PUT /detection/settings
Content-Type: application/json

{
  "fall_detection": {
    "enabled": true,
    "threshold": 0.7,
    "consecutive_frames": 30
  },
  "crowd_monitoring": {
    "enabled": true,
    "low_threshold": 5,
    "medium_threshold": 15,
    "high_threshold": 30
  },
  "violence_detection": {
    "enabled": true,
    "motion_threshold": 2000,
    "confidence": 0.6
  }
}
```

#### Get Detection Statistics
```http
GET /detection/stats
```

**Response:**
```json
{
  "total_alerts": 156,
  "alerts_by_type": {
    "fall_detection": 12,
    "crowd_monitoring": 45,
    "violence_detection": 8,
    "anomaly_detection": 23,
    "weapon_detection": 0
  },
  "alerts_today": 8,
  "last_alert": "2024-10-27T15:30:45Z"
}
```

### Alerts

#### Get Recent Alerts
```http
GET /alerts?limit=50&offset=0
```

**Response:**
```json
{
  "alerts": [
    {
      "id": "alert_001",
      "timestamp": "2024-10-27T15:30:45Z",
      "type": "fall_detection",
      "severity": "high",
      "camera_id": "camera_0",
      "message": "Fall detected: Person appears to have fallen",
      "confidence": 0.85,
      "location": {
        "x": 320,
        "y": 240,
        "width": 100,
        "height": 150
      }
    }
  ],
  "total": 156,
  "limit": 50,
  "offset": 0
}
```

#### Get Alert Details
```http
GET /alerts/{alert_id}
```

#### Acknowledge Alert
```http
POST /alerts/{alert_id}/acknowledge
Content-Type: application/json

{
  "acknowledged_by": "security_officer_001",
  "notes": "Responded to scene, person is okay"
}
```

### System Control

#### Emergency Stop
```http
POST /system/emergency-stop
```

#### Start/Stop System
```http
POST /system/start
POST /system/stop
```

#### Restart System
```http
POST /system/restart
```

### Configuration

#### Get Configuration
```http
GET /config
```

#### Update Configuration
```http
PUT /config
Content-Type: application/json

{
  "camera_settings": {
    "default_resolution": [640, 480],
    "default_fps": 30
  },
  "detection_settings": {
    "confidence_threshold": 0.5,
    "iou_threshold": 0.45
  },
  "alert_settings": {
    "cooldown": 30,
    "email_notifications": true,
    "sms_notifications": false
  }
}
```

### Analytics

#### Get Performance Metrics
```http
GET /analytics/performance?period=24h
```

**Response:**
```json
{
  "period": "24h",
  "metrics": {
    "cpu_usage": {
      "average": 45.2,
      "peak": 78.5,
      "min": 23.1
    },
    "memory_usage": {
      "average": 67.8,
      "peak": 89.2,
      "min": 45.3
    },
    "fps": {
      "average": 28.5,
      "peak": 30.0,
      "min": 15.2
    }
  }
}
```

#### Get Detection Analytics
```http
GET /analytics/detection?period=7d
```

## 🔐 Authentication

### JWT Token
```http
POST /auth/login
Content-Type: application/json

{
  "username": "admin",
  "password": "secure_password"
}
```

**Response:**
```json
{
  "access_token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
  "token_type": "bearer",
  "expires_in": 3600
}
```

### Refresh Token
```http
POST /auth/refresh
Content-Type: application/json

{
  "refresh_token": "refresh_token_here"
}
```

## 📊 WebSocket Events

### Real-time Alerts
```javascript
const ws = new WebSocket('ws://localhost:8000/ws/alerts');

ws.onmessage = function(event) {
  const alert = JSON.parse(event.data);
  console.log('New alert:', alert);
};
```

### System Status Updates
```javascript
const ws = new WebSocket('ws://localhost:8000/ws/status');

ws.onmessage = function(event) {
  const status = JSON.parse(event.data);
  console.log('System status:', status);
};
```

## 🔧 Integration Examples

### Python Client
```python
import requests

# Get system status
response = requests.get('http://localhost:8000/api/v1/status')
status = response.json()

# Add new camera
camera_data = {
    "name": "New Camera",
    "source": 2,
    "resolution": [640, 480],
    "fps": 30
}
response = requests.post(
    'http://localhost:8000/api/v1/cameras',
    json=camera_data,
    headers={'Authorization': 'Bearer your_token'}
)
```

### JavaScript Client
```javascript
// Fetch recent alerts
fetch('http://localhost:8000/api/v1/alerts?limit=10')
  .then(response => response.json())
  .then(data => {
    console.log('Recent alerts:', data.alerts);
  });

// Update detection settings
fetch('http://localhost:8000/api/v1/detection/settings', {
  method: 'PUT',
  headers: {
    'Content-Type': 'application/json',
    'Authorization': 'Bearer your_token'
  },
  body: JSON.stringify({
    fall_detection: {
      enabled: true,
      threshold: 0.8
    }
  })
});
```

### cURL Examples
```bash
# Get system status
curl -X GET http://localhost:8000/api/v1/status

# Add camera
curl -X POST http://localhost:8000/api/v1/cameras \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer your_token" \
  -d '{"name": "New Camera", "source": 1}'

# Get alerts
curl -X GET "http://localhost:8000/api/v1/alerts?limit=20&offset=0"
```

## 📱 Mobile Integration

### React Native Example
```javascript
import { Alert } from 'react-native';

// Fetch alerts
const fetchAlerts = async () => {
  try {
    const response = await fetch('http://localhost:8000/api/v1/alerts');
    const data = await response.json();
    return data.alerts;
  } catch (error) {
    Alert.alert('Error', 'Failed to fetch alerts');
  }
};

// WebSocket connection for real-time updates
const connectWebSocket = () => {
  const ws = new WebSocket('ws://localhost:8000/ws/alerts');
  
  ws.onmessage = (event) => {
    const alert = JSON.parse(event.data);
    // Handle new alert
    showAlertNotification(alert);
  };
};
```

## 🔒 Security Considerations

### API Security
- JWT token authentication
- Rate limiting
- Input validation
- HTTPS encryption
- CORS configuration

### Data Privacy
- Local processing only
- No personal data collection
- Configurable data retention
- GDPR compliance

## 📈 Rate Limits

- **Authentication**: 5 requests per minute
- **General API**: 100 requests per minute
- **WebSocket**: 10 connections per IP
- **File Upload**: 10MB per request

## 🚨 Error Codes

| Code | Description |
|------|-------------|
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 429 | Too Many Requests |
| 500 | Internal Server Error |
| 503 | Service Unavailable |

## 📞 Support

For API support:
- 📧 Email: api-support@campus-safety-system.com
- 🐛 Issues: [GitHub Issues](https://github.com/yourusername/campus-safety-system/issues)
- 📖 Documentation: [API Docs](https://api-docs.campus-safety-system.com)

---

**API Version**: v1.0  
**Last Updated**: 2024-10-27
