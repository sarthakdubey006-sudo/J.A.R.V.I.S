from src.tts import TextToSpeech
from src.apps import AppLauncher
from src.commands import CommandDispatcher
from src.speech import SpeechRecognition
from src.wakeword import WakeWordDetector


def main():

    tts = TextToSpeech()
    speech = SpeechRecognition()
    dispatcher = CommandDispatcher()
    wakeword = WakeWordDetector()

    print('\n🟢 J.A.R.V.I.S. is ready.')
    print('🎙️ Say "Hey Jarvis" to wake me.')

    while True:

        wakeword.listen()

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