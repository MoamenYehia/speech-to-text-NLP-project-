import streamlit as st

from speech_engine import NOTES_FILE, record_audio_once, setup_logging


def load_recent_notes(limit=5):
    if not NOTES_FILE.exists():
        return []
    with NOTES_FILE.open("r", encoding="utf-8") as file:
        lines = [line.rstrip() for line in file.readlines() if line.strip()]
    return lines[-limit:]


def main():
    setup_logging()

    st.set_page_config(page_title="Speech to Text NLP", page_icon="🎙️", layout="wide")
    st.markdown(
        """
        <style>
        .stApp {
            background: linear-gradient(180deg, #f8fafc 0%, #eef2ff 100%);
        }
        .hero {
            padding: 1.25rem 1.5rem;
            border-radius: 1.25rem;
            background: linear-gradient(135deg, #0f172a 0%, #1e293b 55%, #334155 100%);
            color: white;
            box-shadow: 0 16px 40px rgba(15, 23, 42, 0.18);
            margin-bottom: 1rem;
        }
        .card {
            padding: 1rem 1.1rem;
            border-radius: 1rem;
            background: white;
            border: 1px solid rgba(148, 163, 184, 0.25);
            box-shadow: 0 8px 24px rgba(15, 23, 42, 0.06);
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="hero">
            <h1 style="margin:0;">Speech to Text with NLP</h1>
            <p style="margin:0.35rem 0 0; opacity:0.9;">Record one speech snippet, transcribe it, and inspect tokens, entities, and POS tags.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    left, right = st.columns([1, 1.1], gap="large")

    with left:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("Recording Controls")
        language = st.text_input("Language code", value="en-US")
        st.caption("The transcriptions are saved to notes.txt in the project folder.")

        if st.button("Record speech", type="primary", use_container_width=True):
            try:
                with st.spinner("Listening and transcribing..."):
                    text, analyzed_text = record_audio_once(language=language)
                st.session_state.last_text = text
                st.session_state.last_analysis = analyzed_text
                st.success("Recording saved successfully.")
            except RuntimeError as exc:
                st.error(str(exc))
        st.markdown('</div>', unsafe_allow_html=True)

    with right:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("Latest Result")
        if "last_text" in st.session_state:
            st.write("**Transcript**")
            st.code(st.session_state.last_text)
            analyzed_text = st.session_state.last_analysis
            metrics = st.columns(3)
            metrics[0].metric("Tokens", len(analyzed_text["tokens"]))
            metrics[1].metric("Entities", len(analyzed_text["entities"]))
            metrics[2].metric("POS tags", len(analyzed_text["pos_tags"]))
            st.write("**Tokens**")
            st.write(analyzed_text["tokens"])
            st.write("**Named Entities**")
            st.write(analyzed_text["entities"])
            st.write("**POS Tags**")
            st.write(analyzed_text["pos_tags"])
        else:
            st.info("Record speech to see the transcription and NLP output here.")

        st.write("**Recent notes**")
        recent_notes = load_recent_notes()
        if recent_notes:
            for line in recent_notes:
                st.write(line)
        else:
            st.caption("No saved notes yet.")
        st.markdown('</div>', unsafe_allow_html=True)


if __name__ == "__main__":
    main()