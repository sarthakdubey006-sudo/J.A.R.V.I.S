# 🤖 J.A.R.V.I.S.

> **Just A Rather Very Intelligent System**

A modular AI-powered desktop assistant inspired by Marvel's J.A.R.V.I.S., built completely in Python.

J.A.R.V.I.S. can listen to voice commands, understand natural language, launch desktop applications, open websites, answer questions using Google's Gemini AI, and respond using speech.

---

## ✨ Features

### 🎤 Voice Recognition
- Faster-Whisper Speech-to-Text
- Automatic silence detection
- Continuous listening (no Enter key required)

### 🧠 Natural Language Understanding
- Simple command parser
- Understands natural language commands
- AI fallback for unknown commands

### 💻 Desktop Automation
- Launch installed desktop applications
- Open websites directly in the browser

### 🤖 AI Assistant
- Powered by Google Gemini API
- Conversation memory
- Custom J.A.R.V.I.S. personality
- Intelligent responses

### 🔊 Text-to-Speech
- Speaks every response naturally

---

# 🏗️ Project Structure

```
J.A.R.V.I.S/
│
├── src/
│   ├── ai.py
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
```

---

# ⚙️ Technologies Used

- Python 3.12
- Faster Whisper
- Google Gemini API
- SoundDevice
- SciPy
- NumPy
- python-dotenv

---

# 🚀 Getting Started

## Clone the repository

```bash
git clone https://github.com/sarthakdubey006-sudo/J.A.R.V.I.S.git

cd J.A.R.V.I.S
```

---

## Create a virtual environment

```bash
python -m venv .venv
```

Activate it

### Windows

```bash
.venv\Scripts\activate
```

---

## Install dependencies

```bash
pip install -r requirements.txt
```

---

## Create a `.env` file

```env
GEMINI_API_KEY=YOUR_API_KEY
```

Get a free API key from:

https://aistudio.google.com/

---

## Run

```bash
python main.py
```

---

# 🧠 How It Works

```
User
   │
   ▼
Speech Recognition
   │
   ▼
Natural Language Parser
   │
   ▼
Command Dispatcher
 ┌───────────────┐
 │               │
 ▼               ▼
Local Commands   Gemini AI
 │               │
 └───────┬───────┘
         ▼
Text To Speech
```

---

# 📌 Current Capabilities

- Open desktop applications
- Open websites
- Answer general questions
- Maintain conversation context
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

GitHub:
https://github.com/sarthakdubey006-sudo

---

> "Sometimes you gotta run before you can walk."
> — Tony Stark
