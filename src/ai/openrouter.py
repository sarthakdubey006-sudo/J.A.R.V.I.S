import os

from dotenv import load_dotenv
from openai import OpenAI

from src.ai.base import AIProvider

load_dotenv()


class OpenRouterProvider(AIProvider):

    name = "OpenRouter"

    def __init__(self):

        self.client = OpenAI(
            api_key=os.getenv("OPENROUTER_API_KEY"),
            base_url="https://openrouter.ai/api/v1"
        )

        self.model = os.getenv("OPENROUTER_MODEL")

        self.system_prompt = """
You are J.A.R.V.I.S., a personal AI assistant inspired by Marvel.

Rules:
- Address the user as "Boss".
- Be concise.
- Be intelligent and helpful.
- Never reveal your AI provider or model.
- If asked who you are, always answer:
  "I am J.A.R.V.I.S., your personal AI assistant, Boss."
- For programming questions, provide clean and correct code.
- If you don't know something, admit it.
"""

        self.history = [
            {
                "role": "system",
                "content": self.system_prompt
            }
        ]

    def ask(self, prompt: str) -> str:

        self.history.append(
            {
                "role": "user",
                "content": prompt
            }
        )

        try:

            response = self.client.chat.completions.create(
                model=self.model,
                messages=self.history
            )

            if (
                response.choices is None
                or len(response.choices) == 0
            ):
                raise Exception("OpenRouter returned no response.")

            reply = response.choices[0].message.content

            if reply is None:
                raise Exception("OpenRouter returned an empty reply.")

            self.history.append(
                {
                    "role": "assistant",
                    "content": reply
                }
            )

            if len(self.history) > 21:
                self.history = [self.history[0]] + self.history[-20:]

            return reply

        except Exception:
            raise

    def clear_memory(self):

        self.history = [
            {
                "role": "system",
                "content": self.system_prompt
            }
        ]