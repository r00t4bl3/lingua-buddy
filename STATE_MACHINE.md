# Conversation State Machine

## 1. High-Level Overview

The system operates as a **finite state machine (FSM)** with **voice-driven transitions**.

```
[Idle]
  ↓ (wake word)
[Greeting]
  ↓
[Practice Loop]
  ↓
[Session Wrap-Up]
  ↓
[Idle]
```

Parent UI exists **outside** this state machine and never interferes with child flow.

---

## 2. State Definitions

### 💤 State 0: `IDLE`

**Purpose**

- Lowest power mode
- Always listening for wake word only

**Active Components**

- Wake-word detector (Porcupine / OpenWakeWord)
- No STT
- No TTS

**Entry Conditions**

- App started
- Session ended
- Timeout / inactivity

**Exit Trigger**

- Wake phrase detected:

  > “OK buddy, let’s start”

**Transition**

```
IDLE → GREETING
```

---

### 👋 State 1: `GREETING`

**Purpose**

- Acknowledge child
- Establish friendly context
- Set language and tone

**System Output (TTS)**

- Example:

  > “Hi! I’m your language buddy. Let’s practice English!”

**Rules**

- Always positive
- One sentence max
- No questions yet

**Exit Trigger**

- Greeting audio finished

**Transition**

```
GREETING → PRACTICE_INIT
```

---

### 🎯 State 2: `PRACTICE_INIT`

**Purpose**

- Start session timer
- Ease child into speaking

**System Output**

- Simple prompt:

  > “Let’s begin. Can you say: Hello!”

**Actions**

- Start 5-minute session timer
- Enable full STT (Vosk)

**Exit Trigger**

- Child speaks (any recognizable speech)
- OR silence timeout (gentle reprompt)

**Transition**

```
PRACTICE_INIT → LISTENING
```

---

### 🎧 State 3: `LISTENING`

**Purpose**

- Capture child speech

**Active Components**

- STT (Vosk)
- Silence detector

**Rules**

- Max listen window: ~5 seconds
- Ignore background noise below threshold

**Exit Conditions**

- Speech recognized → go to processing
- Silence timeout → gentle reprompt

**Transitions**

```
LISTENING → PROCESSING
LISTENING → PROMPT_REPEAT (on silence)
```

---

### 🧠 State 4: `PROCESSING`

**Purpose**

- Understand what child said
- Decide response type

**Internal Decisions**

- Is it understandable?
- Is pronunciation acceptable?
- Is it a control phrase?

**Special Voice Commands**

- “Let’s keep going”
- “Stop”
- “Repeat please”

**Transitions**

```
PROCESSING → RESPOND
PROCESSING → FEEDBACK
PROCESSING → SESSION_WRAP (if stop)
```

---

### 💬 State 5: `RESPOND`

**Purpose**

- Continue conversation naturally

**System Output**

- Short reply or question
- Uses target language only

**Rules**

- One sentence
- Simple vocabulary
- Encouraging tone

**Exit Trigger**

- Response finished

**Transition**

```
RESPOND → LISTENING
```

---

### 🎓 State 6: `FEEDBACK` (Pronunciation Correction)

**Purpose**

- Correct pronunciation gently

**Rules**

- Correct **only one issue**
- Always praise first
- No phonetic jargon

**Example**

> “Great try! Let’s say _th_ slowly together.”

**Exit Trigger**

- Feedback finished

**Transition**

```
FEEDBACK → LISTENING
```

---

### 🔁 State 7: `PROMPT_REPEAT`

**Purpose**

- Handle silence or confusion

**System Output**

- Gentle encouragement:

  > “That’s okay. Let’s try together.”

**Exit Trigger**

- Prompt finished

**Transition**

```
PROMPT_REPEAT → LISTENING
```

---

### ⏱ State 8: `TIME_CHECK` (Implicit)

**Purpose**

- Monitor session duration

**Triggered When**

- Remaining time = 1 minute

**System Output**

> “We have one minute left.”

**Exit**

- Automatic, non-blocking

(No state transition — continues current flow)

---

### 🛑 State 9: `SESSION_WRAP`

**Purpose**

- End session positively

**Triggers**

- Timer expired
- Child says “Stop”
- Parent stops session externally

**System Output**

> “Great job today! You practiced a lot.”

**Actions**

- Save progress locally
- Stop STT

**Transition**

```
SESSION_WRAP → IDLE
```

---

## 3. Full State Transition Diagram (Text)

```
IDLE
 ↓ wake word
GREETING
 ↓
PRACTICE_INIT
 ↓
LISTENING
 ↓ speech
PROCESSING
 ↙        ↘
RESPOND   FEEDBACK
   ↓         ↓
 LISTENING ←─
 ↓
SESSION_WRAP
 ↓
IDLE
```

---

## 4. Design Safeguards (Very Important)

### Anti-Frustration Rules

- Never say “wrong”
- Never repeat same correction twice in a row
- Always accept imperfect answers

### Safety Rules

- No open-ended personal questions
- No off-topic branching
- Deterministic responses (MVP)

---

## 5. Engineering Notes

### Timers

- Session timer: global
- Listen timeout: short
- Silence detection required

### Audio Pipeline

```
Wake-word → STT → FSM → TTS
```

### Configuration Inputs (from Parent UI)

- Language
- Accent
- Feedback strictness
- Speech speed

