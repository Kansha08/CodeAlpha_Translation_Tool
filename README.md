# LinguaTranslate (Language Translation Tool)

A Streamlit web app for translating text (with Tamil and multi-language support) and generating spoken audio with `gTTS`, including swap, clear, copy, MP3 download, and recent translation history.

## Live Demo

- **Repository:** https://github.com/Kansha08/CodeAlpha_Translation_Tool
- **Streamlit App:** https://kansha08-codealpha-translation-tool-app-pchiki.streamlit.app/

## Features

- Source and target language selection, including **Auto Detect** (with **Swap** disabled when `Auto Detect` is selected).
- Character counter and limit enforcement (`0 / 5000`), plus validation for empty input, same source/target language, offline state, and API errors.
- Copy translated output (with clipboard attempt, `Copied!` feedback, and selectable fallback text), generate & play audio in-page, and download the generated MP3.
- Recent translations history (last 5 items) with a **Clear History** button.

## API & Library Disclosure

- **Translation:** Uses unofficial Google Translate endpoints (via `requests` / `deep-translator`) with a MyMemory fallback—**not** an official Google Cloud Translation or Microsoft Translator paid API key.
- **Speech Synthesis:** Uses `gTTS` (requires internet access).

## Secrets & Security

- Keep any API keys or secrets in `.env` or `.streamlit/secrets.toml` and ensure both are listed in `.gitignore` (never commit keys to GitHub).

## Screenshots & Demo

- Add screenshots under `screenshots/` (e.g., idle view, English-to-Tamil translation with audio player, error/validation state).
- Include a short demo video link or file showing translation, speech generation, and copy.

## Run locally

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
streamlit run app.py --server.port 8502
```