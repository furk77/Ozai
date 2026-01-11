# audio/stt.py

import whisper
from pathlib import Path


class SpeechToText:
    def __init__(self, model_size: str = "base"):
        print("Loading Whisper model...")
        self.model = whisper.load_model(model_size)
        print("Whisper model loaded.")

    def transcribe(self, audio_path: str) -> str:
        """
        Transcribes a WAV audio file to text.
        """
        audio_path = Path(audio_path)

        if not audio_path.exists():
            raise FileNotFoundError(f"Audio file not found: {audio_path}")

        result = self.model.transcribe(str(audio_path))
        text = result["text"].strip()

        return text
