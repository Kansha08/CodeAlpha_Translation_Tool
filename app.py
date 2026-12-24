import streamlit as st
from translator_service import LANGUAGES, translate_text, text_to_speech_bytes

st.set_page_config(page_title="Language Translation Tool", page_icon="🌐", layout="centered")
st.title("🌐 Language Translation Tool")


col1, col2 = st.columns(2)
lang_names = list(LANGUAGES.keys())

with col1:
    source_name = st.selectbox("Source Language", lang_names, index=0)

with col2:
    target_names = [name for name in lang_names if name != "Auto Detect"]
    default_idx = target_names.index("Tamil") if "Tamil" in target_names else 0
    target_name = st.selectbox("Target Language", target_names, index=default_idx)

source_text = st.text_area(
    "Enter text to translate",
    height=150,
    placeholder="Type a sentence or paragraph...",
)

if st.button("Translate", type="primary"):
    if not source_text.strip():
        st.warning("Please enter some text first.")
    else:
        try:
            with st.spinner("Translating..."):
                translated = translate_text(
                    source_text,
                    LANGUAGES[source_name],
                    LANGUAGES[target_name],
                )
            st.session_state["translated_text"] = translated
            st.session_state["target_code"] = LANGUAGES[target_name]
        except Exception as exc:
            st.error(f"Translation failed: {exc}")

if "translated_text" in st.session_state and st.session_state["translated_text"]:
    translated_text = st.session_state["translated_text"]
    target_code = st.session_state["target_code"]

    st.subheader("Translated Output")
    st.code(translated_text, language=None)

    if st.button("🔊 Generate Speech"):
        try:
            audio_buf = text_to_speech_bytes(translated_text, target_code)
            if audio_buf:
                st.audio(audio_buf, format="audio/mp3")
            else:
                st.info("Text-to-speech is not available for this language.")
        except Exception as exc:
            st.error(f"Audio generation failed: {exc}")
