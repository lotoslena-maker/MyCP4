from typing import TypedDict


class TranscriptSegment(TypedDict):
    start: int
    end: int
    text: str


class Transcript(TypedDict):
    lecture_id: str
    title: str
    language: str
    source: str
    segments: list[TranscriptSegment]


class TranscriptAnalysis(TypedDict):
    lecture_id: str
    title: str
    language: str
    duration_seconds: int
    segment_count: int
    word_count: int
    unique_word_count: int
    words_per_minute: float
    repeated_words: dict[str, int]


class KeywordMatch(TypedDict):
    start: int
    end: int
    text: str
    occurrences: int


class TranscriptSearch(TypedDict):
    lecture_id: str
    keyword: str
    occurrence_count: int
    matching_segment_count: int
    timestamps: list[int]
    matches: list[KeywordMatch]
