#!/usr/bin/env python3
"""
JusticeAI Pakistan - Legal Analysis Application
Run this script to start the Streamlit application.
"""

import subprocess
import sys
import os

def install_requirements():
    """Install required packages if not already installed."""
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ All requirements installed successfully!")
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing requirements: {e}")
        return False
    return True

def run_streamlit():
    """Run the Streamlit application."""
    try:
        subprocess.run([sys.executable, "-m", "streamlit", "run", "fro.py", "--server.port", "8501"])
    except KeyboardInterrupt:
        print("\n👋 Application stopped by user")
    except Exception as e:
        print(f"❌ Error running Streamlit: {e}")

if __name__ == "__main__":
    print("🚀 Starting JusticeAI Pakistan...")
    print("📦 Installing requirements...")
    
    if install_requirements():
        print("🌐 Starting web application...")
        print("📱 Open your browser and go to: http://localhost:8501")
        run_streamlit()
    else:
        print("❌ Failed to install requirements. Please check your Python environment.")
