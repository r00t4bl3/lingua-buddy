#!/usr/bin/env python3

import sys
import os
sys.path.insert(0, '/home/adjie/.local/lib/python3.10/site-packages')
sys.path.append(os.path.dirname(__file__))

from src.fsm import FSM
from src.db import DatabaseManager
from src.audio import AudioManager

def test_end_to_end():
    """End-to-end test: Simulate full session."""
    db = DatabaseManager(':memory:')
    audio = AudioManager()
    fsm = FSM(db, audio)

    print("Starting end-to-end test...")

    # Simulate wake word
    fsm.start_session()
    print(f"State: {fsm.current_state}")

    # Simulate practice init and listening
    fsm.transition_to('PRACTICE_INIT')
    fsm.transition_to('LISTENING')
    fsm.transition_to('PROCESSING')

    # Simulate processing (mock audio)
    fsm.process_audio()
    print(f"After processing: {fsm.current_state}")

    # Simulate response and continue
    if fsm.current_state == 'RESPOND':
        fsm.handle_respond()
        print(f"After respond: {fsm.current_state}")

    # End session
    fsm.process_input('stop')
    print(f"Final state: {fsm.current_state}")

    print("End-to-end test completed successfully.")

if __name__ == "__main__":
    test_end_to_end()