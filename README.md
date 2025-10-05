# WhatsApp GPT-Style Chatbot (FastAPI + Groq + Twilio)

## Overview
A WhatsApp chatbot using **FastAPI**, **Groq API** (for GPT-style responses), and **Twilio Sandbox for WhatsApp**.


## What is included
- `main.py` - FastAPI server handling Twilio WhatsApp webhook and optional TTS voice feature
- `groq_client.py` - Encapsulated Groq API client function
- `tts_helper.py` - Optional: generates TTS audio files using `gtts` and saves under `/static/` for Twilio to send as media
- `requirements.txt` - Python dependencies
- `.env.example` - Example env variables (do NOT commit real keys)
- `Procfile` - For Heroku-like deployments (optional)
- `run.sh` - Helper to create venv, install deps, and run the server locally
- `README.md` - This file

## Quick setup (development)

1. Clone or unzip this project and `cd` into the folder.
2. Create a virtual environment and activate it (REQUIRED).

```bash
python -m venv venv
# mac/linux
source venv/bin/activate
# windows (powershell)
venv\Scripts\Activate.ps1
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create a `.env` file from `.env.example` and fill in values:
```env
GROQ_API_KEY=your_groq_api_key_here
TWILIO_ACCOUNT_SID=your_twilio_sid_if_needed
TWILIO_AUTH_TOKEN=your_twilio_auth_token_if_needed
FROM_NUMBER=whatsapp:+14155238886  # Twilio sandbox 'From' number (example)
````

5. Run the FastAPI server:
```bash
uvicorn main:app --reload --port 8000
```

6. Expose your local server with ngrok (free):
```bash
ngrok http 8000
```
Copy the `https://xxxx.ngrok.io` URL and paste it into Twilio Sandbox → "WHEN A MESSAGE COMES IN" webhook (e.g. `https://xxxx.ngrok.io/webhook`).

7. Join the Twilio WhatsApp sandbox from your phone per Twilio instructions and message the sandbox number. The bot will reply.

## Voice / TTS (Optional)
The project includes an optional TTS path: when the user sends a message containing the word `voice:` the server will generate an mp3 using `gtts`, save it to `/static/`, and the Twilio TwiML response will include the public URL to the mp3 as media. When using ngrok, that file will be reachable at `https://<ngrok-id>.ngrok.io/static/<file>.mp3`.

## Notes about Groq usage
- This project is designed to use Groq's chat completions endpoint. Model name is configurable in `groq_client.py`.
- Keep your GROQ_API_KEY private. Use `.env` for local development.


