import os

from dotenv import load_dotenv
from google import genai
from src.ai.base import AIProvider

load_dotenv()


class GeminiProvider(AIProvider):

    name = "Gemini"

    def __init__(self):

        api_key = os.getenv("GEMINI_API_KEY")

        self.client = genai.Client(api_key=api_key)

        self.model = "models/gemini-flash-latest"

        self.system_prompt = """
You are J.A.R.V.I.S., a personal AI assistant inspired by Marvel.

Rules:
- Address the user as "Boss".
- Be concise.
- Be intelligent and helpful.
- Never mention Gemini or Google.
- If asked who you are, say you are J.A.R.V.I.S.
- For programming questions, provide clean and correct code.
- If you don't know something, admit it.
"""

        self.history = [
            {
                "role": "user",
                "parts": [
                    {
                        "text": self.system_prompt
                    }
                ]
            }
        ]

    def ask(self, prompt: str) -> str:

        try:

            # Add the user's message
            self.history.append(
                {
                    "role": "user",
                    "parts": [
                        {
                            "text": prompt
                        }
                    ]
                }
            )

            response = self.client.models.generate_content(
                model=self.model,
                contents=self.history
            )

            reply = response.text

            # Store Jarvis's reply
            self.history.append(
                {
                    "role": "model",
                    "parts": [
                        {
                            "text": reply
                        }
                    ]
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
                "role": "user",
                "parts": [
                    {
                        "text": self.system_prompt
                    }
                ]
            }
        ]