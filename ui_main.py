"""
Campus Safety System - Futuristic UI Interface
A modern, minimalist, and resource-efficient interface for the AI-based campus safety system
"""
import customtkinter as ctk
import tkinter as tk
from tkinter import ttk, messagebox
import cv2
import numpy as np
from PIL import Image, ImageTk
import threading
import time
from datetime import datetime
import json
import os
from pathlib import Path

# Import our detection system
from campus_safety_system import CampusSafetySystem
from config import *

# Set appearance mode and color theme
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class CameraFeed:
    """Individual camera feed handler"""
    def __init__(self, camera_id, name="Camera"):
        self.camera_id = camera_id
        self.name = name
        self.cap = None
        self.is_active = False
        self.frame = None
        self.detection_system = None
        self.thread = None
        
    def start(self):
        """Start camera feed"""
        try:
            self.cap = cv2.VideoCapture(self.camera_id)
            if self.cap.isOpened():
                self.is_active = True
                self.detection_system = CampusSafetySystem()
                self.thread = threading.Thread(target=self._capture_loop, daemon=True)
                self.thread.start()
                return True
            return False
        except Exception as e:
            print(f"Error starting camera {self.camera_id}: {e}")
            return False
    
    def stop(self):
        """Stop camera feed"""
        self.is_active = False
        if self.cap:
            self.cap.release()
        if self.thread:
            self.thread.join(timeout=1)
    
    def _capture_loop(self):
        """Camera capture loop"""
        while self.is_active and self.cap:
            ret, frame = self.cap.read()
            if ret:
                # Process frame with detection system
                if self.detection_system:
                    processed_frame, alerts = self.detection_system._process_frame(frame)
                    self.frame = processed_frame
                else:
                    self.frame = frame
            time.sleep(0.033)  # ~30 FPS

