import os, hashlib, pathlib
from gtts import gTTS

STATIC_DIR = pathlib.Path(__file__).parent / 'static'
STATIC_DIR.mkdir(exist_ok=True)

def text_to_speech(text: str, lang: str = 'en') -> str:
    """Generate TTS mp3 and return relative path under static (e.g. static/abcd.mp3)"""
    # filename based on hash of text for reuse
    h = hashlib.sha1(text.encode('utf-8')).hexdigest()[:12]
    filename = f'tts_{h}.mp3'
    out_path = STATIC_DIR / filename
    if out_path.exists():
        return str(out_path.name)
    tts = gTTS(text=text, lang=lang)
    tts.save(str(out_path))
    return str(out_path.name)
