# Carrega configurações sem expor credenciais.
import os
from dotenv import load_dotenv
load_dotenv()
PROVIDER = os.getenv('AI_PROVIDER', 'groq').lower()
PROVIDERS = {
    'groq': ('https://api.groq.com/openai/v1', os.getenv('GROQ_API_KEY'), os.getenv('GROQ_MODEL', 'llama-3.3-70b-versatile')),
    'gemini': ('https://generativelanguage.googleapis.com/v1beta/openai/', os.getenv('GEMINI_API_KEY'), os.getenv('GEMINI_MODEL', 'gemini-2.5-flash')),
}
ORIGINS = [x.strip() for x in os.getenv('ALLOWED_ORIGINS', 'http://localhost:5500').split(',') if x.strip() and x.strip() != '*']
