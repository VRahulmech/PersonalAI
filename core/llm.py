from langchain_openai import ChatOpenAI
import os
from dotenv import load_dotenv

load_dotenv()

class LLMWrapper:
    def __init__(self):
        os.environ["OPENROUTER_API_KEY"] = os.getenv("OPENROUTER_API_KEY")
        os.environ["OPENROUTER_MODEL_NAME"] = os.getenv("OPENROUTER_MODEL_NAME")

    def generate(self, messages=""):
        llm = ChatOpenAI(
            model=os.environ["OPENROUTER_MODEL_NAME"],
            base_url="https://openrouter.ai/api/v1",
            api_key=os.environ["OPENROUTER_API_KEY"]
        )
        return llm.invoke(messages)


