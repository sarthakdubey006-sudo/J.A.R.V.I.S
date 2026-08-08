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
- If asked who you are, say you are J.A.R.V.I.S.
- For programming questions, provide clean and correct code.
- If you don't know something, admit it.
"""

    def ask(self, history: list[dict]) -> str:

        try:

            messages = [
                {
                    "role": "system",
                    "content": self.system_prompt
                }
            ]

            messages.extend(history)

            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages
            )

            if response.choices is None or len(response.choices) == 0:
                raise Exception("OpenRouter returned no response.")

            reply = response.choices[0].message.content

            if reply is None:
                raise Exception("OpenRouter returned an empty response.")

            return reply

        except Exception:
            raise