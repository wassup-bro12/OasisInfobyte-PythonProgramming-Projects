# OASIS INFOBYTE TASK-1
# PR ADARSH
# Voice Assistant - Unni

import win32com.client
import speech_recognition as sr
import datetime as dt
import webbrowser as wb
import time

# Initialization of Windows Voice Engine
speaker = win32com.client.Dispatch("SAPI.SpVoice")

# Function for voice output
def speak(text):
    speaker.Speak(text)

# greeting
def wishMe():
    hour = dt.datetime.now().hour
    if hour < 12:
        speak("Good Morning Sir")
    elif hour < 18:
        speak("Good Afternoon Sir")
    else:
        speak("Good Evening Sir")

    speak("I am Unni. Please tell me how can I help you")

# Function to take voice input
def takeCommand():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=1)
        print("Listening...")
        recognizer.pause_threshold = 1
        audio = recognizer.listen(source)

    try:
        print("Understanding...")
        query = recognizer.recognize_google(audio, language='en-in')
        print(f"Sir Said: {query}\n")
        return query.lower()

    except:
        print("Could you please repeat that again Sir...")
        return ""

# MAIN PROGRAM
if __name__ == "__main__":

    time.sleep(0.5)
    wishMe()

    while True:
        query = takeCommand()

        if query == "":
            continue
        if 'youtube' in query:
            speak("Opening YouTube Master")
            wb.open("https://www.youtube.com")
        elif 'wikipedia' in query:
            speak("Opening Wikipedia Master")
            wb.open("https://www.wikipedia.org")
        elif 'play music' in query or 'rick roll' in query:
            speak("I've got just the right one for you, Master!")
            wb.open("https://www.youtube.com/watch?v=dQw4w9WgXcQ")
        elif 'time' in query:
            current_time = dt.datetime.now().strftime("%H:%M:%S")
            print("The time currently is:", current_time)
            speak(f"Sir, the time currently is {current_time}")
        elif 'date' in query or 'today' in query:
            today = dt.datetime.now().strftime("%A, %d %B %Y")
            speak(f"Sir, today is {today}")

        elif 'exit' in query or 'quit' in query or 'stop' in query:
            speak("Goodbye Sir. Have a nice day")
            break
        else:
            speak("Sorry Sir, I didn't understand that")
