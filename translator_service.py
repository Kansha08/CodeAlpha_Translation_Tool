from io import BytesIO
import requests
from gtts import gTTS

LANGUAGES = {
    "English": "en",
    "Tamil": "ta",
    "Hindi": "hi",
    "Spanish": "es",
    "French": "fr",
    "German": "de",
    "Japanese": "ja",
    "Korean": "ko",
    "Arabic": "ar",
}

TTS_SUPPORTED = {
    "en": "en",
    "ta": "ta",
    "hi": "hi",
    "es": "es",
    "fr": "fr",
    "de": "de",
    "ja": "ja",
    "ko": "ko",
    "ar": "ar",
}


def translate_text(text: str, source_lang: str, target_lang: str) -> str:
    cleaned = text.strip()
    if not cleaned:
        return ""
    if source_lang == target_lang:
        return cleaned

    url = "https://translate.googleapis.com/translate_a/single"
    params = {
        "client": "gtx",
        "sl": source_lang,
        "tl": target_lang,
        "dt": "t",
        "q": cleaned,
    }
    resp = requests.get(url, params=params, timeout=10)
    resp.raise_for_status()
    data = resp.json()

    translated = "".join(part[0] for part in data[0] if part and part[0]).strip()
    if not translated:
        raise RuntimeError("No translation returned.")
    return translated


def text_to_speech_bytes(text: str, target_lang: str) -> BytesIO | None:
    tts_lang = TTS_SUPPORTED.get(target_lang)
    if not tts_lang or not text.strip():
        return None
    audio_buffer = BytesIO()
    tts = gTTS(text=text, lang=tts_lang)
    tts.write_to_fp(audio_buffer)
    audio_buffer.seek(0)
    return audio_buffer