### Error States Are:

- Not spoken as errors
- Not persistent
- Logged for parent review

### Parent UI Can Display:

- “Microphone not detected”
- “Too much background noise”
- “Session ended early due to silence”

---

## State Transition Table

### Legend

- **Event** = external trigger (voice, timer, system)
- **Action** = system behavior
- **Next State** = deterministic transition

---

## Core Conversation States

| Current State | Event                              | Action                   | Next State    |
| ------------- | ---------------------------------- | ------------------------ | ------------- |
| IDLE          | Wake word detected                 | Play greeting            | GREETING      |
| IDLE          | Noise / non-wake speech            | Ignore                   | IDLE          |
| GREETING      | TTS finished                       | Initialize session timer | PRACTICE_INIT |
| PRACTICE_INIT | Prompt played                      | Enable STT               | LISTENING     |
| PRACTICE_INIT | Silence timeout                    | Play encouragement       | PROMPT_REPEAT |
| LISTENING     | Speech detected                    | Capture audio            | PROCESSING    |
| LISTENING     | Silence timeout                    | Gentle reprompt          | PROMPT_REPEAT |
| PROCESSING    | Control phrase: “Stop”             | Save progress            | SESSION_WRAP  |
| PROCESSING    | Valid speech, no correction needed | Generate reply           | RESPOND       |
| PROCESSING    | Pronunciation issue detected       | Prepare feedback         | FEEDBACK      |
| PROCESSING    | Unintelligible speech              | Gentle retry             | PROMPT_REPEAT |
| RESPOND       | TTS finished                       | Await response           | LISTENING     |
| FEEDBACK      | TTS finished                       | Await retry              | LISTENING     |
| PROMPT_REPEAT | TTS finished                       | Await speech             | LISTENING     |
| SESSION_WRAP  | TTS finished                       | Reset system             | IDLE          |

---

## Time-Based Transitions (Non-Blocking)

| State                    | Event                  | Action         | State Change |
| ------------------------ | ---------------------- | -------------- | ------------ |
| Any active session state | Remaining time = 1 min | Speak reminder | No change    |
| Any active session state | Session time expired   | End session    | SESSION_WRAP |

---

## 7. Error Handling States

Error states are **temporary**, **recoverable**, and **never visible to the child**.

---

## 🧩 Error State Overview

| Error State    | Purpose                    |
| -------------- | -------------------------- |
| ERROR_STT      | Speech recognition failure |
| ERROR_TTS      | Speech synthesis failure   |
| ERROR_AUDIO_IO | Mic / speaker issue        |
| ERROR_TIMEOUT  | Repeated silence           |
| ERROR_INTERNAL | Unexpected logic failure   |

---

## 🧠 Error Handling Principles

- Errors never blame the child
- Errors recover silently when possible
- After **2–3 retries**, session ends gracefully
- Always return to a safe state

---

## Error State Transitions

### 2.1 `ERROR_STT` — Speech-to-Text Failure

| Trigger                     | Action                           | Next State    |
| --------------------------- | -------------------------------- | ------------- |
| STT returns empty / corrupt | Say: “Let’s try again together.” | PROMPT_REPEAT |
| STT fails 3 times           | Apologize gently                 | SESSION_WRAP  |

---

### 2.2 `ERROR_TTS` — Speech Output Failure

| Trigger              | Action             | Next State   |
| -------------------- | ------------------ | ------------ |
| TTS generation fails | Retry once         | RESPOND      |
| Retry fails          | Log error silently | SESSION_WRAP |

---

### 2.3 `ERROR_AUDIO_IO` — Mic / Speaker Failure

| Trigger         | Action         | Next State |
| --------------- | -------------- | ---------- |
| Mic unavailable | Wait 3 seconds | IDLE       |
| Speaker failure | Log error      | IDLE       |

> Child hears nothing — no spoken error message.

---

### 2.4 `ERROR_TIMEOUT` — Repeated Silence

| Trigger     | Action          | Next State    |
| ----------- | --------------- | ------------- |
| 1st silence | Encourage       | PROMPT_REPEAT |
| 2nd silence | Simplify prompt | PROMPT_REPEAT |
| 3rd silence | Praise + end    | SESSION_WRAP  |

---

### 2.5 `ERROR_INTERNAL` — Logic / FSM Failure

| Trigger                 | Action              | Next State |
| ----------------------- | ------------------- | ---------- |
| Unexpected state        | Reset FSM           | IDLE       |
| Repeated internal error | Log + safe shutdown | IDLE       |

---

## 8. Unified State Table (Including Errors)

```
IDLE
 ↓ wake
GREETING
 ↓
PRACTICE_INIT
 ↓
LISTENING
 ↓ speech
PROCESSING
 ↙        ↘
RESPOND   FEEDBACK
   ↓         ↓
 LISTENING ←─
 ↓ timeout / error
PROMPT_REPEAT
 ↓
LISTENING
 ↓ stop / time up
SESSION_WRAP
 ↓
IDLE

(Error states intercept and reroute safely)
```

---

## 9. Retry & Fail-Safe Policy

| Condition               | Max Attempts | Outcome     |
| ----------------------- | ------------ | ----------- |
| STT failure             | 3            | End session |
| Silence                 | 3            | End session |
| TTS failure             | 1            | End session |
| Wake-word false trigger | ∞            | Ignore      |

---
