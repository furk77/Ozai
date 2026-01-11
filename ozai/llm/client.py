from openai import OpenAI

class LLMClient:
    
    def __init__(self, key: str, model: str = "gpt-4o-mini"):
        self.client = OpenAI(api_key=key)
        self.model = model
        
    def generate_response(self, messages: list[dict]):
        response = self.client.chat.completions.create(
            model=self.model,
            messages=messages
        )
        return response.choices[0].message.content
        