class CampusSafetyUI:
    """Main UI Application"""
    
    def __init__(self):
        self.root = ctk.CTk()
        self.root.title("Campus Safety System - AI Surveillance")
        self.root.geometry("1400x900")
        self.root.configure(fg_color=("#f0f0f0", "#1a1a1a"))
        
        # System state
        self.cameras = {}
        self.active_cameras = []
        self.system_running = False
        self.alerts_history = []
        
        # UI Components
        self.setup_ui()
        self.load_settings()
        
    def setup_ui(self):
        """Setup the main UI layout"""
        # Main container
        self.main_frame = ctk.CTkFrame(self.root)
        self.main_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Header
        self.create_header()
        
        # Main content area
        self.content_frame = ctk.CTkFrame(self.main_frame)
        self.content_frame.pack(fill="both", expand=True, pady=(10, 0))
        
        # Left panel - Controls
        self.create_control_panel()
        
        # Right panel - Camera feeds
        self.create_camera_panel()
        
        # Bottom panel - Alerts and status
        self.create_status_panel()
        
    def create_header(self):
        """Create the header section"""
        header_frame = ctk.CTkFrame(self.main_frame, height=80)
        header_frame.pack(fill="x", pady=(0, 10))
        header_frame.pack_propagate(False)
        
        # Title
        title_label = ctk.CTkLabel(
            header_frame, 
            text="CAMPUS SAFETY SYSTEM", 
            font=ctk.CTkFont(size=28, weight="bold"),
            text_color=("#0066cc", "#4dabf7")
        )
        title_label.pack(side="left", padx=20, pady=20)
        
        # System status indicator
        self.status_indicator = ctk.CTkLabel(
            header_frame,
            text="● SYSTEM OFFLINE",
            font=ctk.CTkFont(size=16, weight="bold"),
            text_color="#ff6b6b"
        )
        self.status_indicator.pack(side="right", padx=20, pady=20)
        
        # Time display
        self.time_label = ctk.CTkLabel(
            header_frame,
            text="",
            font=ctk.CTkFont(size=14),
            text_color=("#666666", "#cccccc")
        )
        self.time_label.pack(side="right", padx=(0, 20), pady=20)
        
        # Update time
        self.update_time()
        
    def create_control_panel(self):
        """Create the control panel"""
        control_frame = ctk.CTkFrame(self.content_frame, width=350)
        control_frame.pack(side="left", fill="y", padx=(0, 10))
        control_frame.pack_propagate(False)
        
        # System Controls
        controls_title = ctk.CTkLabel(
            control_frame, 
            text="SYSTEM CONTROLS", 
            font=ctk.CTkFont(size=18, weight="bold")
        )
        controls_title.pack(pady=(20, 10))
        
        # Master switch
        self.master_switch = ctk.CTkSwitch(
            control_frame,
            text="Master System",
            font=ctk.CTkFont(size=14, weight="bold"),
            command=self.toggle_master_system
        )
        self.master_switch.pack(pady=10)
        
        # Camera Controls
        camera_title = ctk.CTkLabel(
            control_frame, 
            text="CAMERA FEEDS", 
            font=ctk.CTkFont(size=16, weight="bold")
        )
        camera_title.pack(pady=(20, 10))
        
        # Camera selection frame
        self.camera_frame = ctk.CTkScrollableFrame(control_frame, height=200)
        self.camera_frame.pack(fill="x", padx=10, pady=10)
        
        # Add camera button
        add_camera_btn = ctk.CTkButton(
            control_frame,
            text="+ Add Camera",
            command=self.add_camera_dialog,
            height=35,
            font=ctk.CTkFont(size=12)
        )
        add_camera_btn.pack(pady=10)
        
        # Detection Settings
        detection_title = ctk.CTkLabel(
            control_frame, 
            text="DETECTION SETTINGS", 
            font=ctk.CTkFont(size=16, weight="bold")
        )
        detection_title.pack(pady=(20, 10))
        
        # Fall detection toggle
        self.fall_detection = ctk.CTkSwitch(
            control_frame,
            text="Fall Detection",
            font=ctk.CTkFont(size=12)
        )
        self.fall_detection.pack(pady=5)
        self.fall_detection.select()
        
        # Crowd monitoring toggle
        self.crowd_monitoring = ctk.CTkSwitch(
            control_frame,
            text="Crowd Monitoring",
            font=ctk.CTkFont(size=12)
        )
        self.crowd_monitoring.pack(pady=5)
        self.crowd_monitoring.select()
        
        # Violence detection toggle
        self.violence_detection = ctk.CTkSwitch(
            control_frame,
            text="Violence Detection",
            font=ctk.CTkFont(size=12)
        )
        self.violence_detection.pack(pady=5)
        self.violence_detection.select()
        
        # Anomaly detection toggle
        self.anomaly_detection = ctk.CTkSwitch(
            control_frame,
            text="Anomaly Detection",
            font=ctk.CTkFont(size=12)
        )
        self.anomaly_detection.pack(pady=5)
        self.anomaly_detection.select()
        
        # Sensitivity slider
        sensitivity_label = ctk.CTkLabel(
            control_frame,
            text="Detection Sensitivity",
            font=ctk.CTkFont(size=12)
        )
        sensitivity_label.pack(pady=(10, 5))
        
        self.sensitivity_slider = ctk.CTkSlider(
            control_frame,
            from_=0.1,
            to=1.0,
            number_of_steps=9,
            command=self.update_sensitivity
        )
        self.sensitivity_slider.pack(pady=5)
        self.sensitivity_slider.set(0.7)
        
        # Export/Import buttons
        export_btn = ctk.CTkButton(
            control_frame,
            text="Export Settings",
            command=self.export_settings,
            height=30,
            font=ctk.CTkFont(size=11)
        )
        export_btn.pack(pady=5)
        
        import_btn = ctk.CTkButton(
            control_frame,
            text="Import Settings",
            command=self.import_settings,
            height=30,
            font=ctk.CTkFont(size=11)
        )
        import_btn.pack(pady=5)
        
    def create_camera_panel(self):
        """Create the camera feeds panel"""
        camera_panel = ctk.CTkFrame(self.content_frame)
        camera_panel.pack(side="right", fill="both", expand=True)
        
        # Camera feeds title
        feeds_title = ctk.CTkLabel(
            camera_panel, 
            text="LIVE FEEDS", 
            font=ctk.CTkFont(size=18, weight="bold")
        )
        feeds_title.pack(pady=(20, 10))
        
        # Camera feeds container
        self.feeds_container = ctk.CTkScrollableFrame(camera_panel)
        self.feeds_container.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Placeholder for no cameras
        self.no_cameras_label = ctk.CTkLabel(
            self.feeds_container,
            text="No cameras active\nClick 'Add Camera' to start monitoring",
            font=ctk.CTkFont(size=14),
            text_color=("#999999", "#666666")
        )
        self.no_cameras_label.pack(expand=True)
        
    def create_status_panel(self):
        """Create the status and alerts panel"""
        status_frame = ctk.CTkFrame(self.main_frame, height=150)
        status_frame.pack(fill="x", pady=(10, 0))
        status_frame.pack_propagate(False)
        
        # Alerts section
        alerts_title = ctk.CTkLabel(
            status_frame, 
            text="ALERTS & STATUS", 
            font=ctk.CTkFont(size=16, weight="bold")
        )
        alerts_title.pack(pady=(10, 5))
        
        # Alerts display
        self.alerts_display = ctk.CTkTextbox(
            status_frame,
            height=80,
            font=ctk.CTkFont(size=11, family="Consolas")
        )
        self.alerts_display.pack(fill="x", padx=10, pady=(0, 10))
        
        # Statistics
        stats_frame = ctk.CTkFrame(status_frame)
        stats_frame.pack(fill="x", padx=10, pady=(0, 10))
        
        self.stats_labels = {}
        stats = ["Active Cameras", "Total Alerts", "System Uptime", "FPS"]
        
        for i, stat in enumerate(stats):
            label = ctk.CTkLabel(
                stats_frame,
                text=f"{stat}: 0",
                font=ctk.CTkFont(size=12)
            )
            label.pack(side="left", padx=10)
            self.stats_labels[stat] = label
            
    def add_camera_dialog(self):
        """Show add camera dialog"""
        dialog = ctk.CTkInputDialog(
            text="Enter camera ID (0 for default webcam, or IP address):",
            title="Add Camera"
        )
        camera_input = dialog.get_input()
        
        if camera_input:
            try:
                camera_id = int(camera_input) if camera_input.isdigit() else camera_input
                camera_name = f"Camera {len(self.cameras) + 1}"
                self.add_camera(camera_id, camera_name)
            except ValueError:
                messagebox.showerror("Error", "Invalid camera ID")
                
    def add_camera(self, camera_id, name):
        """Add a new camera feed"""
        camera = CameraFeed(camera_id, name)
        
        if camera.start():
            self.cameras[camera_id] = camera
            self.active_cameras.append(camera_id)
            self.create_camera_widget(camera)
            self.update_stats()
            self.log_alert(f"Camera {name} ({camera_id}) added successfully")
        else:
            messagebox.showerror("Error", f"Failed to start camera {camera_id}")
            
    def create_camera_widget(self, camera):
        """Create a camera widget"""
        # Remove no cameras label if it exists
        if hasattr(self, 'no_cameras_label'):
            self.no_cameras_label.destroy()
            delattr(self, 'no_cameras_label')
            
        # Camera frame
        cam_frame = ctk.CTkFrame(self.feeds_container)
        cam_frame.pack(fill="x", pady=5)
        
        # Camera header
        header_frame = ctk.CTkFrame(cam_frame)
        header_frame.pack(fill="x", padx=5, pady=5)
        
        # Camera name and controls
        name_label = ctk.CTkLabel(
            header_frame,
            text=camera.name,
            font=ctk.CTkFont(size=14, weight="bold")
        )
        name_label.pack(side="left", padx=10)
        
        # Camera controls
        controls_frame = ctk.CTkFrame(header_frame)
        controls_frame.pack(side="right", padx=10)
        
        # Remove camera button
        remove_btn = ctk.CTkButton(
            controls_frame,
            text="Remove",
            command=lambda: self.remove_camera(camera.camera_id),
            width=60,
            height=25,
            font=ctk.CTkFont(size=10)
        )
        remove_btn.pack(side="right", padx=2)
        
        # Camera feed display
        feed_frame = ctk.CTkFrame(cam_frame)
        feed_frame.pack(fill="x", padx=5, pady=(0, 5))
        
        # Video label
        video_label = ctk.CTkLabel(
            feed_frame,
            text="Loading...",
            width=640,
            height=360
        )
        video_label.pack(pady=10)
        
        # Store references
        camera.widget = cam_frame
        camera.video_label = video_label
        
        # Start video update
        self.update_camera_feed(camera)
        
    def update_camera_feed(self, camera):
        """Update camera feed display"""
        if camera.is_active and camera.frame is not None:
            # Convert frame to PIL Image
            frame_rgb = cv2.cvtColor(camera.frame, cv2.COLOR_BGR2RGB)
            pil_image = Image.fromarray(frame_rgb)
            
            # Resize for display
            pil_image = pil_image.resize((640, 360), Image.Resampling.LANCZOS)
            
            # Convert to PhotoImage
            photo = ImageTk.PhotoImage(pil_image)
            
            # Update label
            camera.video_label.configure(image=photo)
            camera.video_label.image = photo  # Keep reference
            
        # Schedule next update
        if camera.is_active:
            self.root.after(33, lambda: self.update_camera_feed(camera))  # ~30 FPS
            
    def remove_camera(self, camera_id):
        """Remove a camera feed"""
        if camera_id in self.cameras:
            camera = self.cameras[camera_id]
            camera.stop()
            camera.widget.destroy()
            del self.cameras[camera_id]
            if camera_id in self.active_cameras:
                self.active_cameras.remove(camera_id)
            self.update_stats()
            self.log_alert(f"Camera {camera.name} removed")
            
    def toggle_master_system(self):
        """Toggle master system on/off"""
        self.system_running = self.master_switch.get()
        
        if self.system_running:
            self.status_indicator.configure(
                text="● SYSTEM ONLINE",
                text_color="#51cf66"
            )
            self.log_alert("System activated")
        else:
            self.status_indicator.configure(
                text="● SYSTEM OFFLINE",
                text_color="#ff6b6b"
            )
            self.log_alert("System deactivated")
            
    def update_sensitivity(self, value):
        """Update detection sensitivity"""
        sensitivity = float(value)
        self.log_alert(f"Detection sensitivity set to {sensitivity:.1f}")
        
    def log_alert(self, message):
        """Log an alert message"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        alert_text = f"[{timestamp}] {message}\n"
        
        self.alerts_history.append(alert_text)
        
        # Keep only last 50 alerts
        if len(self.alerts_history) > 50:
            self.alerts_history = self.alerts_history[-50:]
            
        # Update display
        self.alerts_display.delete("1.0", "end")
        self.alerts_display.insert("1.0", "".join(self.alerts_history))
        
    def update_stats(self):
        """Update statistics display"""
        self.stats_labels["Active Cameras"].configure(text=f"Active Cameras: {len(self.active_cameras)}")
        self.stats_labels["Total Alerts"].configure(text=f"Total Alerts: {len(self.alerts_history)}")
        
    def update_time(self):
        """Update time display"""
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.time_label.configure(text=current_time)
        self.root.after(1000, self.update_time)
        
    def export_settings(self):
        """Export system settings"""
        settings = {
            "cameras": {str(cam_id): cam.name for cam_id, cam in self.cameras.items()},
            "detection_settings": {
                "fall_detection": self.fall_detection.get(),
                "crowd_monitoring": self.crowd_monitoring.get(),
                "violence_detection": self.violence_detection.get(),
                "anomaly_detection": self.anomaly_detection.get(),
                "sensitivity": self.sensitivity_slider.get()
            }
        }
        
        try:
            with open("campus_safety_settings.json", "w") as f:
                json.dump(settings, f, indent=2)
            self.log_alert("Settings exported successfully")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to export settings: {e}")
            
    def import_settings(self):
        """Import system settings"""
        try:
            with open("campus_safety_settings.json", "r") as f:
                settings = json.load(f)
                
            # Import cameras
            for cam_id_str, cam_name in settings.get("cameras", {}).items():
                cam_id = int(cam_id_str) if cam_id_str.isdigit() else cam_id_str
                if cam_id not in self.cameras:
                    self.add_camera(cam_id, cam_name)
                    
            # Import detection settings
            detection_settings = settings.get("detection_settings", {})
            if detection_settings.get("fall_detection"):
                self.fall_detection.select()
            if detection_settings.get("crowd_monitoring"):
                self.crowd_monitoring.select()
            if detection_settings.get("violence_detection"):
                self.violence_detection.select()
            if detection_settings.get("anomaly_detection"):
                self.anomaly_detection.select()
                
            sensitivity = detection_settings.get("sensitivity", 0.7)
            self.sensitivity_slider.set(sensitivity)
            
            self.log_alert("Settings imported successfully")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to import settings: {e}")
            
    def load_settings(self):
        """Load settings on startup"""
        if os.path.exists("campus_safety_settings.json"):
            self.import_settings()
            
    def run(self):
        """Run the application"""
        self.root.mainloop()
        
    def cleanup(self):
        """Cleanup on exit"""
        for camera in self.cameras.values():
            camera.stop()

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
