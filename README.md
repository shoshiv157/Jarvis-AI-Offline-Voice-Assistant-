# 🎙️ Jarvis AI – Offline Voice Assistant (Python)

A modular AI voice assistant built in Python that runs **entirely on your computer** using **Ollama** and **Whisper**.

Jarvis can:

- 🎤 Listen to your voice
- 📝 Convert speech to text using Whisper
- 🧠 Generate responses using a local Large Language Model (Qwen via Ollama)
- 🗣️ Speak the response aloud using macOS Text-to-Speech

This project was built as a learning project while following good software engineering practices such as modular programming and separation of concerns.

---

# Features

- Offline speech recognition using OpenAI Whisper
- Local AI model using Ollama
- Voice responses using macOS `say`
- Modular Python architecture
- Easy to extend with memory, wake words, web search, GUI, and automation

---

# Project Structure

```text
Jarvis/
│
├── ai.py              # Communicates with Ollama
├── voice.py           # Records microphone input
├── transcribe.py      # Converts speech to text
├── speak.py           # Converts text to speech
├── jarvis.py          # Main voice assistant
├── main.py            # Text-only chatbot
│
├── test_voice.py
├── test_whisper.py
├── test_speak.py
│
├── input.wav          # Temporary recorded audio
├── requirements.txt
├── README.md
└── .gitignore
```

---

# Requirements

- macOS (tested on Apple Silicon M1)
- Python 3.9 or higher
- Ollama
- FFmpeg
- Homebrew (recommended for installing FFmpeg)
- Microphone permission enabled

---

# Installation

## 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Jarvis.git
cd Jarvis
```

---

## 2. Create a virtual environment

```bash
python3 -m venv venv
```

Activate it:

```bash
source venv/bin/activate
```

---

## 3. Install Python dependencies

```bash
pip install -r requirements.txt
```

If you don't have a requirements file yet, install manually:

```bash
python -m pip install ollama sounddevice soundfile openai-whisper
```

---

## 4. Install Ollama

Download Ollama from:

https://ollama.com/download

Verify installation:

```bash
ollama --version
```

---

## 5. Download the AI model

This project currently uses **Qwen 3 4B**.

```bash
ollama pull qwen3:4b
```

If you wish to use another model, simply change the model name inside `ai.py`.

---

## 6. Install FFmpeg

Install using Homebrew:

```bash
brew install ffmpeg
```

Verify installation:

```bash
ffmpeg -version
```

---

## 7. Grant Microphone Permission

The first time the application records audio, macOS will request microphone permission.

Click **Allow**.

---

# Testing Individual Modules

Testing modules individually makes debugging much easier.

### Test Microphone

```bash
python test_voice.py
```

This should create:

```
input.wav
```

---

### Test Speech Recognition

```bash
python test_whisper.py
```

Expected output:

```
Hello, how are you?
```

---

### Test Text-to-Speech

```bash
python test_speak.py
```

Your Mac should say:

> Hello! I am Jarvis. Nice to meet you.

---

# Running Jarvis

```bash
python jarvis.py
```

Example:

```
🎤 Say something...

You:
What is machine learning?

Jarvis:
Machine learning is a field of artificial intelligence...
```

The response will also be spoken aloud.

---

# How It Works

```
🎤 Speak
      │
      ▼
voice.py
      │
      ▼
input.wav
      │
      ▼
transcribe.py
      │
      ▼
Speech → Text
      │
      ▼
ai.py
(Qwen via Ollama)
      │
      ▼
AI Response
      │
      ▼
speak.py
      │
      ▼
🔊 Spoken Reply
```

---

# Technologies Used

- Python
- Ollama
- Qwen 3 4B
- OpenAI Whisper
- sounddevice
- soundfile
- FFmpeg
- macOS `say` command

---

# Future Improvements

Planned features:

- Continuous conversation
- Wake word ("Hey Jarvis")
- Long-term memory
- Web search
- PDF summarization
- Application launcher
- Calendar integration
- Screen understanding
- Camera support
- Desktop GUI
- Windows & Linux support

---

# Learning Objectives

This project demonstrates:

- Modular programming
- Functions and data flow
- Local LLM integration
- Speech recognition
- Text-to-Speech
- Software architecture
- Building AI applications from scratch

---

# License

This project is licensed under the MIT License.
