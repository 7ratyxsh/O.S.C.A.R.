import pyttsx3

engine = pyttsx3.init()

# optional: adjust voice/speed
engine.setProperty('rate', 170)

def speak(text):
    try:
        engine.say(text)
        engine.runAndWait()
    except Exception as e:
        print("Speaker error:", e)