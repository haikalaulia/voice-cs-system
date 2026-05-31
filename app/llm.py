import re
from app.gemini_client import client


def generate_response(text, mode="preserve"):

    if mode == "translate_id":
        instruction = "Jawab FULL Bahasa Indonesia."
    elif mode == "translate_en":
        instruction = "Respond FULL English."
    else:
        instruction = "Preserve code-switching naturally."

    prompt = f"""
User:
{text}

Instruction:
{instruction}
"""

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )
        return response.text

    except Exception as e:
        print("LLM ERROR:", e)
        return "Error"


# GEMINI TAGGER → TUPLE OUTPUT
def gemini_tag_text(text):

    prompt = f"""
Tag each word.

Return ONLY Python list of tuples.

FORMAT STRICT:
[('word','EN'), ('word','ID'), ('word','AR'), ('word','OTH')]

NO explanation. NO markdown. ONLY list.

Text:
{text}
"""

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        raw = response.text.strip()

        # remove code block if any
        raw = re.sub(r"```", "", raw).strip()

        # parse tuple safely
        result = eval(raw, {"__builtins__": {}})

        if isinstance(result, list):
            return result

        return []

    except Exception as e:
        print("TAGGING ERROR:", e)
        return []