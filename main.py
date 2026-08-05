from src.tts import TextToSpeech
from src.apps import AppLauncher
from src.commands import CommandDispatcher


def main():

    tts = TextToSpeech()

    dispatcher = CommandDispatcher()

    while True:

        command = input("You: ")

        if command.lower() == "exit":
            tts.speak("Goodbye Boss.")
            break

        response = dispatcher.execute(command)

        tts.speak(response)


if __name__ == "__main__":
    main()