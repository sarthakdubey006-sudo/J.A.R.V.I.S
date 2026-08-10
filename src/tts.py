
import os
import threading
import warnings

import numpy as np
import sounddevice as sd
from kokoro import KPipeline


# ---------------------------------
# Clean up known non-critical warnings
# ---------------------------------

warnings.filterwarnings(
    "ignore",
    message=r"dropout option adds dropout after all but last recurrent layer.*"
)

warnings.filterwarnings(
    "ignore",
    message=r".*torch\.nn\.utils\.weight_norm.*deprecated.*"
)

warnings.filterwarnings(
    "ignore",
    message=r".*weight_norm is deprecated.*"
)

# Hugging Face Windows symlink warning
os.environ["HF_HUB_DISABLE_SYMLINKS_WARNING"] = "1"


class TextToSpeech:

    def __init__(self):

        # -----------------------------
        # Portable eSpeak-NG
        # -----------------------------

        base_dir = os.path.abspath(
            os.path.join(os.path.dirname(__file__), "..")
        )

        espeak_dir = os.path.join(
            base_dir,
            "runtime",
            "espeak-ng"
        )

        espeak_data = os.path.join(
            espeak_dir,
            "espeak-ng-data"
        )

        os.environ["ESPEAK_DATA_PATH"] = espeak_data

        os.environ["PATH"] = (
            espeak_dir
            + os.pathsep
            + os.environ.get("PATH", "")
        )

        # -----------------------------
        # Kokoro
        # -----------------------------

        print("Loading Kokoro...")

        self.pipeline = KPipeline(
            lang_code="b",
            repo_id="hexgrad/Kokoro-82M"
        )

        self.voice = "bm_george"
        self.sample_rate = 24000

        # -----------------------------
        # State
        # -----------------------------

        self._stop_event = threading.Event()

        self._thread = None

        self._busy = False

        self._lock = threading.Lock()

    # =================================
    # SPEAK
    # =================================

    def speak(self, text):

        self.stop()

        self._stop_event.clear()

        with self._lock:
            self._busy = True

        self._thread = threading.Thread(
            target=self._speak_worker,
            args=(text,),
            daemon=True
        )

        self._thread.start()

    # =================================
    # WORKER
    # =================================

    def _speak_worker(self, text):

        try:

            generator = self.pipeline(
                text,
                voice=self.voice
            )

            for _, _, audio in generator:

                if self._stop_event.is_set():
                    return

                audio = np.asarray(
                    audio,
                    dtype=np.float32
                )

                stream = sd.OutputStream(
                    samplerate=self.sample_rate,
                    channels=1,
                    dtype="float32"
                )

                stream.start()

                try:

                    chunk_size = 1024

                    for start in range(
                        0,
                        len(audio),
                        chunk_size
                    ):

                        if self._stop_event.is_set():
                            return

                        end = min(
                            start + chunk_size,
                            len(audio)
                        )

                        stream.write(
                            audio[start:end]
                        )

                finally:

                    stream.stop()
                    stream.close()

        except Exception as e:

            print(f"TTS Error: {e}")

        finally:

            sd.stop()

            with self._lock:
                self._busy = False

    # =================================
    # STOP
    # =================================

    def stop(self):

        self._stop_event.set()

        sd.stop()

        thread = self._thread

        if (
            thread is not None
            and thread.is_alive()
            and thread is not threading.current_thread()
        ):

            thread.join(timeout=0.5)

        self._thread = None

        with self._lock:
            self._busy = False

    # =================================
    # BUSY
    # =================================

    def is_busy(self):

        with self._lock:
            return self._busy

    # =================================
    # SPEAKING
    # =================================

    def is_speaking(self):

        return self.is_busy()


# IMPORTANT:
# One global TTS instance only.

tts = TextToSpeech()
