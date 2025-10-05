import os
from fastapi import FastAPI, Request, Form
from fastapi.responses import PlainTextResponse, FileResponse
from twilio.twiml.messaging_response import MessagingResponse
from dotenv import load_dotenv

load_dotenv()

from groq_client import get_groq_response
from tts_helper import text_to_speech
import pathlib
app = FastAPI()

STATIC_DIR = pathlib.Path(__file__).parent / 'static'
STATIC_DIR.mkdir(exist_ok=True)

@app.get('/', response_class=PlainTextResponse)
def index():
    return 'WhatsApp Groq Bot is running.'

@app.get('/static/{file_name}')
def static_file(file_name: str):
    file_path = STATIC_DIR / file_name
    if file_path.exists():
        return FileResponse(file_path)
    return PlainTextResponse('Not found', status_code=404)

@app.post('/webhook')
async def webhook(Body: str = Form(...), From: str = Form(None)):
    """Twilio webhook endpoint for incoming WhatsApp messages.
       - If message contains 'voice:' prefix, bot will respond with TTS audio (media)
       - 'hi'/'hello' -> greeting, 'bye' or 'thank' -> thank-you ending
       - otherwise forwards to Groq and replies with generated text
    """
    incoming = Body.strip()
    twiml = MessagingResponse()

    lower = incoming.lower()
    # Optional voice: if message starts with 'voice:' then generate TTS and return media message
    if lower.startswith('voice:'):
        # strip the prefix and create TTS
        text = incoming[len('voice:'):].strip() or 'Hello from your chatbot'
        filename = text_to_speech(text)
        # The file will be served from /static/<filename> — make sure your public ngrok URL is set in Twilio
        # Create full public URL at runtime using X-Forwarded-Host or env (user will provide ngrok URL when testing)
        public_base = os.getenv('PUBLIC_BASE_URL')  # e.g. https://xxxx.ngrok.io
        print(f"Loaded PUBLIC_BASE_URL: {public_base}") # New print statement to confirm loading
        if not public_base:
            # respond with a helpful instruction instead of failing silently
            twiml.message('TTS file generated locally. Set PUBLIC_BASE_URL environment variable to enable media delivery.')
            return PlainTextResponse(str(twiml), media_type='application/xml')
        media_url = f"{public_base.rstrip('/')}/static/{filename}"
        msg = twiml.message('Here is the voice message:')
        msg.media(media_url)
        return PlainTextResponse(str(twiml), media_type='application/xml')

    # greeting
    elif any(keyword in lower for keyword in ('hi', 'hello', 'hey')):
        twiml.message("👋 Hi! I'm your AI WhatsApp Assistant. How can I help you today?")
        return PlainTextResponse(str(twiml), media_type='application/xml')

    elif any(keyword in lower for keyword in ('bye', 'goodbye', 'thank')):
        twiml.message('😊 Thank you for chatting! Have a great day!')
        return PlainTextResponse(str(twiml), media_type='application/xml')

    # otherwise use Groq for AI reply
    try:
        reply = get_groq_response(incoming)
    except Exception as e:
        reply = f"Sorry, I couldn't generate a response right now. Error: {e}"

    # Ensure short thank-you when user says 'end' or similar (you can tweak)
    if 'end' in lower:
        reply += "\n\n😊 Thank you for chatting!"

    twiml.message(reply)
    return PlainTextResponse(str(twiml), media_type='application/xml')
