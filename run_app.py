#!/usr/bin/env python3
"""
Simple script to run the CORD-19 Research Explorer Streamlit app
"""

import subprocess
import sys
import os
from pathlib import Path

def main():
    """Run the Streamlit application"""
    print("🚀 Starting CORD-19 Research Explorer...")
    
    # Check if we're in the right directory
    if not Path("app/app.py").exists():
        print("❌ app/app.py not found!")
        print("Please run this script from the project root directory.")
        return False
    
    # Check if cleaned data exists
    if not Path("data/clean_metadata.csv").exists():
        print("❌ Cleaned data not found!")
        print("Please run: python setup.py")
        return False
    
    try:
        print("🌐 Launching Streamlit app...")
        print("📱 The app will open in your browser at http://localhost:8501")
        print("🛑 Press Ctrl+C to stop the app")
        
        # Run streamlit
        subprocess.run([
            sys.executable, "-m", "streamlit", "run", 
            "app/app.py",
            "--server.port", "8501",
            "--server.address", "localhost"
        ])
        
    except KeyboardInterrupt:
        print("\n👋 App stopped by user")
    except Exception as e:
        print(f"❌ Error running app: {e}")
        return False
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
