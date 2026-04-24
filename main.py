from audio.listener import listen_once
from audio.speaker import speak
from config import WAKE_WORD
from utils.intent import detect_intent

def main():
    print("OSCAR is online. Say 'oscar' to wake me.")

    while True:
        command = listen_once()

        if not command:
            continue

        # wait for wake word
        if WAKE_WORD in command:
            speak("Yes sir, how can I help?")

            command = listen_once()
            intent = detect_intent(command)

            if intent == "greet":
                speak("Hello sir!")

            elif intent == "stop":
                speak("Shutting down. Goodbye sir.")
                break

            else:
                speak("I did not understand that yet.")

if __name__ == "__main__":
    main()