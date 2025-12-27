#!/usr/bin/env python3

import sys
import os
sys.path.append(os.path.dirname(__file__))
sys.path.append('/home/adjie/.local/lib/python3.10/site-packages')

from src.fsm import FSM
from src.db import DatabaseManager
from src.audio import AudioManager

def test_conversation():
    """Test conversation and pronunciation."""
    db = DatabaseManager()
    audio = AudioManager()
    fsm = FSM(db, audio)

    print("Initial state:", fsm.get_current_state())

    # Start session
    fsm.start_session()
    print("After start:", fsm.get_current_state())

    # Simulate processing
    fsm.process_audio()
    print("After processing:", fsm.get_current_state())

    # Simulate another round
    fsm.process_input("hello", 0.9)
    print("After good input:", fsm.get_current_state())

    fsm.process_input("hel", 0.4)
    print("After bad input:", fsm.get_current_state())

if __name__ == "__main__":
    test_conversation()