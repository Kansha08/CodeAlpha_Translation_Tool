import html
import streamlit as st
from translator_service import LANGUAGES, translate_text, text_to_speech_bytes

st.set_page_config(page_title="LinguaTranslate", page_icon="🌐", layout="wide")

st.session_state.setdefault("source_text", "")
st.session_state.setdefault("translated_text", "")
st.session_state.setdefault("last_target_code", "ta")
st.session_state.setdefault("audio_bytes", None)
st.session_state.setdefault("recent_translations", [])
st.session_state.setdefault("status_msg", None)

lang_names = list(LANGUAGES.keys())
target_names = [name for name in lang_names if name != "Auto Detect"]
default_target_idx = target_names.index("Tamil") if "Tamil" in target_names else 0

st.session_state.setdefault("source_lang_name", lang_names[0])
st.session_state.setdefault("target_lang_name", target_names[default_target_idx])

st.markdown(
    """
    <style>
        header[data-testid="stHeader"] {
            background: rgba(11, 16, 32, 0.85) !important;
            backdrop-filter: blur(10px);
            border-bottom: 1px solid rgba(99, 102, 241, 0.25);
        }
        header[data-testid="stHeader"] * {
            color: #CBD5E1 !important;
        }
        .stApp {
            background: radial-gradient(circle at 20% 0%, #17254d 0%, #0B1020 52%, #060913 100%);
            color: #E6EDF7;
        }
        .block-container {
            padding-top: 3.4rem;
            padding-bottom: 2rem;
            max-width: 1240px;
        }
        label, .stMarkdown, .stCaption, [data-testid="stWidgetLabel"] p {
            color: #E6EDF7 !important;
        }
        .header-bar {
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            gap: 12px;
            background: rgba(18, 26, 46, 0.92);
            border: 1px solid rgba(99, 102, 241, 0.30);
            border-radius: 16px;
            padding: 15px 22px;
            margin-bottom: 22px;
            box-shadow: 0 12px 32px rgba(0, 0, 0, 0.35);
        }
        .header-title {
            font-size: 1.55rem;
            font-weight: 700;
            margin: 0;
            letter-spacing: -0.02em;
            color: #E6EDF7;
        }
        .header-sub {
            font-size: 0.86rem;
            color: #9FB0CC;
            margin: 2px 0 0 0;
        }
        .status-pill {
            display: inline-flex;
            align-items: center;
            gap: 8px;
            padding: 6px 14px;
            border-radius: 999px;
            background: rgba(16, 185, 129, 0.14);
            border: 1px solid rgba(52, 211, 153, 0.45);
            color: #6EE7B7;
            font-size: 0.82rem;
            font-weight: 600;
        }
        .status-dot {
            width: 8px;
            height: 8px;
            border-radius: 50%;
            background: #10B981;
        }
        div[data-testid="stVerticalBlockBorderWrapper"] {
            background: rgba(17, 24, 43, 0.90);
            border: 1px solid rgba(99, 102, 241, 0.30);
            border-radius: 18px;
            padding: 8px 10px;
            box-shadow: 0 0 0 1px rgba(20, 184, 166, 0.08), 0 16px 36px rgba(0, 0, 0, 0.35);
        }
        [data-baseweb="select"] > div,
        .stTextArea textarea {
            background-color: #0C1324 !important;
            color: #E6EDF7 !important;
            border-color: rgba(99, 102, 241, 0.30) !important;
        }
        .stTextArea textarea::placeholder {
            color: #9FB0CC !important;
            opacity: 1;
        }
        .output-card {
            min-height: 190px;
            background: #0C1324;
            border: 1px solid rgba(99, 102, 241, 0.30);
            border-radius: 12px;
            padding: 14px 16px;
            font-size: 1.05rem;
            line-height: 1.6;
            color: #F1F5F9;
            white-space: pre-wrap;
            margin-bottom: 12px;
        }
        .output-placeholder {
            color: #9FB0CC;
            font-style: italic;
        }
        .mid-spacer {
            height: 112px;
        }
        .char-count {
            font-size: 0.82rem;
            color: #9FB0CC;
            padding-top: 10px;
        }
        .recent-card {
            background: rgba(17, 24, 43, 0.90);
            border: 1px solid rgba(99, 102, 241, 0.30);
            border-radius: 14px;
            padding: 14px 16px;
            height: 100%;
            box-shadow: 0 12px 32px rgba(0, 0, 0, 0.35);
        }
        .recent-meta {
            font-size: 0.78rem;
            color: #5EEAD4;
            font-weight: 600;
            margin-bottom: 6px;
        }
        .recent-pair {
            font-size: 0.92rem;
            color: #E6EDF7;
            word-wrap: break-word;
        }
        div.stButton > button {
            min-height: 44px;
            border-radius: 12px;
            border: 1px solid #324163;
            background: #19233D;
            color: #E6EDF7;
            font-weight: 600;
        }
        div.stButton > button:disabled {
            background: #12192C !important;
            color: #64748B !important;
            border-color: rgba(99, 102, 241, 0.25) !important;
            opacity: 0.85;
        }
        div.stButton > button[kind="primary"] {
            background: linear-gradient(135deg, #0EA5A4 0%, #6366F1 100%);
            color: #FFFFFF;
            border: none;
            box-shadow: 0 8px 22px rgba(79, 70, 229, 0.30);
        }
        @media (max-width: 768px) {
            .block-container {
                padding: 2.8rem 0.75rem 1.5rem 0.75rem;
            }
            .mid-spacer {
                height: 6px;
            }
            .output-card {
                min-height: 140px;
            }
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="header-bar">
        <div>
            <p class="header-title">🌐 LinguaTranslate</p>
            <p class="header-sub">Fast text translation &amp; speech synthesis</p>
        </div>
        <div class="status-pill"><span class="status-dot"></span>API Connected</div>
    </div>
    """,
    unsafe_allow_html=True,
)

