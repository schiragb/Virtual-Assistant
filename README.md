# 🤖 Python Voice Assistant — Powered by Gemini AI

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue)](https://www.python.org/)
[![Gemini AI](https://img.shields.io/badge/Gemini-AI-orange)](https://ai.google.dev/)
[![Speech](https://img.shields.io/badge/Speech-Recognition-green)](https://pypi.org/project/SpeechRecognition/)

## 📌 Overview

A **voice-controlled AI assistant** built in Python that listens for a wake word and responds to natural language commands. It integrates **Google's Gemini AI** for intelligent conversations, along with real-time news, music playback, and browser control.

> Say **"Python"** to wake it up — just like saying "Hey Siri" or "OK Google"!

---

## ✨ Features

| Feature | Description |
|---|---|
| 🎤 **Wake Word Detection** | Activates on saying "Python" |
| 🗣️ **Text to Speech** | Speaks responses using pyttsx3 |
| 🤖 **Gemini AI Chat** | Answers any question using Google Gemini 1.5 Flash |
| 🎵 **Music Playback** | Plays songs on YouTube by voice command |
| 📰 **Live News** | Fetches top headlines using NewsAPI |
| 🌐 **Browser Control** | Opens Google, YouTube on command |
| 🔇 **Ambient Noise Handling** | Auto-adjusts for background noise |

---

## 🗂️ Project Structure

```
virtual-assistant/
│
├── GeminiAI.py          ← Main assistant file
├── musicLibrary.py      ← Song database with YouTube links
├── requirements.txt     ← All dependencies
├── .env.example         ← API key template (copy → .env)
├── .gitignore           ← Keeps .env secure
└── README.md
```

---

## 🚀 How to Run

### Step 1: Clone the repository
```bash
git clone https://github.com/schiragb/Virtual-Assistant.git
cd Virtual-Assistant
```

### Step 2: Install dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Set up API Keys
```bash
# Copy the example file
cp .env.example .env

# Open .env and add your keys
GEMINI_API_KEY=your_gemini_api_key_here
NEWS_API_KEY=your_newsapi_key_here
```

Get your free API keys:
- 🔑 **Gemini API:** [ai.google.dev](https://ai.google.dev/)
- 🔑 **News API:** [newsapi.org](https://newsapi.org/)

### Step 4: Run the assistant
```bash
python GeminiAI.py
```

---

## 🎤 Voice Commands

| Say This | What Happens |
|---|---|
| `"Python"` | Wakes up the assistant |
| `"Open Google"` | Opens Google in browser |
| `"Open YouTube"` | Opens YouTube in browser |
| `"Play music"` | Asks for song name and plays it |
| `"News"` | Reads top 3 headlines |
| `"exit"` / `"quit"` | Shuts down the assistant |
| Any question | Answered by Gemini AI |

---

## 🎵 Adding More Songs

Open `musicLibrary.py` and add songs:

```python
music = {
    "song name": "https://youtube.com/watch?v=...",
    "another song": "https://youtube.com/watch?v=...",
}
```

---

## 🛠️ Tech Stack

| Library | Purpose |
|---|---|
| `speech_recognition` | Captures and transcribes voice input |
| `pyttsx3` | Converts text to speech (offline) |
| `google-generativeai` | Gemini AI for smart responses |
| `requests` | Fetches live news from NewsAPI |
| `webbrowser` | Opens URLs in default browser |
| `python-dotenv` | Securely loads API keys from .env |

---

## ⚠️ Important — API Key Security

**Never hardcode API keys in your code!**

This project uses a `.env` file to keep keys safe. The `.gitignore` ensures `.env` is never pushed to GitHub. Always use `.env.example` as a template.

---

## 👤 Author

**Chirag Sharma**
