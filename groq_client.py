import os, requests
from dotenv import load_dotenv
load_dotenv()

GROQ_API_KEY = os.getenv('GROQ_API_KEY')
GROQ_MODEL = os.getenv('GROQ_MODEL', 'llama3-8b-8192')
GROQ_URL = 'https://api.groq.com/openai/v1/chat/completions'

def get_groq_response(user_message: str, system_prompt: str = "You are a helpful friendly WhatsApp chatbot.") -> str:
    """Call Groq chat completions and return the assistant text reply."""
    if not GROQ_API_KEY:
        raise RuntimeError('GROQ_API_KEY not set in environment')
    headers = {
        'Authorization': f'Bearer {GROQ_API_KEY}',
        'Content-Type': 'application/json'
    }
    payload = {
        'model': GROQ_MODEL,
        'messages': [
            {'role': 'system', 'content': system_prompt},
            {'role': 'user', 'content': user_message}
        ],
        # optional params for better results, tweak as needed
        'max_tokens': 300,
        'temperature': 0.7
    }
    resp = requests.post(GROQ_URL, headers=headers, json=payload, timeout=20)
    resp.raise_for_status()
    data = resp.json()
    # Safe path for typical response shape
    try:
        return data['choices'][0]['message']['content'].strip()
    except Exception:
        # fallback to raw text if structure differs
        return data.get('text') or str(data)
