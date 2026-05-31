import re


def normalize_text(text):

    if not text:
        return ""

    text = re.sub(r"\[.*?\]", "", text)
    text = text.replace("\n", " ")
    text = re.sub(r"\s+", " ", text)

    return text.strip()


def count_language_ratio(tags):

    en = sum(1 for _, t in tags if t == "EN")
    idn = sum(1 for _, t in tags if t == "ID")
    ar = sum(1 for _, t in tags if t == "AR")

    total = en + idn + ar

    if total == 0:
        return 0, 0, 0

    return (
        round(en / total, 2),
        round(idn / total, 2),
        round(ar / total, 2)
    )