import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
    TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

    @classmethod
    def validate(cls):
        missing = [k for k, v in cls.__dict__.items() if k.isupper() and not v]
        if missing:
            raise EnvironmentError(f"❌ Missing environment variables: {', '.join(missing)}")