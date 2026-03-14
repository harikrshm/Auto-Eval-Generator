import os
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")

CONTEXT_PARSER_MODEL = os.getenv("CONTEXT_PARSER_MODEL", "qwen/qwen3-32b")
BEHAVIOUR_SUMMARIZE_MODEL = os.getenv("BEHAVIOUR_SUMMARIZE_MODEL", "qwen/qwen3-32b")
BEHAVIOUR_REASON_MODEL = os.getenv("BEHAVIOUR_REASON_MODEL", "moonshotai/kimi-k2-instruct-0905")
RUBRIC_GENERATOR_MODEL = os.getenv("RUBRIC_GENERATOR_MODEL", "openai/gpt-oss-120b")

TEMPERATURE = 0.1
MAX_TOKENS = 4000
