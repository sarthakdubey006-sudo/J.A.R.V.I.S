# 🤖 J.A.R.V.I.S.

> **"Sometimes you gotta run before you can walk."**  
> — Tony Stark

**J.A.R.V.I.S.** stands for **Just A Rather Very Intelligent System**.

A modular, AI-powered Windows desktop voice assistant built in Python and inspired by the concept of Tony Stark's J.A.R.V.I.S.

The project focuses on building a real-world personal assistant that can understand voice commands, interact with the Windows system, use AI for natural conversations, and maintain persistent user memory.

---

## ✨ Features

### 🎙️ Voice Interaction

- Faster-Whisper speech-to-text
- Automatic speech recognition
- `Hey Jarvis` wake-word detection
- Enter-key activation for quiet operation
- Kokoro text-to-speech
- `bm_george` voice
- Continuous assistant loop

J.A.R.V.I.S. can be activated either by saying:

```text
Hey Jarvis
```

or by pressing:

```text
Enter
```

The Enter-key activation is useful when voice activation is inconvenient.

---

## 🧠 AI

J.A.R.V.I.S. supports multiple AI providers:

- Google Gemini
- Groq
- OpenRouter

### Provider Failover

If an AI provider is unavailable, J.A.R.V.I.S. automatically attempts to use the next configured provider.

```text
User
  ↓
J.A.R.V.I.S.
  ↓
Gemini
  ↓
if unavailable
  ↓
Groq
  ↓
if unavailable
  ↓
OpenRouter
```

This keeps the assistant functional even when one provider is unavailable.

---

## 💬 Conversation Context

J.A.R.V.I.S. maintains short-term conversation history while the application is running.

This allows the AI to understand previous messages in the current conversation.

The conversation history is limited to prevent it from growing indefinitely.

---

## 💾 Persistent Memory

J.A.R.V.I.S. also has a separate long-term memory system using **SQLite**.

Persistent memories are stored locally in:

```text
memory.db
```

### Current memory functionality

- Save memories
- Retrieve memories
- Delete memories
- Search memories
- Keyword-based memory retrieval
- Inject relevant memories into AI context

Example:

```text
Stored memory:
My favorite football player is Messi.

User:
Who is my favorite player?

J.A.R.V.I.S.:
Your favorite football player is Messi.
```

The persistent memory system is currently a foundation for future memory-management features.

Planned commands include:

```text
remember ...
forget ...
what do you remember about me?
```

---

# 🖥️ Desktop Automation

J.A.R.V.I.S. can directly interact with Windows for a variety of tasks.

### Applications

- Launch desktop applications
- Open programs

Example:

```text
Open Chrome
```

### Browser

- Open websites
- Perform browser-related actions

Example:

```text
Open YouTube
```

### System Controls

- Increase volume
- Decrease volume
- Mute volume
- Check volume
- Increase brightness
- Decrease brightness
- Check brightness
- Check battery
- Lock the computer
- Open Task Manager
- Open Windows Settings
- Window management
- Screenshots

Example:

```text
Set volume to 50%
```

---

# 📁 File Management

J.A.R.V.I.S. provides controlled file-system operations.

Current functionality includes:

- Create files
- Create folders
- Custom paths
- Path validation
- Protection against overwriting existing files
- Protection for sensitive system paths

The goal is to allow natural-language file operations while keeping potentially dangerous filesystem operations under application-level control.

---

# 🏗️ Architecture

```text
                         ┌───────────────────┐
                         │       User        │
                         └─────────┬─────────┘
                                   │
                                   ▼
                        ┌─────────────────────┐
                        │ Wake Word / Enter   │
                        └─────────┬───────────┘
                                  │
                                  ▼
                        ┌─────────────────────┐
                        │ Faster-Whisper STT  │
                        └─────────┬───────────┘
                                  │
                                  ▼
                        ┌─────────────────────┐
                        │ Command Dispatcher  │
                        └───────┬───────┬─────┘
                                │       │
                         Local commands │
                                │       │
                                │       ▼
                                │      AI
                                │       │
                                │   ┌───┴────┐
                                │   │Memory  │
                                │   └───┬────┘
                                │       │
                                │    SQLite
                                │       │
                                ▼       ▼
                           Execution  Context
                                │       │
                                └───┬───┘
                                    ▼
                              AI Response
                                    │
                                    ▼
                              Kokoro TTS
                                    │
                                    ▼
                                  Voice
```

The project separates deterministic system operations from AI-powered reasoning.

This means the AI does not need to directly implement every computer operation itself.

---

# 📂 Project Structure

```text
J.A.R.V.I.S/
│
├── src/
│   │
│   ├── ai/
│   │   ├── ai_m.py
│   │   ├── base.py
│   │   ├── gemini.py
│   │   ├── groq.py
│   │   ├── openrouter.py
│   │   └── __init__.py
│   │
│   ├── files/
│   │   ├── manager.py
│   │   ├── validator.py
│   │   └── __init__.py
│   │
│   ├── os/
│   │   ├── system.py
│   │   └── __init__.py
│   │
│   ├── wakeword/
│   │   ├── detector.py
│   │   └── __init__.py
│   │
│   ├── apps.py
│   ├── browser.py
│   ├── commands.py
│   ├── memory.py
│   ├── parser.py
│   ├── speech.py
│   ├── tts.py
│   └── __init__.py
│
├── runtime/
│   └── espeak-ng/
│
├── main.py
├── requirements.txt
├── .gitignore
└── .env
```

