import pandas as pd
from jiwer import wer, cer
import time

from app.stt import transcribe
from app.llm import generate_response
from app.tts import text_to_speech
from app.utils import normalize_text
from app.llm import gemini_tag_text


# ERROR ANALYSIS
def analyze_error(wer_score, cer_score, tags):

    if wer_score > 50:
        return "High STT error"

    if cer_score > 30:
        return "Severe noise / mismatch"

    if any(t[1] == "AR" for t in tags):
        return "Code-switch (Arabic) difficulty"

    return "Minor / OK"


# LATENCY TEST
def run_pipeline_with_latency(audio_path, mode="preserve"):

    result = {}

    # STT
    t0 = time.time()
    raw_text = transcribe(audio_path)
    result["stt_time"] = round(time.time() - t0, 3)

    # normalize
    clean_text = normalize_text(raw_text)

    # tagging
    tags = gemini_tag_text(clean_text)

    # LLM
    t1 = time.time()
    response = generate_response(clean_text, mode)
    result["llm_time"] = round(time.time() - t1, 3)

    # TTS
    t2 = time.time()
    audio_out = text_to_speech(response, "temp.mp3")
    result["tts_time"] = round(time.time() - t2, 3)

    result["text"] = clean_text
    result["response"] = response
    result["tags"] = tags
    result["audio"] = audio_out

    return result


# MAIN EVALUATION
gt = pd.read_csv("experiments/ground_truth.csv")

res = pd.read_csv(
    "experiments/results.csv",
    header=None
)

print("GT:", len(gt))
print("RESULT:", len(res))

rows = []

for i in range(min(len(gt), len(res))):

    gt_text = str(gt.iloc[i]["text"])
    pred_text = str(res.iloc[i, 0])

    # WER / CER
    w = wer(gt_text, pred_text) * 100
    c = cer(gt_text, pred_text) * 100

    tags = []  # fallback (kalau tidak dipakai di evaluation run)

    error_type = analyze_error(w, c, tags)

    rows.append([
        gt.iloc[i]["audio"],
        round(w, 2),
        round(c, 2),
        error_type
    ])

# FINAL DATAFRAME
df = pd.DataFrame(
    rows,
    columns=["audio", "WER", "CER", "error_type"]
)

print(df)

print("\nAVERAGE")
print("WER =", round(df["WER"].mean(), 2))
print("CER =", round(df["CER"].mean(), 2))

# SAVE RESULT
df.to_csv(
    "experiments/evaluation.csv",
    index=False
)