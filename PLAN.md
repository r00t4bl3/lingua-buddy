# Implementation Plan for AI Language Buddy MVP

## Overview

- Goal: Build an offline, voice-only AI language buddy for English practice on Raspberry Pi 4, with web UI for parents.
- Key Tech: Python 3.8, OpenWakeWord (wake detection), Vosk (STT), Coqui TTS, Flask (web UI), SQLite (DB).
- Hardware: Raspberry Pi 4 with working mic/speaker; pre-download models (~1-2GB) to SD card.
- Scope: English only; deterministic responses; no internet required.
- Timeline: 4-6 weeks, 20-30 hours/week.
- Milestones: 5 phases, each testable.
  High-Level Architecture
- FSM Manager: Python class driving state transitions (IDLE → GREETING → etc.).
- Audio Pipeline: OpenWakeWord → Vosk STT → Pronunciation scoring → Coqui TTS.
- Web UI: Flask app (localhost:5000, accessible on network) for parent config/progress.
- DB: SQLite for tracking (sessions, utterances, settings).
- Security: PIN-based auth for web UI.

## Implementation Phases

### Phase 1: Setup and Audio Basics (1-2 weeks)

- Install Python 3.8, pip packages (OpenWakeWord, Vosk, Coqui TTS, Flask, pyaudio, sqlite3).
- Pre-download and place models on SD card (e.g., /models/vosk-en, /models/openwakeword).
- Create project structure: /src (fsm.py, audio.py, db.py, web.py), /data (scripts.json), /templates (HTML for UI).
- Implement audio I/O (pyaudio for record/playback).
- Test: Wake word detection prints "Wake detected".
- Effort: 10-15 hours.

### Phase 2: FSM and Core Logic (1-2 weeks)

- Build FSM class with states/transitions from State Machine doc.
- Add timers, voice commands, error handling.
- Integrate TTS for basic responses.
- Test: State transitions on simulated input (e.g., mock wake word).
- Effort: 10-15 hours.

### Phase 3: Conversation and Pronunciation (1 week)

- Load JSON scripts for modes (repeat, dialogue).
- Implement STT scoring and feedback logic.
- Integrate with FSM (PROCESSING → RESPOND/FEEDBACK).
- Test: Full loop with recorded audio samples.
- Effort: 8-10 hours.

### Phase 4: Web UI and Settings (1 week)

- Build Flask app with routes for wizard, settings, progress.
- Use Jinja templates for HTML; PIN auth (use Flask-WTF if forms needed).
- Connect to DB for CRUD operations.
- Make accessible on network (Flask run with host=0.0.0.0).
- Test: Config changes persist; progress displays.
- Effort: 8-10 hours.

### Phase 5: Integration, Testing, and Polish (1 week)

- Add error recovery, DB logging.
- Unit/integration tests (pytest); manual UX tests.
- Optimize for Pi 4 (reduce latency to <1s).
- Package as executable or script.
- Test: End-to-end session on Pi 4.
- Effort: 8-10 hours.

## Dependencies

- Python 3.8 + packages: flask, pyaudio, numpy, sqlite3, vosk, coqui-tts, openwakeword.
- Models: Download Vosk English, OpenWakeWord base model, Coqui TTS voices (offline).
- Tools: Git for version control.
  Testing Strategy
- Unit: FSM, DB, scoring.
- Integration: Audio flow, UI-DB.
- Manual: Real sessions on Pi; edge cases (noise, silence).
- Tools: pytest, browser for UI.
  Deployment
- Install on Pi 4: Run setup script to install deps/models.
- Launch: Python main.py (starts FSM and web server).
- Checklist: Mic/speaker test, web access from network device.
  Risks and Assumptions
- Latency: Pi 4 may have audio delays; mitigate by profiling.
- Model Accuracy: Test with varied accents; adjust thresholds.
- Network Access: Assumes home network; no port forwarding needed.
- PIN Security: Simple enough for MVP; no encryption beyond SQLite.
