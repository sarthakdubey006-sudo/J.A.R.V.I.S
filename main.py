from src.tts import TextToSpeech


def main():
    tts = TextToSpeech()
    tts.speak("I am .... IRON MAN.")


if __name__ == "__main__":
    main()