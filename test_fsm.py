#!/usr/bin/env python3

import sys
import os
sys.path.append(os.path.dirname(__file__))
sys.path.append('/home/adjie/.local/lib/python3.10/site-packages')

from src.fsm import FSM
from src.db import DatabaseManager
from src.audio import AudioManager

def test_fsm():
    """Test FSM state transitions."""
    db = DatabaseManager()
    audio = AudioManager()
    fsm = FSM(db, audio)

    print("Initial state:", fsm.get_current_state())

    # Simulate wake word
    fsm.start_session()
    print("After start:", fsm.get_current_state())

    # Simulate good input
    fsm.process_input("hello", 0.9)
    print("After good input:", fsm.get_current_state())

    # Simulate bad input
    fsm.process_input("hel", 0.3)
    print("After bad input:", fsm.get_current_state())

    # Simulate feedback needed
    fsm.process_input("helo", 0.6)
    print("After feedback input:", fsm.get_current_state())

    # Simulate stop
    fsm.process_input("stop")
    print("After stop:", fsm.get_current_state())

if __name__ == "__main__":
    test_fsm()