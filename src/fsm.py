import threading
import time
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

try:
    import pyttsx3
    TTS_AVAILABLE = True
except Exception:
    TTS_AVAILABLE = False

from src.stt import STTManager, PronunciationScorer
from src.conversation import ConversationManager

class FSM:
    # States from State Machine doc
    IDLE = 'IDLE'
    GREETING = 'GREETING'
    PRACTICE_INIT = 'PRACTICE_INIT'
    LISTENING = 'LISTENING'
    PROCESSING = 'PROCESSING'
    RESPOND = 'RESPOND'
    FEEDBACK = 'FEEDBACK'
    PROMPT_REPEAT = 'PROMPT_REPEAT'
    SESSION_WRAP = 'SESSION_WRAP'

    def __init__(self, db_manager, audio_manager):
        self.current_state = self.IDLE
        self.db = db_manager
        self.audio = audio_manager
        self.tts_engine = None
        if TTS_AVAILABLE:
            try:
                self.tts_engine = pyttsx3.init()
            except Exception:
                self.tts_engine = None
        self.stt = STTManager()
        self.scorer = PronunciationScorer()
        self.conversation = ConversationManager()
        self.last_expected = ""
        self.session_timer = None
        self.listen_timeout = 5  # seconds
        self.session_duration = 300  # 5 minutes
        self.voice_commands = {
            "stop": self.stop_session,
            "let’s keep going": self.extend_session,
            "repeat please": self.repeat_prompt
        }

    def start_session(self):
        """Start a new session."""
        self.current_state = self.GREETING
        self.play_greeting()
        self.start_session_timer()

    def say(self, text):
        """Say text using TTS or print."""
        if self.tts_engine:
            self.tts_engine.say(text)
            self.tts_engine.runAndWait()
        else:
            print(f"TTS: {text}")

    def play_greeting(self):
        """Play greeting message."""
        self.say("Hi! I’m your language buddy. Let’s practice English!")
        self.transition_to(self.PRACTICE_INIT)

    def start_session_timer(self):
        """Start the session timer."""
        self.session_timer = threading.Timer(self.session_duration, self.end_session)
        self.session_timer.start()

    def extend_session(self):
        """Extend session by 5 minutes."""
        if self.session_timer:
            self.session_timer.cancel()
        self.session_duration += 300
        self.start_session_timer()

    def stop_session(self):
        """Stop the session."""
        if self.session_timer:
            self.session_timer.cancel()
        self.transition_to(self.SESSION_WRAP)

    def repeat_prompt(self):
        """Repeat the last prompt."""
        # Placeholder: implement based on last prompt
        pass

    def transition_to(self, new_state):
        """Transition to a new state."""
        logging.info(f"Transitioning from {self.current_state} to {new_state}")
        self.current_state = new_state
        if new_state == self.PRACTICE_INIT:
            self.handle_practice_init()
        elif new_state == self.LISTENING:
            self.handle_listening()
        elif new_state == self.PROCESSING:
            self.process_audio()
        elif new_state == self.RESPOND:
            self.handle_respond()
        elif new_state == self.FEEDBACK:
            self.handle_feedback()
        elif new_state == self.PROMPT_REPEAT:
            self.handle_prompt_repeat()
        elif new_state == self.SESSION_WRAP:
            self.handle_session_wrap()

    def handle_practice_init(self):
        """Handle practice init state."""
        prompt, expected = self.conversation.get_next_prompt()
        self.last_expected = expected
        self.say(prompt)
        self.transition_to(self.LISTENING)

    def handle_listening(self):
        """Handle listening state."""
        # Start recording for listen_timeout
        audio_data = self.audio.start_recording(duration=self.listen_timeout)
        self.audio_data = audio_data  # Store for processing
        self.transition_to(self.PROCESSING)

    def handle_respond(self):
        """Handle respond state."""
        self.say("Good job!")
        self.transition_to(self.LISTENING)

    def handle_feedback(self):
        """Handle feedback state."""
        self.say("Good try, let's practice that sound.")
        self.transition_to(self.LISTENING)

    def handle_prompt_repeat(self):
        """Handle prompt repeat state."""
        self.say("That's okay, let's try again.")
        self.transition_to(self.LISTENING)

    def handle_session_wrap(self):
        """Handle session wrap."""
        self.say("Great job today! You practiced a lot.")
        self.current_state = self.IDLE

    def end_session(self):
        """End session due to timer."""
        logging.info("Session ended due to timer.")
        self.stop_session()

    def process_audio(self):
        """Process recorded audio in PROCESSING state."""
        if hasattr(self, 'audio_data'):
            text, confidence = self.stt.transcribe(self.audio_data)
            score = self.scorer.score(text, self.last_expected)
            feedback = self.scorer.get_feedback(text, self.last_expected, score)
            self.say(feedback)
            # Log utterance
            session_id = 1  # Placeholder, in real use from DB
            self.db.log_utterance(session_id, self.last_expected, text, confidence, score < 0.75)
            if score < 0.5:
                self.transition_to(self.PROMPT_REPEAT)
            elif score < 0.75:
                self.transition_to(self.FEEDBACK)
            else:
                self.transition_to(self.RESPOND)

    def process_input(self, text, confidence=0.8):
        """Process user input (for testing or manual)."""
        if text.lower() in self.voice_commands:
            self.voice_commands[text.lower()]()
        else:
            # Normal conversation logic
            if self.current_state == self.PROCESSING:
                score = self.scorer.score(text, self.last_expected)
                if score < 0.5:
                    self.transition_to(self.PROMPT_REPEAT)
                elif score < 0.75:
                    self.transition_to(self.FEEDBACK)
                else:
                    self.transition_to(self.RESPOND)

    def get_current_state(self):
        return self.current_state