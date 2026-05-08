import speech_recognition as sr
import webbrowser
import pyttsx3
import requests
import google.generativeai as genai
import musicLibrary
import os
from dotenv import load_dotenv

# === CONFIG ===
load_dotenv()  # Load API keys from .env file
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel('gemini-1.5-flash')
newsapi = os.getenv("NEWS_API_KEY")

# Initialize recognizer globally
r = sr.Recognizer()

# === SPEAK ===
def speak(text):
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)
    engine.setProperty('volume', 1.0)
    print(f"[Speaking]: {text}")
    engine.say(text)
    engine.runAndWait()

# === AI CHAT ===
def aiProcess(command):
    try:
        response = model.generate_content(command)
        return response.text.strip()
    except Exception as e:
        print("Error:", e)
        return "Sorry, I couldn't process that."

# === COMMANDS ===
def processcommand(c):
    c = c.lower()
    if "open google" in c:
        speak("Opening Google")
        webbrowser.open("https://google.com")
    elif "open youtube" in c:
        speak("Opening YouTube")
        webbrowser.open("https://youtube.com")
    elif "play music" in c or "start music" in c:
        speak("Which song should I play?")
        with sr.Microphone() as source:
            audio = r.listen(source)
        try:
            song_name = r.recognize_google(audio)
            speak(f"Playing {song_name}")
            musicLibrary.play_music(song_name)
        except:
            speak("Couldn't recognize the song name. Playing default.")
            musicLibrary.play_music("dhun")
    elif "news" in c:
        try:
            url = f"https://newsapi.org/v2/top-headlines?country=us&category=general&apiKey={newsapi}"
            r_news = requests.get(url)
            if r_news.status_code == 200:
                articles = r_news.json().get('articles', [])
                if not articles:
                    speak("No recent news found.")
                else:
                    for article in articles[:3]:
                        speak(article.get('title', 'No title available'))
            else:
                speak(f"Failed to fetch news. Status code: {r_news.status_code}")
        except Exception as e:
            speak(f"Error getting news: {e}")
    else:
        response = aiProcess(c)
        speak(response)

# === MAIN LOOP ===
if __name__ == "__main__":
    speak("Python Assistant initialized. Say 'python' to activate.")
    while True:
        try:
            with sr.Microphone() as source:
                print("Listening for wake word...")
                r.adjust_for_ambient_noise(source)
                audio = r.listen(source, timeout=5, phrase_time_limit=4)
            word = r.recognize_google(audio)

            if word.lower() in ["exit", "quit"]:
                speak("Goodbye!")
                break

            if word.lower() == "python":
                print("Wake word detected.")
                speak("Yes?")
                with sr.Microphone() as source:
                    audio = r.listen(source)
                command = r.recognize_google(audio)
                print(f"Command received: {command}")
                processcommand(command)
        except Exception as e:
            print(f"Error: {e}")
