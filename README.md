# Speech to Text NLP Project

This project records speech from a microphone, transcribes it with Google Speech Recognition, and runs simple NLP analysis with spaCy.

## Files

- `demo2gui.py` - Streamlit entry point for the app
- `app.py` - Streamlit UI
- `speech_engine.py` - Speech recognition and NLP logic
- `notes.txt` - Saved transcriptions

## Setup

1. Activate the virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Install the spaCy model if it is not already available:

```bash
python -m spacy download en_core_web_sm
```

## Run

```bash
streamlit run demo2gui.py
```

## Notes

- Microphone access is required for recording.
- If the spaCy model is unavailable, the app falls back to a blank English pipeline so the UI still opens.
- Transcriptions are appended to `notes.txt` in the project folder.