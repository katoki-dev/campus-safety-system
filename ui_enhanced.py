"""
Enhanced Campus Safety System UI - Optimized Version
Resource-efficient, futuristic interface with advanced features
"""
import customtkinter as ctk
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import cv2
import numpy as np
from PIL import Image, ImageTk
from customtkinter import CTkImage
import threading
import time
from datetime import datetime
import json
import os
import psutil
import queue
from pathlib import Path
from collections import deque
import logging

# Import our detection system
from campus_safety_system import CampusSafetySystem
from config import *

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Set appearance mode and color theme
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class OptimizedCameraFeed:
    """Optimized camera feed handler with resource management"""
    def __init__(self, camera_id, name="Camera", max_fps=15):
        self.camera_id = camera_id
        self.name = name
        self.max_fps = max_fps
        self.cap = None
        self.is_active = False
        self.frame_queue = queue.Queue(maxsize=2)  # Limit queue size
        self.detection_system = None
        self.thread = None
        self.last_frame_time = 0
        self.frame_skip = 0
        self.enable_processing = True
        
    def start(self):
        """Start camera feed with optimization"""
        try:
            self.cap = cv2.VideoCapture(self.camera_id)
            if self.cap.isOpened():
                # Optimize camera settings
                self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
                self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
                self.cap.set(cv2.CAP_PROP_FPS, self.max_fps)
                self.cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)  # Reduce buffer
                
                self.is_active = True
                self.detection_system = CampusSafetySystem()
                self.thread = threading.Thread(target=self._capture_loop, daemon=True)
                self.thread.start()
                return True
            return False
        except Exception as e:
            logger.error(f"Error starting camera {self.camera_id}: {e}")
            return False
    
    def stop(self):
        """Stop camera feed"""
        self.is_active = False
        if self.cap:
            self.cap.release()
        if self.thread:
            self.thread.join(timeout=1)
            
    def get_latest_frame(self):
        """Get latest frame from queue"""
        try:
            return self.frame_queue.get_nowait()
        except queue.Empty:
            return None
    
    def _capture_loop(self):
        """Optimized camera capture loop"""
        frame_interval = 1.0 / self.max_fps
        
        while self.is_active and self.cap:
            current_time = time.time()
            
            # Skip frames if processing is too slow
            if current_time - self.last_frame_time < frame_interval:
                time.sleep(0.01)
                continue
                
            ret, frame = self.cap.read()
            if ret:
                # Process frame with detection system (simplified)
                if self.enable_processing and self.detection_system and self.frame_skip % 2 == 0:  # Process every 2nd frame
                    try:
                        processed_frame, alerts = self.detection_system._process_frame(frame)
                        frame = processed_frame
                    except Exception as e:
                        logger.warning(f"Detection error: {e}")
                        frame = frame
                
                # Add to queue (non-blocking)
                try:
                    self.frame_queue.put_nowait(frame)
                except queue.Full:
                    # Remove old frame and add new one
                    try:
                        self.frame_queue.get_nowait()
                        self.frame_queue.put_nowait(frame)
                    except queue.Empty:
                        pass
                
                self.last_frame_time = current_time
                self.frame_skip += 1
            else:
                time.sleep(0.1)

class ResourceMonitor:
    """System resource monitor"""
    def __init__(self):
        self.cpu_usage = deque(maxlen=10)
        self.memory_usage = deque(maxlen=10)
        self.fps_counter = deque(maxlen=30)
        
    def update(self):
        """Update resource metrics"""
        self.cpu_usage.append(psutil.cpu_percent())
        self.memory_usage.append(psutil.virtual_memory().percent)
        
    def get_avg_cpu(self):
        """Get average CPU usage"""
        return sum(self.cpu_usage) / len(self.cpu_usage) if self.cpu_usage else 0
        
    def get_avg_memory(self):
        """Get average memory usage"""
        return sum(self.memory_usage) / len(self.memory_usage) if self.memory_usage else 0

