#!/usr/bin/env python3

import os
import subprocess
import sys

def download_vosk_model():
    """Download and extract Vosk English model."""
    print("Downloading Vosk English model...")
    url = "https://alphacephei.com/vosk/models/vosk-model-en-us-0.22.zip"
    zip_file = "vosk-model-en-us-0.22.zip"
    target_dir = "models/vosk-en"

    # Download with progress indicator
    result = subprocess.run(["wget", "--progress=bar:force", "--continue", url], text=True)
    if result.returncode != 0:
        print(f"Failed to download Vosk model.")
        return False

    # Extract with progress indicator
    result = subprocess.run(["unzip", zip_file, "-d", target_dir])
    if result.returncode != 0:
        print(f"Failed to extract Vosk model.")
        return False

    # Keep zip file to prevent re-downloading in the future
    # os.remove(zip_file)
    print("Vosk model downloaded and extracted.")
    return True

def download_openwakeword_model():
    """Download OpenWakeWord models using the built-in utility."""
    print("Downloading OpenWakeWord models...")
    try:
        import openwakeword.utils
        openwakeword.utils.download_models()
        print("OpenWakeWord models downloaded successfully.")
        return True
    except Exception as e:
        print(f"Failed to download OpenWakeWord models: {e}")
        print("Please ensure openwakeword package is installed and try again.")
        return False

def main():
    print("AI Language Buddy Model Downloader")
    print("=================================")

    # Create directories
    os.makedirs("models/vosk-en", exist_ok=True)
    os.makedirs("models/openwakeword", exist_ok=True)

    # Download models
    if download_vosk_model():
        print("Vosk model ready.")
    else:
        print("Vosk download failed.")

    download_openwakeword_model()

    print("Model download complete. Run the app with ./run.sh")

if __name__ == "__main__":
    main()