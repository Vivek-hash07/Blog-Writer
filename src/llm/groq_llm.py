from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv

class Groq:
    def __init__(self):
        load_dotenv()

    def get_llm(self):
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise ValueError(
                "GROQ_API_KEY is not set. Add it to your environment or .env file."
            )

        try:
            self.groq_api_key = api_key
            return ChatGroq(
                api_key=self.groq_api_key,
                model="openai/gpt-oss-120b",
            )
        except Exception as exc:
            raise ValueError("Failed to load the LLM.") from exc