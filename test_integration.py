#!/usr/bin/env python3

import sys
import os
sys.path.insert(0, '/home/adjie/.local/lib/python3.10/site-packages')
sys.path.append(os.path.dirname(__file__))

from src.fsm import FSM
from src.db import DatabaseManager
from src.audio import AudioManager

def test_integration():
    """Integration test: Full FSM flow with mock inputs."""
    db = DatabaseManager(':memory:')
    audio = AudioManager()
    fsm = FSM(db, audio)

    # Start session
    fsm.start_session()
    assert fsm.current_state == 'GREETING'

    # Simulate prompt init
    fsm.transition_to('PRACTICE_INIT')
    assert fsm.current_state == 'PRACTICE_INIT'

    # Simulate listening and processing
    fsm.transition_to('LISTENING')
    fsm.transition_to('PROCESSING')
    fsm.process_audio()  # Mock processing
    # Should transition to RESPOND or FEEDBACK based on mock

    print("Integration test passed: FSM flows correctly.")

if __name__ == "__main__":
    test_integration()