# audio/recorder.py

import sounddevice as sd
import numpy as np
from scipy.io.wavfile import write
import time
from pathlib import Path


SAMPLE_RATE = 16000
CHANNELS = 1
RECORD_SECONDS = 5


def record_audio(output_path: str = "input.wav",
    duration: int = RECORD_SECONDS,
    sample_rate: int = SAMPLE_RATE
) -> str:
    """
    Records audio from the microphone and saves it as a WAV file.

    Returns:
        Path to the saved audio file
    """

    print("🎤 Recording... Speak now.")
    
    audio = sd.rec(
        int(duration * sample_rate),
        samplerate=sample_rate,
        channels=CHANNELS,
        dtype=np.float32
    )

    sd.wait()  # Wait until recording is finished

    print("✅ Recording finished.")

    # Normalize audio
    audio = np.squeeze(audio)
    audio = np.int16(audio / np.max(np.abs(audio)) * 32767)

    output_path = Path(output_path)
    write(output_path, sample_rate, audio)

    return str(output_path)
