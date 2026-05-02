import os
from dotenv import load_dotenv
from crewai import LLM

load_dotenv()

class Settings:
    PROVIDER = os.getenv("LLM_PROVIDER", "").strip().lower()
    MODEL_NAME = os.getenv("MODEL_NAME", "mistral-small").strip()
    BASE_URL = (
        os.getenv("BASE_URL")
        or os.getenv("OPENAI_BASE_URL")
        or os.getenv("OPENAI_API_BASE")
    )
    API_KEY = (
        os.getenv("MISTRAL_API_KEY")
        or os.getenv("OPENAI_API_KEY")
    )

    def resolved_provider(self):
        if self.PROVIDER:
            return self.PROVIDER

        model = self.MODEL_NAME.lower()
        base_url = (self.BASE_URL or "").lower()

        if model.startswith("mistral") or "mistral.ai" in base_url:
            return "mistral"

        return "openai"

    def resolved_model_name(self):
        return self.MODEL_NAME

    def resolved_base_url(self):
        if self.BASE_URL:
            return self.BASE_URL

        if self.resolved_provider() == "mistral":
            return "https://api.mistral.ai/v1"

        return None

    def create_llm(self):
        if not self.API_KEY:
            raise ValueError(
                "LLM API key is missing. Add MISTRAL_API_KEY or OPENAI_API_KEY to .env."
            )

        return LLM(
            model=self.resolved_model_name(),
            base_url=self.resolved_base_url(),
            api_key=self.API_KEY
        )

settings = Settings()
