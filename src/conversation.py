import json
import os

class ConversationManager:
    def __init__(self, script_file='data/scripts.json'):
        with open(script_file, 'r') as f:
            self.scripts = json.load(f)
        self.current_mode = 'repeat_after_me'
        self.current_index = 0

    def get_next_prompt(self):
        """Get the next prompt for the current mode."""
        mode_scripts = self.scripts.get(self.current_mode, [])
        if self.current_index >= len(mode_scripts):
            self.current_index = 0  # Loop back
        prompt = mode_scripts[self.current_index]['prompt']
        expected = mode_scripts[self.current_index]['expected']
        self.current_index += 1
        return prompt, expected

    def switch_mode(self, mode):
        """Switch to a different mode."""
        if mode in self.scripts:
            self.current_mode = mode
            self.current_index = 0