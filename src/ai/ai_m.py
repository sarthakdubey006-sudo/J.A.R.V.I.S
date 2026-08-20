from src.ai.gemini import GeminiProvider
from src.ai.groq import GroqProvider
from src.ai.openrouter import OpenRouterProvider
from src.memory import Memory


class AI:

    def __init__(self):

        self.providers = [
            GeminiProvider(),
            GroqProvider(),
            OpenRouterProvider()
        ]

        self.history = []

        self.max_history = 20

        self.memory = Memory()

    def ask(self, prompt: str) -> str:

        
        memory_results = self.memory.search(prompt)

        if memory_results:
            memory_context = "\n".join(
                f"{memory[1]}"
                for memory in memory_results
            )

            memory_prompt = (
                "Relevant information remembered about the user:\n"
                f"{memory_context}\n\n"
                f"Current user request: {prompt}"
            )
        else:
            memory_prompt = prompt

        self.history.append(
                    {
                        "role": "user",
                        "content": memory_prompt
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