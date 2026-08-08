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

        self.history = []

        self.max_history = 20

    def ask(self, prompt: str) -> str:

        self.history.append(
            {
                "role": "user",
                "content": prompt
            }
        )

        for provider in self.providers:

            try:

                reply = provider.ask(self.history)

                self.history.append(
                    {
                        "role": "assistant",
                        "content": reply
                    }
                )

                if len(self.history) > self.max_history:
                    self.history = self.history[-self.max_history:]

                return reply

            except Exception as e:

                print(
                    f"🔄 {provider.name} unavailable. Trying next AI..."
                )

                

        return "Sorry Boss, all AI providers are currently unavailable."

    def clear_memory(self):

        self.history = []