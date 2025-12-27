#!/usr/bin/env python3

import sys
import os
import time
sys.path.append(os.path.dirname(__file__))
sys.path.append('/home/adjie/.local/lib/python3.10/site-packages')
# /home/adjie/.local/lib/python3.10/site-packages/openwakeword/resources/models/embedding_model.tflite

try:
    from openwakeword import Model
    openwakeword_available = True
except ImportError:
    openwakeword_available = False

try:
    import sounddevice as sd
    import numpy as np
    audio_available = True
except ImportError:
    audio_available = False

def test_wake_word():
    """Test wake word detection."""
    if not openwakeword_available:
        print("OpenWakeWord not installed.")
        return False
    if not audio_available:
        print("Audio libraries not available.")
        return False
    try:
        model = Model(wakeword_models=["hey_jarvis_v0.1.tflite"])
        print("OpenWakeWord model loaded successfully.")
        print("Testing real microphone wake detection...")
        print("Say 'Hey Jarvis' to test wake word (listening for 10 seconds)...")
        
        # Record audio for 10 seconds
        sample_rate = 16000
        duration = 10  # seconds
        audio = sd.rec(int(duration * sample_rate), samplerate=sample_rate, channels=1, dtype='float32')
        sd.wait()
        audio = np.squeeze(audio)
        
        # Predict wake word
        predictions = model.predict(audio)
        wake_scores = predictions.get("hey_jarvis_v0.1", [])
        if wake_scores and max(wake_scores) > 0.5:  # threshold
            print("Wake word detected!")
            return True
        else:
            print("Wake word not detected.")
            return False
    except Exception as e:
        print(f"Wake word test failed: {e}")
        return False

if __name__ == "__main__":
    test_wake_word()