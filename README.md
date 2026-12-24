# Language Translation Tool

A Streamlit app for translating text with Google Translate and a MyMemory fallback. It also supports text-to-speech with gTTS.

## Features

- Select source and target languages, including automatic source detection.
- Translate words, sentences, and paragraphs.
- Copy the translated output from the result box.
- Generate and play speech for supported languages.

## Run locally

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
streamlit run app.py
```

Translation and speech generation require an internet connection.
