import sys
import os
sys.path.insert(0, '/home/adjie/.local/lib/python3.10/site-packages')
sys.path.append(os.path.dirname(__file__))

import pytest
from src.db import DatabaseManager
from src.fsm import FSM
from src.audio import AudioManager
from src.conversation import ConversationManager
from src.stt import PronunciationScorer, STTManager

def test_database():
    db = DatabaseManager(':memory:')  # In-memory DB for testing
    db.save_setting('test_key', 'test_value')
    assert db.get_setting('test_key') == 'test_value'

def test_scorer():
    scorer = PronunciationScorer()
    score = scorer.score('hello', 'hello')
    assert score == 1.0
    feedback = scorer.get_feedback('hello', 'hello', score)
    assert 'Great job' in feedback

def test_conversation():
    manager = ConversationManager()
    prompt, expected = manager.get_next_prompt()
    assert 'Say:' in prompt
    assert expected == 'hello'

def test_audio_mock():
    audio = AudioManager()
    # Should not fail even without sounddevice
    data = audio.start_recording(1)
    assert isinstance(data, bytes)

def test_stt_mock():
    stt = STTManager()
    text, conf = stt.transcribe(b'test')
    assert isinstance(text, str)
    assert isinstance(conf, float)

def test_fsm():
    db = DatabaseManager(':memory:')
    audio = AudioManager()
    fsm = FSM(db, audio)
    assert fsm.current_state == 'IDLE'
    fsm.start_session()
    assert fsm.current_state == 'GREETING'

if __name__ == "__main__":
    pytest.main([__file__, '-v'])