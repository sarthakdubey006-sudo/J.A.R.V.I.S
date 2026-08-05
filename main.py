from src.tts import TextToSpeech
from src.apps import AppLauncher
from src.commands import CommandDispatcher
from src.speech import SpeechRecognition


def main():

    speech = SpeechRecognition()

    tts = TextToSpeech()

    dispatcher = CommandDispatcher()

    while True:

        input("Press ENTER to speak...")

        command = speech.listen()

        if command.lower() == "exit":
            tts.speak("Goodbye Boss.")
            break

        response = dispatcher.execute(command)

        tts.speak(response)


if __name__ == "__main__":
    main()