import os
from pathlib import Path
from dotenv import load_dotenv

# Load .env from this backend folder explicitly
env_path = Path(__file__).parent / '.env'
load_dotenv(dotenv_path=env_path)

def _get_env(key_primary: str, key_fallback: str = None):
	val = os.getenv(key_primary)
	if val is None and key_fallback:
		val = os.getenv(key_fallback)
	return val.strip() if isinstance(val, str) else val

# Export the expected names for services
OPENAI_API_KEY = _get_env("OPENAI_API_KEY", "OPEN_API_KEY")
CLAUDE_API_KEY = _get_env("CLAUDE_API_KEY")
GEMINI_API_KEY = _get_env("GEMINI_API_KEY")