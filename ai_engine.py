
import os
from openai import OpenAI
from google import genai


class AIEngine:

    def __init__(self):
        self.openai_key = os.getenv("OPENAI_API_KEY")
        self.gemini_key = os.getenv("GEMINI_API_KEY")

        self.openai = (
            OpenAI(api_key=self.openai_key)
            if self.openai_key else None
        )

        self.gemini = (
            genai.Client(api_key=self.gemini_key)
            if self.gemini_key else None
        )

        self.openai_model = os.getenv(
            "OPENAI_MODEL", "gpt-4.1-mini"
        )

        self.gemini_model = os.getenv(
            "GEMINI_MODEL", "gemini-2.5-flash"
        )

    def generate_response(self, message, memories=None):

        memories = memories or []

        if not self.openai and not self.gemini:
            return "AI configuration is missing."

        prompt = (
            "You are Jarvis-Ultron Hybrid AI. "
            "Be helpful, analytical and safe.\n"
            "Relevant memories: " + str(memories) +
            "\nUser: " + message
        )

        # OpenAI: Main intelligence
        if self.openai:
            try:
                response = self.openai.responses.create(
                    model=self.openai_model,
                    input=prompt
                )

                answer = response.output_text

                return answer

            except Exception as error:
                print("OpenAI unavailable:", error)

        # Gemini: Backup intelligence
        if self.gemini:
            try:
                response = self.gemini.models.generate_content(
                    model=self.gemini_model,
                    contents=prompt
                )

                return response.text

            except Exception as error:
                print("Gemini unavailable:", error)

        return "Both AI providers are currently unavailable."
