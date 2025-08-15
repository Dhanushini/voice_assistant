import pyttsx3
import datetime
import speech_recognition as sr
import wikipedia
import webbrowser
import os
import smtplib
import requests
import wolframalpha
import subprocess
import json

engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)


def speak(audio):
    engine.say(audio)
    engine.runAndWait()


def wishMe():
    hour = int(datetime.datetime.now().hour)
    if 0 <= hour < 12:
        speak("Good Morning!")
    elif 12 <= hour < 18:
        speak("Good Afternoon!")
    else:
        speak("Good Evening!")
    speak("I am your Assistant. Please tell me how may I help you")


def username():
    speak("What should I call you?")
    uname = takeCommand()
    speak(f"Welcome {uname}")
    speak("How can I help you?")
    return uname


def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print(f"User said: {query}\n")
    except Exception:
        print("Say that again please...")
        return "None"
    return query


def sendEmail(to, content):
    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.starttls()
    server.login('your_email@gmail.com', 'your_password')  # Change this
    server.sendmail('your_email@gmail.com', to, content)
    server.quit()


if __name__ == '__main__':
    clear = lambda: os.system('cls' if os.name == 'nt' else 'clear')
    clear()

    wishMe()
    assname = username()

    while True:
        query = takeCommand().lower()

        if 'wikipedia' in query:
            speak('Searching Wikipedia...')
            query = query.replace("wikipedia", "")
            results = wikipedia.summary(query, sentences=3)
            speak("According to Wikipedia")
            print(results)
            speak(results)

        elif 'open youtube' in query:
            speak("Opening YouTube")
            webbrowser.open("youtube.com")

        elif 'open google' in query:
            speak("Opening Google")
            webbrowser.open("google.com")

        elif 'play music' in query:
            music_dir = 'C:\\path\\to\\your\\music\\folder'  # Update path
            songs = os.listdir(music_dir)
            os.startfile(os.path.join(music_dir, songs[0]))

        elif 'the time' in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"The time is {strTime}")

        elif 'send email' in query:
            try:
                speak("What should I say?")
                content = takeCommand()
                to = "recipient@example.com"  # Update recipient
                sendEmail(to, content)
                speak("Email has been sent!")
            except Exception as e:
                print(e)
                speak("Sorry, I was not able to send the email.")

        elif 'who are you' in query or 'what can you do' in query:
            speak("I am your Assistant. I can help you search Wikipedia, open websites, play music, tell the time, send emails, and more.")

        elif 'who made you' in query:
            speak("I was created by you.")

        #elif 'calculate' in query:
            #client = wolframalpha.Client('YOUR_APP_ID')  # Replace with your WolframAlpha App ID
            #ind = query.lower().split().index('calculate')
           # calc_query = query.split()[ind + 1:]
            #res = client.query(' '.join(calc_query))
            #answer = next(res.results).text
           # print(f"The answer is {answer}")
           # speak(f"The answer is {answer}")

        elif 'search' in query:
            query = query.replace("search", "")
            webbrowser.open(query)

        elif 'exit' in query or 'quit' in query:
            speak("Goodbye. Have a nice day!")
            break