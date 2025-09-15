#!/usr/bin/env python3
"""
Setup script for the Strawberry vs Lemon Detection App
This script helps install the required dependencies properly.
"""

import subprocess
import sys
import os

def run_command(command):
    """Run a command and return the result"""
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        return result.returncode == 0, result.stdout, result.stderr
    except Exception as e:
        return False, "", str(e)

def install_package(package):
    """Install a package using pip"""
    print(f"Installing {package}...")
    success, stdout, stderr = run_command(f"pip install {package}")
    if success:
        print(f"✅ {package} installed successfully")
        return True
    else:
        print(f"❌ Failed to install {package}")
        print(f"Error: {stderr}")
        return False

def main():
    print("🍓🍋 Strawberry vs Lemon Detection App Setup")
    print("=" * 50)
    
    # Check Python version
    python_version = sys.version_info
    print(f"Python version: {python_version.major}.{python_version.minor}.{python_version.micro}")
    
    if python_version.major < 3 or (python_version.major == 3 and python_version.minor < 8):
        print("❌ Python 3.8 or higher is required")
        return False
    
    # Required packages
    packages = [
        "Flask==2.3.3",
        "Pillow==10.0.0", 
        "numpy==1.24.3",
        "Werkzeug==2.3.7",
        "onnxruntime==1.16.3"
    ]
    
    print("\nInstalling required packages...")
    failed_packages = []
    
    for package in packages:
        if not install_package(package):
            failed_packages.append(package)
    
    print("\n" + "=" * 50)
    
    if failed_packages:
        print("❌ Some packages failed to install:")
        for package in failed_packages:
            print(f"  - {package}")
        print("\nTroubleshooting:")
        print("1. Try running: pip install --upgrade pip")
        print("2. Try running: pip install --user <package_name>")
        print("3. For ONNX Runtime issues, try: pip install onnxruntime --extra-index-url https://download.pytorch.org/whl/cpu")
        return False
    else:
        print("✅ All packages installed successfully!")
        print("\nYou can now run the application:")
        print("  python app.py")
        return True

if __name__ == "__main__":
    success = main()
    if not success:
        sys.exit(1)
