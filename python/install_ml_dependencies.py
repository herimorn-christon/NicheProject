#!/usr/bin/env python3
"""
Install ML dependencies for the CNN-based content generator
Production-ready machine learning setup
"""

import subprocess
import sys
import os

def install_package(package):
    """Install a package using pip"""
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])
        print(f"✅ Successfully installed {package}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install {package}: {e}")
        return False

def main():
    print("🚀 Installing ML dependencies for CNN Content Generator...")
    print("=" * 60)
    
    # Core ML packages
    packages = [
        "tensorflow>=2.13.0",
        "numpy>=1.21.0", 
        "scikit-learn>=1.3.0",
        "nltk>=3.8",
        "pandas>=1.5.0",
        "matplotlib>=3.5.0",
        "seaborn>=0.11.0",
        "transformers>=4.21.0",
        "torch>=1.12.0",
        "torchvision>=0.13.0"
    ]
    
    successful_installs = 0
    total_packages = len(packages)
    
    for package in packages:
        print(f"\n📦 Installing {package}...")
        if install_package(package):
            successful_installs += 1
    
    print("\n" + "=" * 60)
    print(f"📊 Installation Summary:")
    print(f"✅ Successful: {successful_installs}/{total_packages}")
    print(f"❌ Failed: {total_packages - successful_installs}/{total_packages}")
    
    if successful_installs == total_packages:
        print("\n🎉 All ML dependencies installed successfully!")
        print("🔥 Ready for production-grade CNN content generation!")
        
        # Download NLTK data
        print("\n📚 Downloading NLTK data...")
        try:
            import nltk
            nltk.download('punkt', quiet=True)
            nltk.download('stopwords', quiet=True)
            nltk.download('wordnet', quiet=True)
            nltk.download('averaged_perceptron_tagger', quiet=True)
            print("✅ NLTK data downloaded successfully!")
        except Exception as e:
            print(f"⚠️ NLTK data download failed: {e}")
    else:
        print("\n⚠️ Some packages failed to install. Please check your Python environment.")
        return False
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)