### Generated / local files

The following files and directories are intended to remain local:

```text
.venv/
.env
memory.db
recording.wav
__pycache__/
```

They are ignored by Git.

---

# ⚙️ Technologies

| Technology | Purpose |
|---|---|
| Python | Core application |
| Faster-Whisper | Speech recognition |
| openWakeWord | Wake-word detection |
| Kokoro | Text-to-speech |
| SQLite | Persistent memory |
| Google Gemini | AI provider |
| Groq | AI provider |
| OpenRouter | AI provider |
| SoundDevice | Microphone input |
| PyCaw | Windows audio control |
| PyWin32 | Windows integration |
| Screen Brightness Control | Display brightness |
| Psutil | System information |
| Pillow | Screenshots and image handling |
| NumPy | Numerical and audio processing |
| python-dotenv | Environment configuration |

---

# 🚀 Installation

## 1. Clone the repository

```powershell
git clone https://github.com/sarthakdubey006-sudo/J.A.R.V.I.S.git
cd J.A.R.V.I.S
```

## 2. Create a virtual environment

```powershell
python -m venv .venv
```

Activate it:

```powershell
.venv\Scripts\activate
```

## 3. Install dependencies

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 4. Configure API keys

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
GROQ_API_KEY=your_groq_api_key
OPENROUTER_API_KEY=your_openrouter_api_key
OPENROUTER_MODEL=your_openrouter_model
```

Keep `.env` private.

It is already included in `.gitignore`.

---

# ▶️ Running J.A.R.V.I.S.

Start the assistant with:

```powershell
python main.py
```

You should see:

```text
🟢 J.A.R.V.I.S. is ready.
🎙️ Say "Hey Jarvis" to wake me.
```

Then either say:

```text
Hey Jarvis
```

or press:

```text
Enter
```

---

# 🔄 Request Flow

A typical request follows this pipeline:

```text
User
 ↓
Wake Word / Enter
 ↓
Speech Recognition
 ↓
Command Dispatcher
 ↓
Local Command?
 ├── Yes → Execute locally
 │
 └── No → AI
            ↓
       Search Memory
            ↓
       Add relevant context
            ↓
        AI Provider
            ↓
          Response
            ↓
         Kokoro TTS
            ↓
           Voice
```

---

# 🔐 Privacy

J.A.R.V.I.S. stores persistent memories locally using SQLite.

```text
memory.db
```

The database is intentionally ignored by Git.

API keys are stored in:

```text
.env
```

which is also ignored.

Generated audio files such as:

```text
recording.wav
```

are also ignored.

No personal memory database or API credentials should be committed to the public repository.

---

# 🛡️ Safety

J.A.R.V.I.S. separates AI reasoning from system-level execution.

Potentially destructive operations can require confirmation before execution.

File operations also use path validation and protection for sensitive locations.

The design principle is:

> **AI should decide what it wants to do. Code should decide what it is allowed to do.**

---

# 🧪 Development

J.A.R.V.I.S. is being developed incrementally with a modular architecture.

Each major capability is separated into its own module so that features can be developed and tested independently.

### Current development focus

- Persistent memory
- Better memory retrieval
- Explicit memory commands
- Improved natural-language parsing
- Additional desktop automation
- Better wake-word handling
- More AI capabilities

---

# 🗺️ Roadmap

## ✅ Completed

- [x] Python application foundation
- [x] AI provider abstraction
- [x] Gemini integration
- [x] Groq integration
- [x] OpenRouter integration
- [x] AI provider failover
- [x] Short-term conversation history
- [x] Faster-Whisper speech recognition
- [x] Kokoro text-to-speech
- [x] Wake-word detection
- [x] Enter-key activation
- [x] Desktop automation
- [x] Browser control
- [x] File management
- [x] SQLite memory foundation
- [x] Keyword-based memory retrieval
- [x] Memory context integration

## 🔨 In Development

- [ ] `remember` command
- [ ] `forget` command
- [ ] Memory management commands
- [ ] Improved memory relevance scoring
- [ ] Better conversational memory
- [ ] More advanced natural-language commands

## 🚀 Future

- [ ] Semantic memory retrieval
- [ ] Personal preference learning
- [ ] Improved contextual awareness
- [ ] Additional Windows automation
- [ ] Plugin/module architecture
- [ ] Custom wake-word training
- [ ] More natural conversational behavior

---

# 📜 License

This project is licensed under the MIT License.

---

# 👨‍💻 Author

**Sarthak Dubey**

GitHub:

https://github.com/sarthakdubey006-sudo/J.A.R.V.I.S

---

# 🥂 Final Note

> **"The truth is... I am Iron Man."**  
> — Tony Stark

J.A.R.V.I.S. is being built one component at a time.

One feature.

One module.

One bug.

One fix.

The goal is not to recreate a fictional AI.

The goal is to build a real assistant that can progressively become more capable, useful, and personal.

**Built from the ground up with Python.**
