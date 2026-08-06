from src.tts import TextToSpeech
from src.apps import AppLauncher
from src.commands import CommandDispatcher
from src.speech import SpeechRecognition


def main():

    tts = TextToSpeech()
    speech = SpeechRecognition()
    dispatcher = CommandDispatcher()

    while True:

        input("Press ENTER to speak...")

        command = speech.listen()

        print(f"You: {command}")

        running, response = dispatcher.execute(command)

        tts.speak(response)

        if not running:
            break


if __name__ == "__main__":
    main()