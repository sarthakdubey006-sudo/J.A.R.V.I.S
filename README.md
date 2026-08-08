# 🤖 J.A.R.V.I.S.

> **Just A Rather Very Intelligent System**

A modular AI-powered desktop assistant inspired by Marvel's J.A.R.V.I.S., built completely in Python.

J.A.R.V.I.S. can listen to voice commands, understand natural language, launch desktop applications, open websites, control the operating system, create files and folders, detect a wake word, answer questions using multiple AI providers, and respond using speech.

---

## ✨ Features

### 🎤 Voice Recognition

- Faster-Whisper Speech-to-Text
- Automatic silence detection
- Continuous listening (no Enter key required)
- Wake word detection using openWakeWord
- "Hey Jarvis" wake word

### 🧠 Natural Language Understanding

- Simple command parser
- Understands natural language commands
- AI fallback for unknown commands
- Command dispatcher for deterministic actions

### 💻 Desktop Automation

- Launch installed desktop applications
- Open websites directly in the browser
- Control system volume
- Control screen brightness
- Check battery status
- Lock the computer
- Open Task Manager
- Open Windows Settings
- Minimize and maximize windows
- Close active windows with confirmation
- Take screenshots

### 📁 File Management

- Create files
- Create folders
- Support for custom paths
- Protected system paths
- Prevent overwriting existing files and folders

### 🤖 AI Assistant

- Multiple AI providers
- Google Gemini
- Groq
- OpenRouter
- Provider failover
- Conversation memory
- Custom J.A.R.V.I.S. personality
- Intelligent responses

### 🔊 Text-to-Speech

- Speaks every response naturally

---

# 🏗️ Project Structure

    J.A.R.V.I.S/
    │
    ├── src/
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
    │   ├── parser.py
    │   ├── speech.py
    │   ├── tts.py
    │   └── __init__.py
    │
    ├── main.py
    ├── requirements.txt
    └── .env

---

# ⚙️ Technologies Used

- Python 3.12
- Faster Whisper
- openWakeWord
- Google Gemini API
- Groq API
- OpenRouter API
- SoundDevice
- Pycaw
- Screen Brightness Control
- PyWin32
- Pillow
- Psutil
- NumPy
- python-dotenv

---

# 🚀 Getting Started

## Clone the repository

    git clone https://github.com/sarthakdubey006-sudo/J.A.R.V.I.S.git

    cd J.A.R.V.I.S

---

## Create a virtual environment

    python -m venv .venv

Activate it

### Windows

    .venv\Scripts\activate

---

## Install dependencies

    pip install -r requirements.txt

---

## Create a `.env` file

    GEMINI_API_KEY=YOUR_API_KEY
    GROQ_API_KEY=YOUR_API_KEY
    OPENROUTER_API_KEY=YOUR_API_KEY

Get your API keys from the respective AI providers.

---

## Run

    python main.py

---

# 🧠 How It Works

    User
       │
       ▼
    Wake Word Detection
       │
       ▼
    Speech Recognition
       │
       ▼
    Natural Language Parser
       │
       ▼
    Command Dispatcher
     ┌───────────────┬───────────────┐
     │               │               │
     ▼               ▼               ▼
    Local Commands  File / OS       AI Providers
     │               │               │
     └───────────────┴───────┬───────┘
                             ▼
                      Text To Speech

---

# 📌 Current Capabilities

- Open desktop applications
- Open websites
- Control system volume
- Control screen brightness
- Check battery status
- Lock the computer
- Open Task Manager
- Open Windows Settings
- Minimize and maximize windows
- Close active windows with confirmation
- Take screenshots
- Create files
- Create folders
- Protect sensitive system paths
- Detect "Hey Jarvis"
- Answer general questions
- Maintain conversation context
- Use multiple AI providers with failover
- Speak responses
- Continuous voice interaction

---

# 🤝 Contributing

Contributions, feature requests and suggestions are always welcome.

Feel free to fork the repository and submit a Pull Request.

---

# 📜 License

This project is licensed under the MIT License.

---

# 👨‍💻 Author

**Sarthak Dubey**

GitHub: [https://github.com/sarthakdubey006-sudo](https://github.com/sarthakdubey006-sudo)

---

> "Sometimes you gotta run before you can walk." — Tony Stark
