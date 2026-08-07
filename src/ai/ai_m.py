from src.ai.gemini import GeminiProvider
from src.ai.groq import GroqProvider
from src.ai.openrouter import OpenRouterProvider


class AI:

    def __init__(self):

        self.providers = [
            GeminiProvider(),
            GroqProvider(),
            OpenRouterProvider()
        ]

    def ask(self, prompt: str) -> str:

        last_error = None

        for provider in self.providers:

            try:
                return provider.ask(prompt)

            except Exception as e:
                print(f"🔄 {provider.name} unavailable. Trying next AI...")
                


        return "Sorry Boss, all AI providers are currently unavailable."