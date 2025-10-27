"""
Campus Safety System - UI Launcher
Launch the futuristic UI interface for the Campus Safety System
"""
import sys
import os
import subprocess
from pathlib import Path

def check_dependencies():
    """Check if all required dependencies are installed"""
    required_packages = [
        'customtkinter',
        'opencv-python',
        'ultralytics',
        'numpy',
        'torch',
        'pillow',
        'psutil'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package.replace('-', '_'))
        except ImportError:
            missing_packages.append(package)
    
    return missing_packages

def install_dependencies():
    """Install missing dependencies"""
    print("Installing missing dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✓ Dependencies installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False

def launch_ui():
    """Launch the UI application"""
    print("🚀 Launching Campus Safety System UI...")
    
    # Check if enhanced UI exists
    if os.path.exists("ui_enhanced.py"):
        print("📱 Starting Enhanced UI...")
        try:
            import ui_enhanced
            ui_enhanced.main()
        except Exception as e:
            print(f"❌ Failed to launch enhanced UI: {e}")
            print("🔄 Falling back to basic UI...")
            try:
                import ui_main
                ui_main.main()
            except Exception as e2:
                print(f"❌ Failed to launch basic UI: {e2}")
                return False
    elif os.path.exists("ui_main.py"):
        print("📱 Starting Basic UI...")
        try:
            import ui_main
            ui_main.main()
        except Exception as e:
            print(f"❌ Failed to launch UI: {e}")
            return False
    else:
        print("❌ No UI files found!")
        return False
    
    return True

def main():
    """Main launcher function"""
    print("=" * 60)
    print("CAMPUS SAFETY SYSTEM - UI LAUNCHER")
    print("=" * 60)
    print("Futuristic AI-Powered Surveillance Interface")
    print("=" * 60)
    
    # Check dependencies
    print("🔍 Checking dependencies...")
    missing = check_dependencies()
    
    if missing:
        print(f"⚠️  Missing packages: {', '.join(missing)}")
        response = input("Would you like to install them automatically? (y/n): ")
        
        if response.lower() in ['y', 'yes']:
            if not install_dependencies():
                print("❌ Installation failed. Please install manually:")
                print(f"pip install {' '.join(missing)}")
                return
        else:
            print("❌ Cannot proceed without required dependencies.")
            return
    else:
        print("✓ All dependencies are installed!")
    
    # Launch UI
    print("\n" + "=" * 60)
    if launch_ui():
        print("✓ UI launched successfully!")
    else:
        print("❌ Failed to launch UI!")
        print("\nTroubleshooting:")
        print("1. Make sure all dependencies are installed")
        print("2. Check if camera is available")
        print("3. Run 'python demo.py' to test the system")
        print("4. Check the logs for detailed error messages")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n👋 Goodbye!")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        print("Please check the error and try again.")