class CampusSafetyUI:
    """Enhanced Main UI Application"""
    
    def __init__(self):
        self.root = ctk.CTk()
        self.root.title("Campus Safety System - AI Surveillance Control Center")
        self.root.geometry("1600x1000")
        self.root.configure(fg_color=("#f0f0f0", "#0a0a0a"))
        
        # System state
        self.cameras = {}
        self.active_cameras = []
        self.system_running = False
        self.alerts_history = deque(maxlen=100)
        self.resource_monitor = ResourceMonitor()
        
        # Performance settings
        self.update_interval = 100  # ms
        self.max_cameras = 4
        
        # UI Components
        self.setup_ui()
        self.load_settings()
        self.start_resource_monitoring()
        
    def setup_ui(self):
        """Setup the enhanced UI layout"""
        # Main container with gradient effect
        self.main_frame = ctk.CTkFrame(self.root, corner_radius=15)
        self.main_frame.pack(fill="both", expand=True, padx=15, pady=15)
        
        # Header with modern design
        self.create_modern_header()
        
        # Main content area
        self.content_frame = ctk.CTkFrame(self.main_frame, corner_radius=10)
        self.content_frame.pack(fill="both", expand=True, pady=(15, 0))
        
        # Left panel - Enhanced Controls
        self.create_enhanced_control_panel()
        
        # Center panel - Camera feeds with grid layout
        self.create_enhanced_camera_panel()
        
        # Right panel - Analytics and monitoring
        self.create_analytics_panel()
        
        # Bottom panel - Enhanced status
        self.create_enhanced_status_panel()
        
    def create_modern_header(self):
        """Create modern header with animations"""
        header_frame = ctk.CTkFrame(self.main_frame, height=100, corner_radius=15)
        header_frame.pack(fill="x", pady=(0, 15))
        header_frame.pack_propagate(False)
        
        # Left side - Title with icon
        left_frame = ctk.CTkFrame(header_frame, fg_color="transparent")
        left_frame.pack(side="left", fill="y", padx=20, pady=20)
        
        # Main title with gradient effect
        title_label = ctk.CTkLabel(
            left_frame, 
            text="CAMPUS SAFETY AI", 
            font=ctk.CTkFont(size=32, weight="bold"),
            text_color=("#0066ff", "#4dabf7")
        )
        title_label.pack(anchor="w")
        
        subtitle_label = ctk.CTkLabel(
            left_frame,
            text="Intelligent Surveillance System",
            font=ctk.CTkFont(size=14),
            text_color=("#666666", "#aaaaaa")
        )
        subtitle_label.pack(anchor="w")
        
        # Center - System status with animation
        center_frame = ctk.CTkFrame(header_frame, fg_color="transparent")
        center_frame.pack(side="left", fill="both", expand=True, padx=20, pady=20)
        
        self.status_frame = ctk.CTkFrame(center_frame, corner_radius=20)
        self.status_frame.pack(expand=True)
        
        self.status_indicator = ctk.CTkLabel(
            self.status_frame,
            text="● SYSTEM OFFLINE",
            font=ctk.CTkFont(size=18, weight="bold"),
            text_color="#ff6b6b"
        )
        self.status_indicator.pack(pady=15, padx=20)
        
        # Right side - Time and resources
        right_frame = ctk.CTkFrame(header_frame, fg_color="transparent")
        right_frame.pack(side="right", fill="y", padx=20, pady=20)
        
        self.time_label = ctk.CTkLabel(
            right_frame,
            text="",
            font=ctk.CTkFont(size=16, weight="bold"),
            text_color=("#333333", "#ffffff")
        )
        self.time_label.pack(anchor="e")
        
        self.resource_label = ctk.CTkLabel(
            right_frame,
            text="CPU: 0% | RAM: 0%",
            font=ctk.CTkFont(size=12),
            text_color=("#666666", "#cccccc")
        )
        self.resource_label.pack(anchor="e")
        
        # Update time
        self.update_time()
        
    def create_enhanced_control_panel(self):
        """Create enhanced control panel with modern design"""
        control_frame = ctk.CTkFrame(self.content_frame, width=380, corner_radius=15)
        control_frame.pack(side="left", fill="y", padx=(0, 10))
        control_frame.pack_propagate(False)
        
        # System Controls Section
        self.create_system_controls_section(control_frame)
        
        # Camera Management Section
        self.create_camera_management_section(control_frame)
        
        # Detection Settings Section
        self.create_detection_settings_section(control_frame)
        
        # Performance Settings Section
        self.create_performance_settings_section(control_frame)
        
    def create_system_controls_section(self, parent):
        """Create system controls section"""
        section_frame = ctk.CTkFrame(parent, corner_radius=10)
        section_frame.pack(fill="x", padx=10, pady=(10, 5))
        
        title = ctk.CTkLabel(
            section_frame, 
            text="SYSTEM CONTROL", 
            font=ctk.CTkFont(size=16, weight="bold")
        )
        title.pack(pady=(15, 10))
        
        # Master switch with custom styling
        self.master_switch = ctk.CTkSwitch(
            section_frame,
            text="Master System",
            font=ctk.CTkFont(size=14, weight="bold"),
            command=self.toggle_master_system,
            progress_color=("#0066ff", "#4dabf7"),
            button_color=("#ffffff", "#333333")
        )
        self.master_switch.pack(pady=10)
        
        # Emergency stop button
        emergency_btn = ctk.CTkButton(
            section_frame,
            text="EMERGENCY STOP",
            command=self.emergency_stop,
            fg_color="#ff4757",
            hover_color="#ff3742",
            height=40,
            font=ctk.CTkFont(size=14, weight="bold")
        )
        emergency_btn.pack(pady=10)
        
    def create_camera_management_section(self, parent):
        """Create camera management section"""
        section_frame = ctk.CTkFrame(parent, corner_radius=10)
        section_frame.pack(fill="x", padx=10, pady=5)
        
        title = ctk.CTkLabel(
            section_frame, 
            text="CAMERA MANAGEMENT", 
            font=ctk.CTkFont(size=16, weight="bold")
        )
        title.pack(pady=(15, 10))
        
        # Camera controls
        controls_frame = ctk.CTkFrame(section_frame, fg_color="transparent")
        controls_frame.pack(fill="x", padx=10, pady=5)
        
        add_camera_btn = ctk.CTkButton(
            controls_frame,
            text="+ Add Camera",
            command=self.add_camera_dialog,
            height=35,
            font=ctk.CTkFont(size=12),
            fg_color=("#0066ff", "#4dabf7")
        )
        add_camera_btn.pack(side="left", fill="x", expand=True, padx=(0, 5))
        
        remove_all_btn = ctk.CTkButton(
            controls_frame,
            text="Remove All",
            command=self.remove_all_cameras,
            height=35,
            font=ctk.CTkFont(size=12),
            fg_color="#ff6b6b",
            hover_color="#ff5252"
        )
        remove_all_btn.pack(side="right", fill="x", expand=True, padx=(5, 0))
        
        # Camera list
        self.camera_list_frame = ctk.CTkScrollableFrame(section_frame, height=150)
        self.camera_list_frame.pack(fill="x", padx=10, pady=10)
        
    def create_detection_settings_section(self, parent):
        """Create detection settings section"""
        section_frame = ctk.CTkFrame(parent, corner_radius=10)
        section_frame.pack(fill="x", padx=10, pady=5)
        
        title = ctk.CTkLabel(
            section_frame, 
            text="DETECTION SETTINGS", 
            font=ctk.CTkFont(size=16, weight="bold")
        )
        title.pack(pady=(15, 10))
        
        # Detection toggles
        self.detection_switches = {}
        detections = [
            ("fall_detection", "Fall Detection", True),
            ("crowd_monitoring", "Crowd Monitoring", True),
            ("violence_detection", "Violence Detection", True),
            ("anomaly_detection", "Anomaly Detection", True),
            ("weapon_detection", "Weapon Detection", False)
        ]
        
        for key, text, default in detections:
            switch = ctk.CTkSwitch(
                section_frame,
                text=text,
                font=ctk.CTkFont(size=12)
            )
            if default:
                switch.select()
            switch.pack(pady=3)
            self.detection_switches[key] = switch
        
        # Sensitivity control
        sensitivity_frame = ctk.CTkFrame(section_frame, fg_color="transparent")
        sensitivity_frame.pack(fill="x", padx=10, pady=10)
        
        sensitivity_label = ctk.CTkLabel(
            sensitivity_frame,
            text="Detection Sensitivity",
            font=ctk.CTkFont(size=12)
        )
        sensitivity_label.pack(anchor="w")
        
        self.sensitivity_slider = ctk.CTkSlider(
            sensitivity_frame,
            from_=0.1,
            to=1.0,
            number_of_steps=9,
            command=self.update_sensitivity
        )
        self.sensitivity_slider.pack(fill="x", pady=5)
        self.sensitivity_slider.set(0.7)
        
        self.sensitivity_value_label = ctk.CTkLabel(
            sensitivity_frame,
            text="0.7",
            font=ctk.CTkFont(size=10)
        )
        self.sensitivity_value_label.pack(anchor="e")
        
    def create_performance_settings_section(self, parent):
        """Create performance settings section"""
        section_frame = ctk.CTkFrame(parent, corner_radius=10)
        section_frame.pack(fill="x", padx=10, pady=(5, 10))
        
        title = ctk.CTkLabel(
            section_frame, 
            text="PERFORMANCE", 
            font=ctk.CTkFont(size=16, weight="bold")
        )
        title.pack(pady=(15, 10))
        
        # FPS control
        fps_frame = ctk.CTkFrame(section_frame, fg_color="transparent")
        fps_frame.pack(fill="x", padx=10, pady=5)
        
        fps_label = ctk.CTkLabel(
            fps_frame,
            text="Max FPS per Camera",
            font=ctk.CTkFont(size=12)
        )
        fps_label.pack(anchor="w")
        
        self.fps_slider = ctk.CTkSlider(
            fps_frame,
            from_=5,
            to=30,
            number_of_steps=25,
            command=self.update_fps
        )
        self.fps_slider.pack(fill="x", pady=5)
        self.fps_slider.set(15)
        
        self.fps_value_label = ctk.CTkLabel(
            fps_frame,
            text="15 FPS",
            font=ctk.CTkFont(size=10)
        )
        self.fps_value_label.pack(anchor="e")
        
        # Quality control
        quality_frame = ctk.CTkFrame(section_frame, fg_color="transparent")
        quality_frame.pack(fill="x", padx=10, pady=5)
        
        quality_label = ctk.CTkLabel(
            quality_frame,
            text="Video Quality",
            font=ctk.CTkFont(size=12)
        )
        quality_label.pack(anchor="w")
        
        self.quality_var = ctk.StringVar(value="Medium")
        quality_combo = ctk.CTkComboBox(
            quality_frame,
            values=["Low", "Medium", "High"],
            variable=self.quality_var,
            command=self.update_quality
        )
        quality_combo.pack(fill="x", pady=5)
        
        # Export/Import buttons
        export_import_frame = ctk.CTkFrame(section_frame, fg_color="transparent")
        export_import_frame.pack(fill="x", padx=10, pady=10)
        
        export_btn = ctk.CTkButton(
            export_import_frame,
            text="Export Config",
            command=self.export_settings,
            height=30,
            font=ctk.CTkFont(size=11),
            width=100
        )
        export_btn.pack(side="left", padx=(0, 5))
        
        import_btn = ctk.CTkButton(
            export_import_frame,
            text="Import Config",
            command=self.import_settings,
            height=30,
            font=ctk.CTkFont(size=11),
            width=100
        )
        import_btn.pack(side="right", padx=(5, 0))
        
    def create_enhanced_camera_panel(self):
        """Create enhanced camera panel with grid layout"""
        camera_panel = ctk.CTkFrame(self.content_frame, corner_radius=15)
        camera_panel.pack(side="left", fill="both", expand=True, padx=(0, 10))
        
        # Camera feeds title
        feeds_title = ctk.CTkLabel(
            camera_panel, 
            text="LIVE SURVEILLANCE FEEDS", 
            font=ctk.CTkFont(size=18, weight="bold")
        )
        feeds_title.pack(pady=(20, 15))
        
        # Camera feeds grid container
        self.feeds_grid = ctk.CTkFrame(camera_panel, fg_color="transparent")
        self.feeds_grid.pack(fill="both", expand=True, padx=15, pady=(0, 15))
        
        # Placeholder for no cameras
        self.no_cameras_label = ctk.CTkLabel(
            self.feeds_grid,
            text="No cameras active\n\nClick 'Add Camera' to start monitoring\n\nSupports:\n• USB Webcams\n• IP Cameras\n• Video Files",
            font=ctk.CTkFont(size=14),
            text_color=("#999999", "#666666")
        )
        self.no_cameras_label.pack(expand=True)
        
    def create_analytics_panel(self):
        """Create analytics and monitoring panel"""
        analytics_panel = ctk.CTkFrame(self.content_frame, width=300, corner_radius=15)
        analytics_panel.pack(side="right", fill="y")
        analytics_panel.pack_propagate(False)
        
        # Analytics title
        analytics_title = ctk.CTkLabel(
            analytics_panel, 
            text="ANALYTICS", 
            font=ctk.CTkFont(size=18, weight="bold")
        )
        analytics_title.pack(pady=(20, 15))
        
        # System metrics
        self.create_system_metrics_section(analytics_panel)
        
        # Alert statistics
        self.create_alert_statistics_section(analytics_panel)
        
        # Performance metrics
        self.create_performance_metrics_section(analytics_panel)
        
    def create_system_metrics_section(self, parent):
        """Create system metrics section"""
        section_frame = ctk.CTkFrame(parent, corner_radius=10)
        section_frame.pack(fill="x", padx=10, pady=(0, 10))
        
        title = ctk.CTkLabel(
            section_frame, 
            text="SYSTEM METRICS", 
            font=ctk.CTkFont(size=14, weight="bold")
        )
        title.pack(pady=(10, 5))
        
        # Metrics display
        self.metrics_labels = {}
        metrics = [
            ("uptime", "System Uptime", "00:00:00"),
            ("cameras", "Active Cameras", "0"),
            ("alerts", "Total Alerts", "0"),
            ("fps", "Avg FPS", "0")
        ]
        
        for key, label_text, default_value in metrics:
            metric_frame = ctk.CTkFrame(section_frame, fg_color="transparent")
            metric_frame.pack(fill="x", padx=10, pady=2)
            
            label = ctk.CTkLabel(
                metric_frame,
                text=label_text,
                font=ctk.CTkFont(size=11)
            )
            label.pack(side="left")
            
            value_label = ctk.CTkLabel(
                metric_frame,
                text=default_value,
                font=ctk.CTkFont(size=11, weight="bold"),
                text_color=("#0066ff", "#4dabf7")
            )
            value_label.pack(side="right")
            
            self.metrics_labels[key] = value_label
            
    def create_alert_statistics_section(self, parent):
        """Create alert statistics section"""
        section_frame = ctk.CTkFrame(parent, corner_radius=10)
        section_frame.pack(fill="x", padx=10, pady=(0, 10))
        
        title = ctk.CTkLabel(
            section_frame, 
            text="ALERT STATISTICS", 
            font=ctk.CTkFont(size=14, weight="bold")
        )
        title.pack(pady=(10, 5))
        
        # Alert counters
        self.alert_counters = {}
        alert_types = [
            ("fall", "Fall Detection", "#ff6b6b"),
            ("crowd", "Crowd Density", "#ffa726"),
            ("violence", "Violence", "#ef5350"),
            ("anomaly", "Anomaly", "#ab47bc")
        ]
        
        for key, label_text, color in alert_types:
            alert_frame = ctk.CTkFrame(section_frame, fg_color="transparent")
            alert_frame.pack(fill="x", padx=10, pady=2)
            
            label = ctk.CTkLabel(
                alert_frame,
                text=label_text,
                font=ctk.CTkFont(size=11)
            )
            label.pack(side="left")
            
            counter_label = ctk.CTkLabel(
                alert_frame,
                text="0",
                font=ctk.CTkFont(size=11, weight="bold"),
                text_color=color
            )
            counter_label.pack(side="right")
            
            self.alert_counters[key] = counter_label
            
    def create_performance_metrics_section(self, parent):
        """Create performance metrics section"""
        section_frame = ctk.CTkFrame(parent, corner_radius=10)
        section_frame.pack(fill="x", padx=10, pady=(0, 10))
        
        title = ctk.CTkLabel(
            section_frame, 
            text="PERFORMANCE", 
            font=ctk.CTkFont(size=14, weight="bold")
        )
        title.pack(pady=(10, 5))
        
        # CPU and Memory usage
        cpu_frame = ctk.CTkFrame(section_frame, fg_color="transparent")
        cpu_frame.pack(fill="x", padx=10, pady=2)
        
        cpu_label = ctk.CTkLabel(
            cpu_frame,
            text="CPU Usage",
            font=ctk.CTkFont(size=11)
        )
        cpu_label.pack(side="left")
        
        self.cpu_progress = ctk.CTkProgressBar(cpu_frame)
        self.cpu_progress.pack(side="right", fill="x", expand=True, padx=(5, 0))
        
        memory_frame = ctk.CTkFrame(section_frame, fg_color="transparent")
        memory_frame.pack(fill="x", padx=10, pady=2)
        
        memory_label = ctk.CTkLabel(
            memory_frame,
            text="Memory Usage",
            font=ctk.CTkFont(size=11)
        )
        memory_label.pack(side="left")
        
        self.memory_progress = ctk.CTkProgressBar(memory_frame)
        self.memory_progress.pack(side="right", fill="x", expand=True, padx=(5, 0))
        
    def create_enhanced_status_panel(self):
        """Create enhanced status panel"""
        status_frame = ctk.CTkFrame(self.main_frame, height=200, corner_radius=15)
        status_frame.pack(fill="x", pady=(15, 0))
        status_frame.pack_propagate(False)
        
        # Alerts section
        alerts_title = ctk.CTkLabel(
            status_frame, 
            text="SYSTEM ALERTS & LOGS", 
            font=ctk.CTkFont(size=16, weight="bold")
        )
        alerts_title.pack(pady=(15, 10))
        
        # Alerts display with better formatting
        alerts_frame = ctk.CTkFrame(status_frame, fg_color="transparent")
        alerts_frame.pack(fill="both", expand=True, padx=15, pady=(0, 15))
        
        self.alerts_display = ctk.CTkTextbox(
            alerts_frame,
            font=ctk.CTkFont(size=11, family="Consolas"),
            corner_radius=10
        )
        self.alerts_display.pack(fill="both", expand=True)
        
    def add_camera_dialog(self):
        """Enhanced add camera dialog"""
        if len(self.cameras) >= self.max_cameras:
            messagebox.showwarning("Limit Reached", f"Maximum {self.max_cameras} cameras allowed")
            return
            
        dialog = ctk.CTkInputDialog(
            text="Enter camera source:\n• 0 for default webcam\n• 1,2,3... for USB cameras\n• IP address for network cameras\n• File path for video files",
            title="Add Camera Feed"
        )
        camera_input = dialog.get_input()
        
        if camera_input:
            try:
                # Determine camera type
                if camera_input.isdigit():
                    camera_id = int(camera_input)
                    camera_name = f"Camera {camera_id}"
                elif camera_input.startswith(('http://', 'https://', 'rtsp://')):
                    camera_id = camera_input
                    camera_name = f"IP Camera {len(self.cameras) + 1}"
                else:
                    camera_id = camera_input
                    camera_name = f"Video File {len(self.cameras) + 1}"
                    
                self.add_camera(camera_id, camera_name)
            except ValueError:
                messagebox.showerror("Error", "Invalid camera source")
                
    def add_camera(self, camera_id, name):
        """Add a new camera feed with enhanced features"""
        camera = OptimizedCameraFeed(camera_id, name, int(self.fps_slider.get()))
        
        if camera.start():
            self.cameras[camera_id] = camera
            self.active_cameras.append(camera_id)
            self.create_enhanced_camera_widget(camera)
            self.update_metrics()
            self.log_alert(f"✓ Camera '{name}' ({camera_id}) added successfully")
        else:
            messagebox.showerror("Error", f"Failed to start camera {camera_id}")
            
    def create_enhanced_camera_widget(self, camera):
        """Create enhanced camera widget with modern design"""
        # Remove no cameras label if it exists
        if hasattr(self, 'no_cameras_label'):
            self.no_cameras_label.destroy()
            delattr(self, 'no_cameras_label')
            
        # Camera frame with modern styling
        cam_frame = ctk.CTkFrame(self.feeds_grid, corner_radius=15)
        cam_frame.pack(fill="both", expand=True, padx=5, pady=5)
        
        # Camera header with gradient effect
        header_frame = ctk.CTkFrame(cam_frame, corner_radius=10)
        header_frame.pack(fill="x", padx=5, pady=5)
        
        # Camera info
        info_frame = ctk.CTkFrame(header_frame, fg_color="transparent")
        info_frame.pack(side="left", fill="x", expand=True, padx=10, pady=5)
        
        name_label = ctk.CTkLabel(
            info_frame,
            text=camera.name,
            font=ctk.CTkFont(size=14, weight="bold")
        )
        name_label.pack(side="left")
        
        status_label = ctk.CTkLabel(
            info_frame,
            text="● LIVE",
            font=ctk.CTkFont(size=10),
            text_color="#51cf66"
        )
        status_label.pack(side="left", padx=(10, 0))
        
        # Camera controls
        controls_frame = ctk.CTkFrame(header_frame, fg_color="transparent")
        controls_frame.pack(side="right", padx=10, pady=5)
        
        # Settings button
        settings_btn = ctk.CTkButton(
            controls_frame,
            text="⚙",
            command=lambda: self.camera_settings_dialog(camera),
            width=30,
            height=25,
            font=ctk.CTkFont(size=12)
        )
        settings_btn.pack(side="right", padx=2)
        
        # Remove camera button
        remove_btn = ctk.CTkButton(
            controls_frame,
            text="✕",
            command=lambda: self.remove_camera(camera.camera_id),
            width=30,
            height=25,
            font=ctk.CTkFont(size=12),
            fg_color="#ff6b6b",
            hover_color="#ff5252"
        )
        remove_btn.pack(side="right", padx=2)
        
        # Camera feed display
        feed_frame = ctk.CTkFrame(cam_frame, corner_radius=10)
        feed_frame.pack(fill="both", expand=True, padx=5, pady=(0, 5))
        
        # Video label with placeholder
        video_label = ctk.CTkLabel(
            feed_frame,
            text="Loading feed...",
            width=640,
            height=360,
            font=ctk.CTkFont(size=12)
        )
        video_label.pack(expand=True, pady=20)
        
        # Store references
        camera.widget = cam_frame
        camera.video_label = video_label
        camera.status_label = status_label
        
        # Start video update
        self.update_camera_feed(camera)
        
        # Add to camera list
        self.add_to_camera_list(camera)
        
    def add_to_camera_list(self, camera):
        """Add camera to the control panel list"""
        list_item = ctk.CTkFrame(self.camera_list_frame)
        list_item.pack(fill="x", pady=2)
        
        name_label = ctk.CTkLabel(
            list_item,
            text=camera.name,
            font=ctk.CTkFont(size=11)
        )
        name_label.pack(side="left", padx=10, pady=5)
        
        remove_btn = ctk.CTkButton(
            list_item,
            text="Remove",
            command=lambda: self.remove_camera(camera.camera_id),
            width=60,
            height=25,
            font=ctk.CTkFont(size=9),
            fg_color="#ff6b6b",
            hover_color="#ff5252"
        )
        remove_btn.pack(side="right", padx=5, pady=5)
        
        camera.list_item = list_item
        
    def camera_settings_dialog(self, camera):
        """Show camera settings dialog"""
        # This would open a settings dialog for the specific camera
        messagebox.showinfo("Camera Settings", f"Settings for {camera.name} (Feature coming soon)")
        
    def update_camera_feed(self, camera):
        """Update camera feed display with optimization"""
        if camera.is_active:
            frame = camera.get_latest_frame()
            if frame is not None:
                # Convert frame to PIL Image
                frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                pil_image = Image.fromarray(frame_rgb)
                
                # Determine target size based on quality setting
                quality = self.quality_var.get()
                if quality == "Low":
                    size = (320, 240)
                elif quality == "Medium":
                    size = (480, 360)
                else:  # High
                    size = (640, 480)
                
                # Use CTkImage for better scaling/perf
                ctk_image = CTkImage(light_image=pil_image, dark_image=pil_image, size=size)
                
                # Update label
                camera.video_label.configure(image=ctk_image, text="")
                camera.video_label.image = ctk_image  # Keep reference
                
        # Schedule next update
        if camera.is_active:
            self.root.after(self.update_interval, lambda: self.update_camera_feed(camera))
            
    def remove_camera(self, camera_id):
        """Remove a camera feed"""
        if camera_id in self.cameras:
            camera = self.cameras[camera_id]
            camera.stop()
            camera.widget.destroy()
            if hasattr(camera, 'list_item'):
                camera.list_item.destroy()
            del self.cameras[camera_id]
            if camera_id in self.active_cameras:
                self.active_cameras.remove(camera_id)
            self.update_metrics()
            self.log_alert(f"✗ Camera {camera.name} removed")
            
    def remove_all_cameras(self):
        """Remove all cameras"""
        if self.cameras:
            for camera_id in list(self.cameras.keys()):
                self.remove_camera(camera_id)
            self.log_alert("All cameras removed")
            
    def toggle_master_system(self):
        """Toggle master system on/off with enhanced feedback"""
        self.system_running = self.master_switch.get()
        
        if self.system_running:
            self.status_indicator.configure(
                text="● SYSTEM ONLINE",
                text_color="#51cf66"
            )
            self.status_frame.configure(fg_color=("#e8f5e8", "#1a3d1a"))
            for cam in self.cameras.values():
                cam.enable_processing = True
            self.log_alert("🚀 System activated - All detection modules online")
        else:
            self.status_indicator.configure(
                text="● SYSTEM OFFLINE",
                text_color="#ff6b6b"
            )
            self.status_frame.configure(fg_color=("#ffe8e8", "#3d1a1a"))
            for cam in self.cameras.values():
                cam.enable_processing = False
            self.log_alert("⏸ System deactivated - All detection modules offline")
            
    def emergency_stop(self):
        """Emergency stop all systems"""
        result = messagebox.askyesno(
            "Emergency Stop",
            "Are you sure you want to emergency stop all systems?\n\nThis will:\n• Stop all cameras\n• Disable all detection\n• Clear all alerts"
        )
        
        if result:
            # Stop all cameras
            for camera in self.cameras.values():
                camera.stop()
                
            # Clear cameras
            self.cameras.clear()
            self.active_cameras.clear()
            
            # Disable master system
            self.master_switch.deselect()
            self.system_running = False
            
            # Clear alerts
            self.alerts_history.clear()
            if hasattr(self, 'alerts_display') and self.alerts_display.winfo_exists():
                self.alerts_display.delete("1.0", "end")
            
            # Update UI
            self.update_metrics()
            self.toggle_master_system()
            self.log_alert("🚨 EMERGENCY STOP ACTIVATED - All systems offline")
            
    def update_sensitivity(self, value):
        """Update detection sensitivity"""
        sensitivity = float(value)
        self.sensitivity_value_label.configure(text=f"{sensitivity:.1f}")
        self.log_alert(f"Detection sensitivity updated to {sensitivity:.1f}")
        
    def update_fps(self, value):
        """Update FPS setting"""
        fps = int(value)
        self.fps_value_label.configure(text=f"{fps} FPS")
        
        # Update existing cameras
        for camera in self.cameras.values():
            camera.max_fps = fps
            
    def update_quality(self, quality):
        """Update video quality setting"""
        self.log_alert(f"Video quality set to {quality}")
        
    def log_alert(self, message):
        """Enhanced alert logging with formatting"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        alert_text = f"[{timestamp}] {message}\n"
        
        self.alerts_history.append(alert_text)
        
        # Update display only if exists
        if hasattr(self, 'alerts_display') and self.alerts_display.winfo_exists():
            self.alerts_display.delete("1.0", "end")
            self.alerts_display.insert("1.0", "".join(self.alerts_history))
            
            # Auto-scroll to bottom
            self.alerts_display.see("end")
        
    def update_metrics(self):
        """Update all metrics displays"""
        # System metrics
        self.metrics_labels["cameras"].configure(text=str(len(self.active_cameras)))
        self.metrics_labels["alerts"].configure(text=str(len(self.alerts_history)))
        
        # Update uptime (simplified)
        uptime = "00:00:00"  # Would calculate actual uptime
        self.metrics_labels["uptime"].configure(text=uptime)
        
    def update_time(self):
        """Update time display"""
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.time_label.configure(text=current_time)
        self.root.after(1000, self.update_time)
        
    def start_resource_monitoring(self):
        """Start resource monitoring"""
        self.monitor_resources()
        
    def monitor_resources(self):
        """Monitor system resources"""
        self.resource_monitor.update()
        
        # Update resource displays
        cpu_usage = self.resource_monitor.get_avg_cpu()
        memory_usage = self.resource_monitor.get_avg_memory()
        
        self.resource_label.configure(text=f"CPU: {cpu_usage:.1f}% | RAM: {memory_usage:.1f}%")
        self.cpu_progress.set(cpu_usage / 100)
        self.memory_progress.set(memory_usage / 100)
        
        # Schedule next update
        self.root.after(2000, self.monitor_resources)
        
    def export_settings(self):
        """Export system settings"""
        settings = {
            "cameras": {str(cam_id): cam.name for cam_id, cam in self.cameras.items()},
            "detection_settings": {
                key: switch.get() for key, switch in self.detection_switches.items()
            },
            "performance_settings": {
                "sensitivity": self.sensitivity_slider.get(),
                "fps": self.fps_slider.get(),
                "quality": self.quality_var.get()
            }
        }
        
        try:
            filename = filedialog.asksaveasfilename(
                defaultextension=".json",
                filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
            )
            if filename:
                with open(filename, "w") as f:
                    json.dump(settings, f, indent=2)
                self.log_alert(f"✓ Settings exported to {filename}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to export settings: {e}")
            
    def import_settings(self):
        """Import system settings"""
        try:
            filename = filedialog.askopenfilename(
                filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
            )
            if filename:
                with open(filename, "r") as f:
                    settings = json.load(f)
                    
                # Import cameras
                for cam_id_str, cam_name in settings.get("cameras", {}).items():
                    cam_id = int(cam_id_str) if cam_id_str.isdigit() else cam_id_str
                    if cam_id not in self.cameras:
                        self.add_camera(cam_id, cam_name)
                        
                # Import detection settings
                detection_settings = settings.get("detection_settings", {})
                for key, value in detection_settings.items():
                    if key in self.detection_switches:
                        if value:
                            self.detection_switches[key].select()
                        else:
                            self.detection_switches[key].deselect()
                            
                # Import performance settings
                performance_settings = settings.get("performance_settings", {})
                if "sensitivity" in performance_settings:
                    self.sensitivity_slider.set(performance_settings["sensitivity"])
                if "fps" in performance_settings:
                    self.fps_slider.set(performance_settings["fps"])
                if "quality" in performance_settings:
                    self.quality_var.set(performance_settings["quality"])
                    
                self.log_alert(f"✓ Settings imported from {filename}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to import settings: {e}")
            
    def load_settings(self):
        """Load settings on startup"""
        if os.path.exists("campus_safety_settings.json"):
            try:
                with open("campus_safety_settings.json", "r") as f:
                    settings = json.load(f)
                self.log_alert("✓ Settings loaded from previous session")
            except Exception as e:
                self.log_alert(f"⚠ Failed to load settings: {e}")
                
    def run(self):
        """Run the application"""
        self.log_alert("🚀 Campus Safety System UI initialized")
        self.root.mainloop()
        
    def cleanup(self):
        """Cleanup on exit"""
        try:
            self.log_alert("🔄 Shutting down system...")
        except Exception:
            pass
        for camera in self.cameras.values():
            camera.stop()
        try:
            self.log_alert("✓ System shutdown complete")
        except Exception:
            pass

def main():
    """Main entry point"""
    app = CampusSafetyUI()
    
    try:
        app.run()
    except KeyboardInterrupt:
        pass
    finally:
        app.cleanup()

if __name__ == "__main__":
    main()
