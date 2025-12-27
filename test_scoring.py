#!/usr/bin/env python3

import sys
import os
sys.path.append(os.path.dirname(__file__))
sys.path.append('/home/adjie/.local/lib/python3.10/site-packages')

from src.stt import PronunciationScorer
from src.conversation import ConversationManager

def test_scorer():
    """Test pronunciation scoring."""
    scorer = PronunciationScorer()
    
    # Good match
    score = scorer.score("hello", "hello")
    feedback = scorer.get_feedback("hello", "hello", score)
    print(f"Good match - Score: {score:.2f}, Feedback: {feedback}")
    
    # Partial match
    score = scorer.score("helo", "hello")
    feedback = scorer.get_feedback("helo", "hello", score)
    print(f"Partial match - Score: {score:.2f}, Feedback: {feedback}")
    
    # Bad match
    score = scorer.score("xyz", "hello")
    feedback = scorer.get_feedback("xyz", "hello", score)
    print(f"Bad match - Score: {score:.2f}, Feedback: {feedback}")

def test_conversation():
    """Test conversation manager."""
    manager = ConversationManager()
    prompt, expected = manager.get_next_prompt()
    print(f"Prompt: {prompt}, Expected: {expected}")
    
    prompt, expected = manager.get_next_prompt()
    print(f"Next Prompt: {prompt}, Expected: {expected}")

if __name__ == "__main__":
    test_scorer()
    test_conversation()