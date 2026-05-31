import csv
import os

from app.stt import transcribe
from app.llm import generate_response, gemini_tag_text
from app.tts import text_to_speech
from app.utils import normalize_text, count_language_ratio


def process_audio(audio_path, mode="preserve"):

    # STT
    raw_text = transcribe(audio_path)

    # CLEAN TEXT
    clean_text = normalize_text(raw_text)

    # GEMINI TAGGING
    tags = gemini_tag_text(clean_text)

    print("USER:")
    print(clean_text)

    print("\nTAGS:")
    print(tags)

    # LANGUAGE RATIO
    ratio = count_language_ratio(tags)

    print("\nRATIO:")
    print(ratio)

    # LLM RESPONSE
    ai_response = generate_response(
        clean_text,
        mode
    )

    print("\nAI:")
    print(ai_response)

    # SAVE EXPERIMENT
    os.makedirs("experiments", exist_ok=True)

    csv_file = "experiments/results.csv"

    with open(
        csv_file,
        "a",
        newline="",
        encoding="utf-8"
    ) as f:

        writer = csv.writer(f)

        writer.writerow([
            clean_text,
            str(tags),
            str(ratio),
            mode,
            ai_response
        ])

    # TTS
    output_audio = text_to_speech(
        ai_response,
        "response.mp3"
    )

    return {
        "raw_transcript": raw_text,
        "normalized_text": clean_text,
        "tags": tags,
        "ratio": ratio,
        "response": ai_response,
        "audio": output_audio
    }