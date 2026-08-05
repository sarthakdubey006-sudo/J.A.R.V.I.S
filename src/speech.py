import sounddevice as sd
from scipy.io.wavfile import write
from faster_whisper import WhisperModel


class SpeechRecognition:

    def __init__(self):

        print("Loading Whisper model...")

        self.model = WhisperModel(
            "small",
            device="cpu",
            compute_type="int8"
        )

        print("Whisper loaded successfully.")

    def listen(self):

        duration = 5          # seconds
        sample_rate = 16000

        print("Listening...")

        audio = sd.rec(
            int(duration * sample_rate),
            samplerate=sample_rate,
            channels=1,
            dtype="int16"
        )

        sd.wait()

        write("recording.wav", sample_rate, audio)

        print("Processing...")

        segments, _ = self.model.transcribe(
        "recording.wav",
        language="en"
    )

        text = ""

        for segment in segments:
            text += segment.text

        return text.strip().lower()