import pyttsx3
import speech_recognition as sr

engine = pyttsx3.init()

def speak(text):
    print("Jarvis:", text)
    engine.say(text)
    engine.runAndWait()

def listen():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")
        audio = r.listen(source)

    try:
        return r.recognize_google(audio).lower()
    except:
        return ""
    
def execute(command):

    if "start attendance" in command:
        speak("Starting attendance session.")

    elif "show students" in command:
        speak("Opening student management.")

    elif "stop attendance" in command:
        speak("Attendance stopped.")

    else:
        speak("Sorry, I didn't understand.")
        
while True:

    command = listen()

    if command:

        execute(command)

    if "exit" in command:
        break