left_col, mid_col, right_col = st.columns([5, 1.35, 5], gap="medium")

with left_col:
    with st.container(border=True):
        source_name = st.selectbox("Source Language", lang_names, key="source_lang_name")
        source_text = st.text_area(
            "Source Text",
            height=190,
            placeholder="Type a word, sentence, or paragraph...",
            key="source_text",
            label_visibility="collapsed",
        )
        meta_left, meta_right = st.columns([3, 1.2])
        with meta_left:
            st.markdown(f'<div class="char-count">{len(source_text)} characters</div>', unsafe_allow_html=True)
        with meta_right:
            if st.button("Clear", use_container_width=True):
                st.session_state["source_text"] = ""
                st.session_state["translated_text"] = ""
                st.session_state["audio_bytes"] = None
                st.session_state["status_msg"] = None
                st.rerun()

with mid_col:
    st.markdown('<div class="mid-spacer"></div>', unsafe_allow_html=True)
    swap_disabled = source_name == "Auto Detect" or source_name not in target_names
    if st.button("Swap ⇄", help="Swap languages", disabled=swap_disabled, use_container_width=True):
        prev_src = st.session_state["source_lang_name"]
        prev_tgt = st.session_state["target_lang_name"]
        st.session_state["source_lang_name"] = prev_tgt
        st.session_state["target_lang_name"] = prev_src
        if st.session_state["translated_text"]:
            st.session_state["source_text"] = st.session_state["translated_text"]
            st.session_state["translated_text"] = ""
            st.session_state["audio_bytes"] = None
        st.rerun()

    st.markdown("<div style='height: 10px;'></div>", unsafe_allow_html=True)
    translate_clicked = st.button("Translate", type="primary", use_container_width=True)

