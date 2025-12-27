# Product Requirements Document (PRD)

## Product Name (Working)

**AI Language Buddy**

---

## 1. Purpose & Vision

### 1.1 Problem Statement

Students in grades 3–6 struggle to practice **spoken foreign languages**, especially pronunciation and conversation, due to limited access to native speakers, fear of mistakes, and screen fatigue.

### 1.2 Vision

Create a **voice-only, offline-capable AI language companion** that enables children to practice speaking confidently at home. Screens are used **only by parents** for configuration and progress review.

---

## 2. Target Users

### Primary Users

- Children (Grades 3–6, ages ~8–12)
- Beginner to early-intermediate proficiency

### Secondary Users

- Parents (system administrators)

---

## 3. Supported Languages

| Language | Scope                             |
| -------- | --------------------------------- |
| English  | ESL / EFL                         |
| Chinese  | Mandarin (Simplified, tone-aware) |
| Arabic   | Modern Standard Arabic (MSA)      |

---

## 4. Core Design Principles

- Voice-only child interaction
- Offline-first processing
- Short, predictable sessions
- Gentle, encouraging feedback
- Deterministic behavior (MVP)

---

## 5. Key Goals & Metrics

- Sessions completed per week
- Average speaking turns per session
- Reduction in repeated pronunciation errors

---

## 6. Child Experience (Voice-Only)

### 6.1 Wake-Word Activation

- Default: **"OK buddy, let’s start"**
- Always-on low-power listening
- Configurable by parent

### 6.2 Session Management

- Default length: **5 minutes**
- 1-minute remaining reminder
- Voice command **"Let’s keep going"** extends session

---

## 7. Conversation State Machine

Deterministic FSM:

```
IDLE → GREETING → PRACTICE_INIT → LISTENING ↔ PROCESSING → (RESPOND | FEEDBACK)
→ SESSION_WRAP → IDLE
```

Includes recoverable error states (STT, TTS, timeout, audio I/O).

---

## 8. Practice Modes & Detailed Conversation Content

### 8.1 Repeat After Me (Pronunciation)

**Flow**:
System prompt → Child repeats → Pronunciation scoring → Praise or correction

**English Script Examples**:

- "Say: Hello"
- "Say: Thank you"
- "Say: I like apples"

**Chinese Script Examples**:

- "跟我说：你好"
- "跟我说：谢谢"
- "跟我说：我喜欢苹果"

**Arabic Script Examples**:

- "قل: مرحبا"
- "قل: شكرا"
- "قل: أنا أحب التفاح"

---

### 8.2 Guided Dialogue (Structured Conversation)

**Flow**:
System question → Child answer → System acknowledgement + next question

**English**:

- "What is your name?"
- "How are you today?"

**Chinese**:

- "你叫什么名字？"
- "你今天怎么样？"

**Arabic**:

- "ما اسمك؟"
- "كيف حالك اليوم؟"

---

### 8.3 Free Talk (Constrained Topics)

Topics:

- Food
- School
- Family
- Hobbies

System gently steers conversation using short prompts:

- "Tell me about your favorite food."
- "What do you like at school?"

---

### 8.4 Mini Verbal Games

**Game Types**:

- Guessing: "What animal says meow?"
- Finish the sentence: "I like to eat \_\_\_."
- Yes/No: "Is an apple blue?"

**Content Structure**:

```
{
  "mode": "game",
  "type": "guess",
  "prompt": "What animal says meow?",
  "answers": ["cat"]
}
```

---

## 9. Pronunciation Detection & Feedback

### 9.1 Algorithm

- Forced phoneme alignment using STT output
- Confidence score per word (0–1)

### 9.2 Thresholds

| Score    | Action            |
| -------- | ----------------- |
| ≥ 0.75   | Accept            |
| 0.5–0.74 | Gentle correction |
| < 0.5    | Retry             |

### 9.3 Correction Scope

- Initial/final consonants
- Vowel length
- Mandarin tones (basic)
- Arabic emphatic sounds (basic)

---

## 10. Voice Commands (Control Phrases)

| Phrase             | Action             |
| ------------------ | ------------------ |
| "Stop"             | End session        |
| "Let’s keep going" | Extend session     |
| "Repeat please"    | Repeat last prompt |

Detection: exact or ≥0.85 confidence match, evaluated before conversation logic.

---

## 11. Progress Tracking & Local Database

### Storage

- SQLite (default) or JSON
- Local only
- No cloud sync

### Schema

**sessions**

```
id, date, language, duration_seconds
```

**utterances**

```
session_id, expected_text, spoken_text, confidence_score, needs_correction
```

**sounds_stats**

```
sound, attempts, errors, last_practiced
```

**settings**

```
key, value
```

---

## 12. Parent UI (Screen-Based) – Wireframes

### 12.1 Parent Home

```
--------------------------------
 AI Language Buddy
--------------------------------
 Child: Alex
 Language: English
 Sessions this week: 5

 [Start Setup Wizard]
 [View Progress]
 [Settings]
--------------------------------
```

### 12.2 Progress Summary

```
--------------------------------
 Progress Summary
--------------------------------
 Total sessions: 18
 Total minutes: 90

 Common challenges:
 - "th" sound
 - ending consonants

 [Back]
--------------------------------
```

### 12.3 Settings

```
--------------------------------
 Settings
--------------------------------
 Language: English
 Accent: US
 Session Length: 5 min
 Feedback: Gentle
 Wake Phrase: OK buddy, let's start

 [Save]
--------------------------------
```

---

## 13. Initial Setup Wizard (Parent Only)

1. Choose language
2. Choose accent
3. Choose voice/avatar
4. Set session length
5. Set wake phrase
6. Create parent PIN

---

## 14. Accent Handling

### STT

- Accent-specific models when available
- Adjust confidence thresholds

### TTS

- Accent-consistent voice
- Speech rate −15% by default

---

## 15. Technical Stack & Library Choices

### Wake-Word Detection

- **Porcupine** (primary)
- **OpenWakeWord** (open-source alternative)

### Speech-to-Text (STT)

- **Vosk** (offline, streaming, CPU-only)

### Text-to-Speech (TTS)

- **Coqui TTS** (offline, multi-language)

### Database

- SQLite

### Hardware

- Raspberry Pi (primary target)
- Laptop / desktop supported
- Microphone + speaker
- No GPU required

---

## 16. Safety & UX Constraints

- No personal data collection
- No unsafe topics
- No negative language
- No child-facing screens

---

## 17. MVP Definition of Done

- Voice-only child interaction
- Wake-word activation
- FSM with error handling
- Pronunciation feedback
- Parent configuration UI
- English, Chinese, Arabic support
- Fully offline operation

---

## 18. Out of Scope (MVP)

- Grammar lessons
- Writing or typing
- Online accounts
- Cloud processing

---

## 19. Next Steps

- Audio + FSM pseudocode
- Content authoring guide
- Test cases for child UX
- Raspberry Pi deployment checklist
