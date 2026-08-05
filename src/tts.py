import pyttsx3

class TextToSpeech:
    def __init__(self):
        self.engine = pyttsx3.init()
        self.engine.setProperty("rate", 180)
        self.engine.setProperty("volume", 1.0)
        voices = self.engine.getProperty("voices")
        if voices:
            self.engine.setProperty("voice", voices[0].id)
    def speak(self, text: str):
        """
        Speak the given text.
        """
        print(f"Jarvis: {text}")

        self.engine.say(text)
        self.engine.runAndWait()