with right_col:
    with st.container(border=True):
        target_name = st.selectbox("Target Language", target_names, key="target_lang_name")
        translated_output = st.session_state.get("translated_text", "")
        if translated_output:
            safe_output = html.escape(translated_output)
            st.markdown(f'<div class="output-card">{safe_output}</div>', unsafe_allow_html=True)
        else:
            st.markdown(
                '<div class="output-card output-placeholder">Translated output will appear here...</div>',
                unsafe_allow_html=True,
            )

        act_left, act_right = st.columns([1.6, 1])
        with act_left:
            speech_clicked = st.button(
                "🔊 Generate Speech",
                disabled=not bool(translated_output.strip()),
                use_container_width=True,
            )
        with act_right:
            if st.button("Copy", disabled=not bool(translated_output.strip()), use_container_width=True):
                st.toast("Translated text ready to select/copy from the box above.")

        if speech_clicked and translated_output.strip():
            try:
                with st.spinner("Generating audio..."):
                    audio_buf = text_to_speech_bytes(
                        translated_output,
                        st.session_state.get("last_target_code", LANGUAGES[target_name]),
                    )
                if audio_buf:
                    st.session_state["audio_bytes"] = audio_buf.getvalue()
                    st.session_state["status_msg"] = None
                else:
                    st.session_state["audio_bytes"] = None
                    st.session_state["status_msg"] = ("info", "TTS is unavailable for this language.")
            except Exception as exc:
                st.session_state["status_msg"] = ("error", f"Audio generation failed: {exc}")

        if st.session_state.get("audio_bytes"):
            st.audio(st.session_state["audio_bytes"], format="audio/mp3")

if translate_clicked:
    cleaned_input = st.session_state["source_text"].strip()
    if not cleaned_input:
        st.session_state["status_msg"] = ("warning", "Please enter some text before translating.")
    else:
        try:
            with st.spinner("Translating..."):
                result = translate_text(cleaned_input, LANGUAGES[source_name], LANGUAGES[target_name])
            st.session_state["translated_text"] = result
            st.session_state["last_target_code"] = LANGUAGES[target_name]
            st.session_state["audio_bytes"] = None
            st.session_state["status_msg"] = None

            entry = {
                "source_lang": source_name,
                "target_lang": target_name,
                "source_text": cleaned_input,
                "translated_text": result,
            }
            history = [
                item
                for item in st.session_state["recent_translations"]
                if not (
                    item["source_text"] == entry["source_text"]
                    and item["translated_text"] == entry["translated_text"]
                    and item["target_lang"] == entry["target_lang"]
                )
            ]
            history.insert(0, entry)
            st.session_state["recent_translations"] = history[:5]
            st.rerun()
        except Exception as exc:
            st.session_state["status_msg"] = ("error", f"Translation failed: {exc}")

status = st.session_state.get("status_msg")
if status:
    level, message = status
    getattr(st, level if level in {"warning", "error", "info"} else "info")(message)

st.markdown("### Recent Translations")
recent_items = st.session_state.get("recent_translations", [])
if not recent_items:
    st.caption("No translations yet. Your last 5 translations will show up here.")
else:
    hist_cols = st.columns(min(3, len(recent_items)), gap="medium")
    for idx, item in enumerate(recent_items[:3]):
        with hist_cols[idx]:
            src_txt = html.escape(item["source_text"])
            tgt_txt = html.escape(item["translated_text"])
            src_lang = html.escape(item["source_lang"])
            tgt_lang = html.escape(item["target_lang"])
            st.markdown(
                f"""
                <div class="recent-card">
                    <div class="recent-meta">{src_lang} → {tgt_lang}</div>
                    <div class="recent-pair">{src_txt} → <strong>{tgt_txt}</strong></div>
                </div>
                """,
                unsafe_allow_html=True,
            )
    if len(recent_items) > 3:
        for item in recent_items[3:5]:
            src_txt = html.escape(item["source_text"])
            tgt_txt = html.escape(item["translated_text"])
            src_lang = html.escape(item["source_lang"])
            tgt_lang = html.escape(item["target_lang"])
            st.markdown(
                f"""
                <div class="recent-card" style="margin-top:10px;">
                    <div class="recent-meta">{src_lang} → {tgt_lang}</div>
                    <div class="recent-pair">{src_txt} → <strong>{tgt_txt}</strong></div>
                </div>
                """,
                unsafe_allow_html=True,
            )
