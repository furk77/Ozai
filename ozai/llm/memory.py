# llm/memory.py

class ConversationMemory:
    def __init__(self, system_prompt: str):
        self.messages = [
            {"role": "system", "content": system_prompt}
        ]

    def add_user(self, text: str):
        self.messages.append({"role": "user", "content": text})

    def add_assistant(self, text: str):
        self.messages.append({"role": "assistant", "content": text})

    def get_messages(self):
        return self.messages

    def trim(self, max_messages: int = 10):
        """
        Keep system prompt + last N messages
        """
        system = self.messages[0]
        recent = self.messages[-max_messages:]
        self.messages = [system] + recent
