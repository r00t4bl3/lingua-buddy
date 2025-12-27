try:
    import sounddevice as sd
    import numpy as np
    AUDIO_AVAILABLE = True
except (ImportError, OSError):
    AUDIO_AVAILABLE = False

class AudioManager:
    def __init__(self):
        if not AUDIO_AVAILABLE:
            print("Audio libraries not available, using mock.")
        else:
            self.rate = 16000  # Sample rate for audio processing
            sd.default.samplerate = self.rate
            sd.default.channels = 1

    def start_recording(self, duration=2):
        """Record audio for a given duration."""
        if not AUDIO_AVAILABLE:
            print(f"Mock recording for {duration} seconds...")
            return b'mock audio data'
        print(f"Recording for {duration} seconds...")
        audio_data = sd.rec(int(duration * self.rate), dtype='int16')
        sd.wait()  # Wait for recording to finish
        return audio_data.tobytes()

    def play_audio(self, audio_data):
        """Play audio data."""
        if not AUDIO_AVAILABLE:
            print("Mock playing audio...")
            return
        audio_array = np.frombuffer(audio_data, dtype='int16')
        sd.play(audio_array)
        sd.wait()  # Wait for playback to finish