#!/usr/bin/env python3
"""
Setup script for Whisper Transcription Server
Installs required dependencies and downloads Whisper models
"""

import subprocess
import sys
import os
import pkg_resources

def install_package(package):
    """Install a package using pip"""
    subprocess.check_call([sys.executable, "-m", "pip", "install", package])

def check_and_install_requirements():
    """Check and install required packages"""
    requirements = [
        "openai-whisper",
        "torch",
        "torchaudio", 
        "flask",
        "flask-socketio",
        "numpy",
        "scipy"
    ]

    print("Checking and installing required packages...")

    for package in requirements:
        try:
            pkg_resources.get_distribution(package)
            print(f"✓ {package} is already installed")
        except pkg_resources.DistributionNotFound:
            print(f"Installing {package}...")
            install_package(package)
            print(f"✓ {package} installed successfully")

def download_whisper_models():
    """Download Whisper models"""
    import whisper

    models = ["tiny", "base", "small"]
    print("\nDownloading Whisper models...")

    for model in models:
        try:
            print(f"Downloading {model} model...")
            whisper.load_model(model)
            print(f"✓ {model} model downloaded successfully")
        except Exception as e:
            print(f"✗ Error downloading {model} model: {e}")

def main():
    print("Whisper Transcription Server Setup")
    print("=" * 40)

    try:
        # Install requirements
        check_and_install_requirements()

        # Download models
        download_whisper_models()

        print("\n" + "=" * 40)
        print("Setup completed successfully!")
        print("\nTo start the server, run:")
        print("python server.py")

    except Exception as e:
        print(f"\nSetup failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()