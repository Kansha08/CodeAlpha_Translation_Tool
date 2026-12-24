from io import BytesIO
from deep_translator import MyMemoryTranslator, GoogleTranslator
from gtts import gTTS

LANGUAGES = {
    "Auto Detect": "auto",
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

MYMEMORY_CODES = {
    "en": "en-US",
    "ta": "ta-IN",
    "hi": "hi-IN",
    "es": "es-ES",
    "fr": "fr-FR",
    "de": "de-DE",
    "ja": "ja-JP",
    "ko": "ko-KR",
    "ar": "ar-SA",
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
    if source_lang == target_lang and source_lang != "auto":
        return cleaned

    try:
        return GoogleTranslator(source=source_lang, target=target_lang).translate(cleaned)
    except Exception:
        src = MYMEMORY_CODES.get(source_lang, "en-US") if source_lang != "auto" else "en-US"
        tgt = MYMEMORY_CODES.get(target_lang, "en-US")
        return MyMemoryTranslator(source=src, target=tgt).translate(cleaned)


def text_to_speech_bytes(text: str, target_lang: str) -> BytesIO | None:
    tts_lang = TTS_SUPPORTED.get(target_lang)
    if not tts_lang or not text.strip():
        return None
    audio_buffer = BytesIO()
    tts = gTTS(text=text, lang=tts_lang)
    tts.write_to_fp(audio_buffer)
    audio_buffer.seek(0)
    return audio_buffer
