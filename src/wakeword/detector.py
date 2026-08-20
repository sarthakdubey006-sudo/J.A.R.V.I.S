import numpy as np
import sounddevice as sd
import msvcrt

from openwakeword.model import Model


class WakeWordDetector:

    def __init__(self):

        self.model = Model(
            wakeword_models=["hey_jarvis"],
            inference_framework="onnx"
        )

        self.sample_rate = 16000
        self.chunk_size = 1280

    def listen(self):

        print('🎙️ Listening for "Hey Jarvis"...')

        with sd.InputStream(
            samplerate=self.sample_rate,
            channels=1,
            dtype="int16",
            blocksize=self.chunk_size
        ) as stream:

            while True:

                if msvcrt.kbhit():
                    key = msvcrt.getwch()

                    if key == "\r":
                        print("⌨️ Enter pressed!")
                        return True
                

                audio, _ = stream.read(self.chunk_size)

                audio = np.squeeze(audio)

                prediction = self.model.predict(audio)

                score = prediction.get("hey_jarvis", 0)

                if score > 0.5:

                    print("🎙️ Wake word detected!")

                    return True