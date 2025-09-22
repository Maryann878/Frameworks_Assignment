#!/usr/bin/env python3
"""
Test script to verify all dependencies are working correctly
"""

def test_imports():
    """Test all required imports"""
    print("🧪 Testing all required imports...")
    
    try:
        import pandas as pd
        print("✅ pandas")
    except ImportError as e:
        print(f"❌ pandas: {e}")
        return False
    
    try:
        import matplotlib.pyplot as plt
        print("✅ matplotlib")
    except ImportError as e:
        print(f"❌ matplotlib: {e}")
        return False
    
    try:
        import seaborn as sns
        print("✅ seaborn")
    except ImportError as e:
        print(f"❌ seaborn: {e}")
        return False
    
    try:
        import streamlit as st
        print("✅ streamlit")
    except ImportError as e:
        print(f"❌ streamlit: {e}")
        return False
    
    try:
        import plotly.express as px
        import plotly.graph_objects as go
        print("✅ plotly")
    except ImportError as e:
        print(f"❌ plotly: {e}")
        return False
    
    try:
        from wordcloud import WordCloud
        print("✅ wordcloud")
    except ImportError as e:
        print(f"❌ wordcloud: {e}")
        return False
    
    try:
        import numpy as np
        print("✅ numpy")
    except ImportError as e:
        print(f"❌ numpy: {e}")
        return False
    
    return True

def test_data_loading():
    """Test data loading functionality"""
    print("\n📊 Testing data loading...")
    
    try:
        import pandas as pd
        import sys
        from pathlib import Path
        
        # Check if data files exist
        data_dir = Path("data")
        metadata_file = data_dir / "metadata.csv"
        clean_metadata_file = data_dir / "clean_metadata.csv"
        
        if not metadata_file.exists():
            print("❌ metadata.csv not found")
            return False
        
        # Try loading the data
        df = pd.read_csv(metadata_file, low_memory=False)
        print(f"✅ Loaded metadata.csv: {df.shape[0]:,} rows, {df.shape[1]} columns")
        
        if clean_metadata_file.exists():
            df_clean = pd.read_csv(clean_metadata_file, low_memory=False)
            print(f"✅ Loaded clean_metadata.csv: {df_clean.shape[0]:,} rows, {df_clean.shape[1]} columns")
        else:
            print("⚠️ clean_metadata.csv not found - will be created when needed")
        
        return True
        
    except Exception as e:
        print(f"❌ Data loading error: {e}")
        return False

def test_cleaning_module():
    """Test the cleaning module"""
    print("\n🧹 Testing cleaning module...")
    
    try:
        import sys
        from pathlib import Path
        sys.path.append('src')
        from cleaning import clean_basic
        print("✅ Cleaning module imported successfully")
        return True
    except Exception as e:
        print(f"❌ Cleaning module error: {e}")
        return False

def main():
    """Run all tests"""
    print("🚀 Testing CORD-19 Research Explorer Setup")
    print("=" * 50)
    
    # Test imports
    if not test_imports():
        print("\n❌ Import tests failed!")
        return False
    
    # Test data loading
    if not test_data_loading():
        print("\n❌ Data loading tests failed!")
        return False
    
    # Test cleaning module
    if not test_cleaning_module():
        print("\n❌ Cleaning module tests failed!")
        return False
    
    print("\n🎉 All tests passed! Your setup is ready!")
    print("\n📚 Next steps:")
    print("1. Run the Jupyter notebook: jupyter notebook notebooks/exploration.ipynb")
    print("2. Launch the Streamlit app: streamlit run app/app.py")
    print("3. Or use the helper script: python run_app.py")
    
    return True

if __name__ == "__main__":
    success = main()
    exit(0 if success else 1)
