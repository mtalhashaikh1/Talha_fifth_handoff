import os
from dotenv import load_dotenv
from agents import AsyncOpenAI, OpenAIChatCompletionsModel, OpenAIProvider
from agents.run import RunConfig

# Environment variables load karein
load_dotenv(override=True)
gemini_api_key = os.getenv("GEMINI_API_KEY")

if not gemini_api_key:
    raise ValueError("GEMINI_API_KEY is not set. Please ensure it is defined in your .env file.")

# Gemini ka client setup
external_client = AsyncOpenAI(
    api_key=gemini_api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

# Model aur Provider setup
model_instance = OpenAIChatCompletionsModel(
    model="gemini-flash-latest",
    openai_client=external_client
)

provider_instance = OpenAIProvider(
    openai_client=external_client
)

# Config export karne ke liye taake main.py ise use kar sake
config = RunConfig(
    model=model_instance,
    model_provider=provider_instance,
    tracing_disabled=True
)