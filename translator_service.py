from io import BytesIO
import requests
from gtts import gTTS

HEADERS = {"User-Agent": "Mozilla/5.0"}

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


def _translate_google_gtx(text: str, source_lang: str, target_lang: str) -> str:
    url = "https://translate.googleapis.com/translate_a/single"
    params = {
        "client": "gtx",
        "sl": source_lang or "auto",
        "tl": target_lang,
        "dt": "t",
        "q": text,
    }
    resp = requests.get(url, params=params, headers=HEADERS, timeout=10)
    resp.raise_for_status()
    data = resp.json()

    if not isinstance(data, list) or not data or not isinstance(data[0], list):
        raise RuntimeError("Unexpected translation response format.")

    translated = "".join(part[0] for part in data[0] if part and part[0]).strip()
    if not translated:
        raise RuntimeError("No translation returned.")
    return translated


def _translate_mymemory(text: str, source_lang: str, target_lang: str) -> str:
    src = "en" if (not source_lang or source_lang == "auto") else source_lang
    resp = requests.get(
        "https://api.mymemory.translated.net/get",
        params={"q": text, "langpair": f"{src}|{target_lang}"},
        headers=HEADERS,
        timeout=10,
    )
    resp.raise_for_status()
    payload = resp.json()
    translated = (
        payload.get("responseData", {}).get("translatedText", "") or ""
    ).strip()
    if not translated or translated.upper().startswith("MYMEMORY WARNING"):
        raise RuntimeError("MyMemory fallback returned no valid translation.")
    return translated


def translate_text(text: str, source_lang: str, target_lang: str) -> str:
    cleaned = text.strip()
    if not cleaned:
        return ""
    if source_lang != "auto" and source_lang == target_lang:
        return cleaned

    try:
        return _translate_google_gtx(cleaned, source_lang, target_lang)
    except Exception as primary_err:
        try:
            return _translate_mymemory(cleaned, source_lang, target_lang)
        except Exception as fallback_err:
            raise RuntimeError(
                f"Primary and fallback translation failed ({primary_err}; {fallback_err})"
            ) from fallback_err


def text_to_speech_bytes(text: str, target_lang: str) -> BytesIO | None:
    tts_lang = TTS_SUPPORTED.get(target_lang)
    if not tts_lang or not text.strip():
        return None
    audio_buffer = BytesIO()
    tts = gTTS(text=text, lang=tts_lang)
    tts.write_to_fp(audio_buffer)
    audio_buffer.seek(0)
    return audio_buffer
