from src.tts import TextToSpeech
from src.apps import AppLauncher
from src.commands import CommandDispatcher
from src.speech import SpeechRecognition


def main():

    tts = TextToSpeech()
    speech = SpeechRecognition()
    dispatcher = CommandDispatcher()

    while True:

        print("\n🎤 Listening...")

        command = speech.listen()
        if not command:
            continue

        print(f"\n👤 You: {command}")

        print("\n🧠 Thinking...")

        running, response = dispatcher.execute(command)


        tts.speak(response)

        if not running:
            break


if __name__ == "__main__":
    main()