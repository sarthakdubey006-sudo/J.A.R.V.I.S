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

    def ask(self, history: list[dict]) -> str:

        try:

            gemini_history = []

            for message in history:
                role = message["role"]
                if role == "assistant":
                    role = "model"
                gemini_history.append(
                {
                    "role": role,
                    "parts": [
                        {
                            "text": message["content"]
                        }
                    ]
                }
            )

            response = self.client.models.generate_content(
                model=self.model,
                contents=gemini_history
            )

            reply = response.text

            if reply is None:
                raise Exception("Gemini returned an empty response.")

            return reply

        except Exception:
            raise