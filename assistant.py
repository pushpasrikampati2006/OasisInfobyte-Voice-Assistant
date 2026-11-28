# my voice assistant - OIBSIP task 1

# my voice assistant - OIBSIP task 1 - No PyAudio, using sounddevice

import speech_recognition as sr
import pyttsx3
import datetime
import wikipedia
import webbrowser
import os
import sounddevice as sd
import numpy as np

# setting up voice
engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

def wish():
    hour = datetime.datetime.now().hour
    if hour >= 0 and hour < 12:
        speak("Good morning")
    elif hour >= 12 and hour < 18:
        speak("Good afternoon")
    else:
        speak("Good evening")
    speak("Hello, I am your assistant. How can i help you")

def take_command():
    r = sr.Recognizer()
    print("Listening... 5 seconds matladu")
    fs = 16000
    duration = 5
    # mic tho record - PyAudio avasaram ledu
    audio_data = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype='int16')
    sd.wait()
    audio_bytes = audio_data.tobytes()
    audio = sr.AudioData(audio_bytes, fs, 2)
    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print("You said:", query)
    except Exception as e:
        print("Sorry, please say again")
        return "None"
    return query

if __name__ == "__main__":
    wish()
    while True:
        query = take_command().lower()

        if 'wikipedia' in query:
            speak("Searching wikipedia")
            query = query.replace("wikipedia", "")
            result = wikipedia.summary(query, sentences=2)
            speak("According to wikipedia")
            print(result)
            speak(result)

        elif 'open youtube' in query:
            webbrowser.open("youtube.com")
            speak("Opening youtube")

        elif 'open google' in query:
            webbrowser.open("google.com")
            speak("Opening google")

        elif 'time' in query:
            time_now = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"The time is {time_now}")

        elif 'play music' in query:
            music_folder = "D:\\music"
            songs = os.listdir(music_folder)
            os.startfile(os.path.join(music_folder, songs[0]))
            speak("Playing music")

        elif 'bye' in query or 'exit' in query or 'stop' in query:
            speak("Okay bye, take care")
            break