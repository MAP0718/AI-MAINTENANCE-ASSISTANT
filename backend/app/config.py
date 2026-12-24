from dotenv import load_dotenv
import os

load_dotenv()

GROQ_MODEL=os.getenv("GROQ_MODEL")
GROQ_KEY=os.getenv("GROQ_API_KEY")
