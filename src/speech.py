import wave

import numpy as np
import sounddevice as sd
from faster_whisper import WhisperModel


class SpeechRecognition:

    def __init__(self):

        print("Loading Whisper model...")

        self.model = WhisperModel(
            "small",
            device="cpu",
            compute_type="int8"
        )

        self.sample_rate = 16000
        self.chunk_size = 1024

        self.silence_threshold = 500
        self.silence_duration = 1.0

        print("Whisper loaded successfully.")

    def listen(self):

        silence_chunks = int(
            self.silence_duration * self.sample_rate / self.chunk_size
        )

        recording = []
        silent_count = 0
        recording_started = False

        print("🎤 Listening...")

        with sd.InputStream(
            samplerate=self.sample_rate,
            channels=1,
            dtype="int16",
            blocksize=self.chunk_size,
        ) as stream:

            while True:

                audio, _ = stream.read(self.chunk_size)

                audio = audio.flatten()

                volume = np.sqrt(
                    np.mean(audio.astype(np.float32) ** 2)
                )

                # Uncomment while tuning
                # print(f"Volume: {volume:.0f}")

                if volume > self.silence_threshold:

                    if not recording_started:

                        print("🗣️ Recording...")

                        recording_started = True

                    recording.append(audio)

                    silent_count = 0

                elif recording_started:

                    recording.append(audio)

                    silent_count += 1

                    if silent_count >= silence_chunks:
                        break

        if not recording:

            return ""

        audio = np.concatenate(recording)

        self.save_audio(audio)

        print("🧠 Processing...")

        return self.transcribe("recording.wav")

    def save_audio(self, audio):

        with wave.open("recording.wav", "wb") as wf:

            wf.setnchannels(1)
            wf.setsampwidth(2)
            wf.setframerate(self.sample_rate)

            wf.writeframes(audio.tobytes())

    def transcribe(self, filename):

        segments, _ = self.model.transcribe(
            filename,
            language="en"
        )

        text = ""

        for segment in segments:

            text += segment.text

        return text.strip().lower()