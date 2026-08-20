import time

from src.tts import tts
from src.commands import CommandDispatcher
from src.speech import SpeechRecognition
from src.wakeword import WakeWordDetector




def main():

    speech = SpeechRecognition()
    dispatcher = CommandDispatcher()
    wakeword = WakeWordDetector()

    print("\n🟢 J.A.R.V.I.S. is ready.")
    print('🎙️ Say "Hey Jarvis" to wake me.')

    while True:

        # -----------------------------
        # Wake Word
        # -----------------------------

        wakeword.listen()

        print("\n🎤 Listening...")

        # -----------------------------
        # User Command
        # -----------------------------

        command = speech.listen()

        if not command:
            continue

        print(f"\n👤 You: {command}")

        # -----------------------------
        # Command Processing
        # -----------------------------

        print("\n🧠 Thinking...")

        running, response = dispatcher.execute(command)

        # -----------------------------
        # Exit
        # -----------------------------

        if not running:

            tts.stop()

            print(f"\n🤖 J.A.R.V.I.S.: {response}")

            break

        # -----------------------------
        # Show Response
        # -----------------------------

        print(f"\n🤖 J.A.R.V.I.S.: {response}")

        # -----------------------------
        # Speak Response
        # -----------------------------

        tts.speak(response)

        # -----------------------------
        # Wait for TTS
        # -----------------------------

        while tts.is_busy():

            time.sleep(0.05)


if __name__ == "__main__":
    main()