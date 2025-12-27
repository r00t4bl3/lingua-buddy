import json
import os

class STTManager:
    def __init__(self, model_path=None):
        self.model_path = model_path or "models/vosk-en"
        self.model_loaded = False
        try:
            # Mock: assume Vosk is available
            import vosk
            self.recognizer = vosk.KaldiRecognizer(vosk.Model(self.model_path), 16000)
            self.model_loaded = True
        except Exception:
            self.model_loaded = False
            print("Vosk model not loaded, using mock STT.")

    def transcribe(self, audio_data):
        """Transcribe audio data to text and confidence."""
        if self.model_loaded:
            # Real Vosk transcription
            if self.recognizer.AcceptWaveform(audio_data):
                result = json.loads(self.recognizer.Result())
                text = result.get("text", "")
                confidence = result.get("confidence", 0.5)
            else:
                result = json.loads(self.recognizer.PartialResult())
                text = result.get("partial", "")
                confidence = 0.5  # Partial, lower confidence
        else:
            # Mock transcription - high confidence for demo
            import random
            text = "mock transcription"
            confidence = random.uniform(0.8, 1.0)
        return text, confidence

class PronunciationScorer:
    def __init__(self):
        pass

    def score(self, spoken_text, expected_text):
        """Simple scoring: similarity ratio."""
        from difflib import SequenceMatcher
        ratio = SequenceMatcher(None, spoken_text.lower(), expected_text.lower()).ratio()
        return ratio

    def get_feedback(self, spoken_text, expected_text, score):
        """Generate feedback based on score."""
        if score >= 0.75:
            return "Great job!"
        elif score >= 0.5:
            return f"Good try! You said '{spoken_text}', expected '{expected_text}'. Let's practice."
        else:
            return f"That's okay, try again. Expected: '{expected_text}'."