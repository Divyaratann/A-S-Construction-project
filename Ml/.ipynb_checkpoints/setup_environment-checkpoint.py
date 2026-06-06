#!/usr/bin/env python3
"""
Setup script to install required dependencies for Sales Forecasting Analysis
"""

import subprocess
import sys

def install_package(package):
    """Install a package using pip"""
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])
        print(f"[SUCCESS] Installed {package}")
        return True
    except subprocess.CalledProcessError:
        print(f"[ERROR] Failed to install {package}")
        return False

def main():
    print("Setting up Sales Forecasting Environment...")
    print("=" * 50)
    
    # List of required packages
    packages = [
        "pandas>=1.3.0",
        "numpy>=1.21.0", 
        "scikit-learn>=1.0.0",
        "xgboost>=1.5.0",
        "prophet>=1.1.0",
        "statsmodels>=0.13.0",
        "matplotlib>=3.5.0",
        "seaborn>=0.11.0",
        "openpyxl>=3.0.0",
        "jupyter>=1.0.0",
        "notebook>=6.4.0"
    ]
    
    print(f"Installing {len(packages)} packages...")
    print()
    
    success_count = 0
    for package in packages:
        if install_package(package):
            success_count += 1
    
    print()
    print("=" * 50)
    print(f"Installation Summary:")
    print(f"✅ Successfully installed: {success_count}/{len(packages)} packages")
    
    if success_count == len(packages):
        print("[SUCCESS] All packages installed successfully!")
        print("\nYou can now run:")
        print("  - run_sales_forecasting.py (Python script)")
        print("  - sales_forecasting_notebook.ipynb (Jupyter notebook)")
    else:
        print("[WARNING] Some packages failed to install. Please check the errors above.")
        print("You may need to install them manually or check your Python environment.")

if __name__ == "__main__":
    main()
