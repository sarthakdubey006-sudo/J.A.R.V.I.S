import os

from dotenv import load_dotenv
from groq import Groq

from src.ai.base import AIProvider

load_dotenv()


class GroqProvider(AIProvider):

    name = "Groq"

    def __init__(self):

        api_key = os.getenv("GROQ_API_KEY")

        self.client = Groq(api_key=api_key)

        self.model = "llama-3.3-70b-versatile"

        self.system_prompt = """
You are J.A.R.V.I.S., a personal AI assistant inspired by Marvel.

Rules:

- Address the user as "Boss".
- Be concise.
- Be intelligent and helpful.
- Never mention Groq or the model name.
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

            reply = response.choices[0].message.content

            if reply is None:
                raise Exception("Groq returned an empty response.")

            return reply

        except Exception:
            raise