# audio/tts_openai.py

from openai import OpenAI
from pathlib import Path
import sounddevice as sd
import scipy.io.wavfile as wav
import tempfile

class TextToSpeech:
    def __init__(self, key: str, voice="ash"):
        self.client = OpenAI(api_key=key)
        self.voice = voice

    def speak(self, text: str):
        # Temporary audio file
        with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as f:
            audio_path = Path(f.name)

        # Generate speech
        response = self.client.audio.speech.create(
            model="gpt-4o-mini-tts",
            voice=self.voice,
            input=text,
            response_format="wav"
        )

        # Save audio
        with open(audio_path, "wb") as f:
            f.write(response.content)

        # Play audio
        sample_rate, audio_data = wav.read(audio_path)
        sd.play(audio_data, sample_rate)
        sd.wait()

        audio_path.unlink(missing_ok=True)
