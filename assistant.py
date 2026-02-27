import speech_recognition as sr
import pyttsx3

engine = pyttsx3.init()
r = sr.Recognizer()

print("Hi I am your voice assistant.")
while True:
    try:
        with sr.Microphone() as source:
            print("Speak something:")
            r.adjust_for_ambient_noise(source)
            audio = r.listen(source, timeout=4)
            
        text = r.recognize_google(audio).lower()

        if text == "exit" :
            print("Voice assistant closed") 
            engine.say("Voice assistant closed")
            engine.runAndWait()
            break

        print("You said",text) 
        engine.say(text)
        engine.runAndWait()

    except sr.WaitTimeoutError:
        print("Listening time out. Please Try again")

    except sr.UnknownValueError:
        print("Could not understand. Please Try again")

    except sr.RequestError:
        print("Could not request results from Google speech recognition")
