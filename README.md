# AI Language Buddy

An AI-powered language learning companion that provides interactive voice conversations for practicing English pronunciation and vocabulary.

## Features

- **Voice Interaction**: Wake word activation ("Hey Jarvis") and natural speech recognition
- **Conversation FSM**: Guided conversations with pronunciation feedback
- **Pronunciation Scoring**: Real-time feedback on speech accuracy using similarity scoring
- **Web Interface**: Parent dashboard for monitoring progress and managing settings
- **Offline Operation**: Fully functional without internet connection

## MVP Scope

- English language support
- Deterministic conversation flows with expected responses
- Basic FSM states: Idle, Listening, Processing, Speaking, Feedback
- PIN-protected parent web UI accessible on local network

## Installation

### Prerequisites

- Python 3.8+
- Microphone and speakers
- Linux (tested on Raspberry Pi 4)

### Setup

1. Clone or download the project
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Download models:
   ```bash
   python3 download.py
   ```
4. Run the application:
   ```bash
   ./run.sh
   ```

The web UI will be available at http://localhost:5000 (or the Pi's IP address).

## Usage

1. Start the app with `./run.sh`
2. Access the parent dashboard at the web interface
3. Say "Hey Jarvis" to activate the wake word
4. Follow the voice prompts for conversation practice

## Project Structure

- `src/`: Core application code
  - `fsm.py`: Finite state machine logic
  - `audio.py`: Audio input/output handling
  - `stt.py`: Speech-to-text processing
  - `tts.py`: Text-to-speech synthesis
  - `conversation.py`: Conversation management
  - `db.py`: Database operations
  - `web.py`: Flask web application
- `templates/`: HTML templates for web UI
- `data/`: Conversation scripts and data
- `models/`: Downloaded ML models
- `download.py`: Model download script
- `run.sh`: Application launcher

## Testing

Run individual tests:
```bash
python3 test_*.py
```

Run all tests:
```bash
python3 test_all.py
```

## Development

This is the MVP implementation. Future enhancements may include:
- Multi-language support (Chinese, Arabic)
- Advanced conversation flows
- User progress tracking
- Additional wake words

## License

[Add license if applicable]