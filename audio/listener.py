import speech_recognition as sr

recognizer = sr.Recognizer()

def listen_once():
    with sr.Microphone() as source:
        print("🎤 Listening sir...")
        audio = recognizer.listen(source)

    try:
        command = recognizer.recognize_google(audio)
        print("Heard:", command)
        return command.lower()
    except sr.UnknownValueError:
        return ""
    except Exception as e:
        print("Listener error:", e)
        return ""