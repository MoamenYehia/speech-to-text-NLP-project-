from datetime import datetime
from functools import lru_cache
from pathlib import Path
import logging

import speech_recognition as sr
import spacy


PROJECT_ROOT = Path(__file__).resolve().parent
NOTES_FILE = PROJECT_ROOT / "notes.txt"
LOG_FILE = PROJECT_ROOT / "error.log"


def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        filename=str(LOG_FILE),
        filemode="a",
        format="%(asctime)s - %(levelname)s - %(message)s",
    )


@lru_cache(maxsize=1)
def get_nlp():
    try:
        return spacy.load("en_core_web_sm")
    except OSError:
        logging.warning("spaCy model en_core_web_sm is not installed; using blank English pipeline.")
        return spacy.blank("en")


def save_to_file(text):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with NOTES_FILE.open("a", encoding="utf-8") as file:
        file.write(f"[{timestamp}] {text}\n")


def apply_nlp_techniques(text):
    doc = get_nlp()(text)
    return {
        "tokens": [token.text for token in doc],
        "entities": [(ent.text, ent.label_) for ent in doc.ents],
        "pos_tags": [(token.text, token.pos_) for token in doc],
    }


def record_audio_once(language="en-US", timeout=5, phrase_time_limit=10):
    recognizer = sr.Recognizer()

    try:
        with sr.Microphone() as source:
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio = recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
    except OSError as exc:
        logging.error("Microphone unavailable: %s", exc)
        raise RuntimeError("Microphone is not available on this system.") from exc

    try:
        text = recognizer.recognize_google(audio, language=language)
    except sr.UnknownValueError as exc:
        logging.error("Speech Recognition could not understand audio.")
        raise RuntimeError("Could not understand the recorded audio.") from exc
    except sr.RequestError as exc:
        logging.error("Speech recognition service unavailable: %s", exc)
        raise RuntimeError("Speech recognition service is unavailable.") from exc

    save_to_file(text)
    return text, apply_nlp_techniques(text)