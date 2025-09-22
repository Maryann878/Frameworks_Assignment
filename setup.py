#!/usr/bin/env python3
"""
Setup script for CORD-19 Research Explorer
This script helps set up the project environment and dependencies.
"""

import subprocess
import sys
import os
from pathlib import Path

def install_requirements():
    """Install required packages from requirements.txt"""
    print("📦 Installing required packages...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ All packages installed successfully!")
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing packages: {e}")
        return False
    return True

def check_data_files():
    """Check if data files exist"""
    data_dir = Path("data")
    metadata_file = data_dir / "metadata.csv"
    clean_metadata_file = data_dir / "clean_metadata.csv"
    
    print("🔍 Checking data files...")
    
    if not data_dir.exists():
        print("❌ Data directory not found!")
        return False
    
    if not metadata_file.exists():
        print("❌ metadata.csv not found in data/ directory!")
        print("📥 Please download the CORD-19 dataset from:")
        print("   https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge")
        print("   and place metadata.csv in the data/ directory")
        return False
    
    if not clean_metadata_file.exists():
        print("🧹 Cleaned data not found. Running data cleaning...")
        try:
            from src.cleaning import clean_basic
            import pandas as pd
            
            print("📊 Loading raw data...")
            df = pd.read_csv(metadata_file, low_memory=False)
            print(f"📈 Raw data shape: {df.shape}")
            
            print("🧹 Cleaning data...")
            df_clean = clean_basic(df)
            print(f"✨ Clean data shape: {df_clean.shape}")
            
            print("💾 Saving cleaned data...")
            df_clean.to_csv(clean_metadata_file, index=False)
            print("✅ Data cleaning completed!")
            
        except Exception as e:
            print(f"❌ Error during data cleaning: {e}")
            return False
    
    print("✅ Data files are ready!")
    return True

def test_imports():
    """Test if all required packages can be imported"""
    print("🧪 Testing package imports...")
    
    required_packages = [
        'pandas',
        'matplotlib',
        'seaborn',
        'streamlit',
        'plotly',
        'wordcloud',
        'numpy'
    ]
    
    failed_imports = []
    
    for package in required_packages:
        try:
            __import__(package)
            print(f"✅ {package}")
        except ImportError:
            print(f"❌ {package}")
            failed_imports.append(package)
    
    if failed_imports:
        print(f"\n❌ Failed to import: {', '.join(failed_imports)}")
        print("Please install missing packages manually:")
        for package in failed_imports:
            print(f"   pip install {package}")
        return False
    
    print("✅ All packages imported successfully!")
    return True

def main():
    """Main setup function"""
    print("🚀 Setting up CORD-19 Research Explorer...")
    print("=" * 50)
    
    # Check Python version
    if sys.version_info < (3, 7):
        print("❌ Python 3.7+ is required!")
        print(f"Current version: {sys.version}")
        return False
    
    print(f"✅ Python version: {sys.version}")
    
    # Install requirements
    if not install_requirements():
        return False
    
    # Test imports
    if not test_imports():
        return False
    
    # Check data files
    if not check_data_files():
        return False
    
    print("\n🎉 Setup completed successfully!")
    print("\n📚 Next steps:")
    print("1. Run the Jupyter notebook: jupyter notebook notebooks/exploration.ipynb")
    print("2. Launch the Streamlit app: streamlit run app/app.py")
    print("3. Open your browser to http://localhost:8501")
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
