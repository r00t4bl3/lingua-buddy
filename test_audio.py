#!/usr/bin/env python3

import sys
import os
sys.path.append(os.path.dirname(__file__))
sys.path.append('/home/adjie/.local/lib/python3.10/site-packages')

from src.audio import AudioManager

def test_audio_io():
    """Test basic audio recording and playback."""
    manager = AudioManager()
    print("Recording for 2 seconds...")
    audio_data = manager.start_recording(duration=2)
    manager.stop_recording()
    print("Playback recorded audio...")
    manager.play_audio(audio_data)
    print("Audio I/O test completed.")

if __name__ == "__main__":
    test_audio_io()