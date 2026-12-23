"""YouTube Transcript MCP: local lecture text analysis."""

import json
import re

from collections import Counter
from pathlib import Path


DATA_FILE = (
    Path(__file__).resolve().parent
    / "data"
    / "lecture_demo.json"
)

WORD_PATTERN = re.compile(
    r"[^\W_]+(?:['’\-][^\W_]+)*"
)


# ==================================================
# AUXILIARY FUNCTION: TOKENIZATION
# ==================================================

def tokenize(text: str) -> list[str]:
    """Split text into case-insensitive words."""

    return WORD_PATTERN.findall(text.casefold())


# ==================================================
# TOOL 1: GET TRANSCRIPT
# ==================================================

def get_transcript(lecture_id: str) -> dict:
    """Retrieve a local lecture transcript."""

    if lecture_id != "ML01":
        raise ValueError(
            "Unknown lecture ID. Choose ML01."
        )

    try:
        lecture = json.loads(
            DATA_FILE.read_text(encoding="utf-8-sig")
        )

    except (OSError, UnicodeError, json.JSONDecodeError):
        raise ValueError(
            "Cannot read lecture_demo.json."
        ) from None

    if not isinstance(lecture, dict):
        raise ValueError("Invalid lecture structure.")

    if lecture.get("lecture_id") != lecture_id:
        raise ValueError("Lecture ID mismatch.")

    if lecture.get("source") != "synthetic_demo":
        raise ValueError("Expected synthetic lecture data.")

    for field in ("title", "language"):
        if not isinstance(lecture.get(field), str):
            raise ValueError(f"Invalid field: {field}")

    segments = lecture.get("segments")

    if not isinstance(segments, list) or not segments:
        raise ValueError("Transcript is empty.")

    for segment in segments:

        if not isinstance(segment, dict):
            raise ValueError("Invalid transcript segment.")

        start = segment.get("start")
        end = segment.get("end")
        text = segment.get("text")

        if (
            type(start) is not int
            or type(end) is not int
            or start < 0
            or end <= start
        ):
            raise ValueError("Invalid timestamps.")

        if not isinstance(text, str) or not text.strip():
            raise ValueError("Invalid segment text.")

    return lecture


# ==================================================
# TOOL 2: ANALYZE TRANSCRIPT
# ==================================================

def analyze_transcript(lecture_id: str) -> dict:
    """Calculate descriptive transcript statistics."""

    lecture = get_transcript(lecture_id)

    segments = lecture["segments"]

    full_text = " ".join(
        segment["text"]
        for segment in segments
    )

    words = tokenize(full_text)

    frequencies = Counter(words)

    duration = (
        max(segment["end"] for segment in segments)
        - min(segment["start"] for segment in segments)
    )

    words_per_minute = round(
        len(words) / (duration / 60),
        2
    )

    repeated_words = {
        word: count
        for word, count in frequencies.most_common()
        if count > 1
    }

    return {
        "lecture_id": lecture_id,
        "title": lecture["title"],
        "language": lecture["language"],
        "duration_seconds": duration,
        "segment_count": len(segments),
        "word_count": len(words),
        "unique_word_count": len(frequencies),
        "words_per_minute": words_per_minute,
        "repeated_words": repeated_words
    }


# ==================================================
# TOOL 3: SEARCH TRANSCRIPT
# ==================================================

def search_transcript(
    lecture_id: str,
    keyword: str
) -> dict:
    """Find a word and its timestamps in the lecture."""

    keyword = keyword.strip().casefold()

    if not WORD_PATTERN.fullmatch(keyword):
        raise ValueError(
            "Enter one non-empty keyword."
        )

    lecture = get_transcript(lecture_id)

    matches = []
    occurrence_count = 0

    for segment in lecture["segments"]:

        words = tokenize(segment["text"])

        count = words.count(keyword)

        if count > 0:

            occurrence_count += count

            matches.append({
                "start": segment["start"],
                "end": segment["end"],
                "text": segment["text"],
                "occurrences": count
            })

    return {
        "lecture_id": lecture_id,
        "keyword": keyword,
        "occurrence_count": occurrence_count,
        "matching_segment_count": len(matches),
        "timestamps": [
            match["start"]
            for match in matches
        ],
        "matches": matches
    }


# ==================================================
# LOCAL PYTHON TEST
# ==================================================

if __name__ == "__main__":

    print("\n=== TRANSCRIPT ===")

    print(json.dumps(
        get_transcript("ML01"),
        indent=4,
        ensure_ascii=False
    ))

    print("\n=== ANALYSIS ===")

    print(json.dumps(
        analyze_transcript("ML01"),
        indent=4,
        ensure_ascii=False
    ))

    print("\n=== KEYWORD SEARCH ===")

    print(json.dumps(
        search_transcript("ML01", "model"),
        indent=4,
        ensure_ascii=False
    ))
