# main.py

from audio.recorder import record_audio
from audio.stt import SpeechToText
from llm.client import LLMClient
from llm.memory import ConversationMemory
from llm.prompts import SYSTEM_PROMPT
from audio.tts import TextToSpeech
import os
from dotenv import load_dotenv

load_dotenv("secrets.env")
API_KEY = os.getenv("API_KEY")

def main():
    stt = SpeechToText(model_size="base")
    llm = LLMClient(key=API_KEY)
    memory = ConversationMemory(system_prompt=SYSTEM_PROMPT)
    tts = TextToSpeech(key=API_KEY)
    
    while True:
        audio_path = record_audio()
        user_text = stt.transcribe(audio_path)

        if user_text.lower() in ["exit", "quit"]:
            break

        print(f"\nYou: {user_text}")

        memory.add_user(user_text)
        memory.trim()

        reply = llm.generate_response(memory.get_messages())

        memory.add_assistant(reply)

        print(f"Ozai: {reply}\n")
        tts.speak(reply)

if __name__ == "__main__":
    main()
