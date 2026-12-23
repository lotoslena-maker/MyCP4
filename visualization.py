"""Local, deterministic SVG charts for the synthetic lecture ML01.

Requires only the Python standard library and the existing functions.py.
Does not call Ollama, use the network, or register any new MCP tool.
"""

from html import escape
from pathlib import Path

from functions import get_transcript, analyze_transcript, tokenize

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "charts"
LECTURE_ID = "ML01"
KEYWORDS = ("model", "data", "training", "test")
INK = "#17263b"
MUTED = "#52657a"
BLUE = "#246b9b"
TEAL = "#087f83"
GRID = "#dbe5ee"


def label(x, y, value, size=14, anchor="start", color=INK, bold=False):
    """Escape dynamic text before placing it in an SVG."""
    weight = "600" if bold else "400"
    return (
        f'<text x="{x}" y="{y}" font-size="{size}" '
        f'fill="{color}" text-anchor="{anchor}" font-weight="{weight}">'
        f'{escape(str(value))}</text>'
    )


def rect(x, y, width, height, color, radius=0):
    return (
        f'<rect x="{x}" y="{y}" width="{width}" height="{height}" '
        f'rx="{radius}" fill="{color}"/>'
    )


def line(x1, y1, x2, y2, color=GRID, width=1):
    return (
        f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" '
        f'stroke="{color}" stroke-width="{width}"/>'
    )


def svg(width, height, title, subtitle, elements):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'width="{width}" height="{height}" role="img" '
        f'font-family="Segoe UI, Arial, sans-serif">'
        f'<title>{escape(title)}</title>'
        + rect(0, 0, width, height, "#ffffff", 12)
        + label(28, 35, title, 22, bold=True)
        + label(28, 61, subtitle, 14, color=MUTED)
        + "".join(elements)
        + "</svg>"
    )


def timecode(seconds):
    minutes, seconds = divmod(seconds, 60)
    return f"{minutes:02d}:{seconds:02d}"


def frequency_chart(analysis):
    """Show the most frequent repeated tokens, including function words."""
    items = sorted(
        analysis["repeated_words"].items(),
        key=lambda item: (-item[1], item[0]),
    )[:12]
    maximum = max((count for _, count in items), default=1)
    height = max(185, 120 + 40 * len(items))
    parts = []
    if not items:
        parts.append(label(28, 110, "Немає слів, що повторюються."))
    for index, (word, count) in enumerate(items):
        y = 90 + index * 40
        length = round(465 * count / maximum, 2)
        parts.extend([
            label(145, y + 18, word, anchor="end", bold=True),
            rect(160, y, 465, 25, "#edf2f7", 4),
            rect(160, y, length, 25, BLUE, 4),
            label(170 + length, y + 18, count, bold=True),
        ])
    return svg(720, height, "Частотний аналіз слів",
               "Кількість згадувань · до 12 повторюваних слів, включно зі службовими",
               parts)


def segment_chart(segments):
    """Plot word counts in ordered segments, with actual time labels."""
    counts = [len(tokenize(segment["text"])) for segment in segments]
    width = max(720, 140 + 115 * len(segments))
    left, right, top, bottom = 75, width - 45, 100, 260
    max_count = max(counts, default=0)
    step = max(1, (max_count + 3) // 4)
    ceiling = step * 4
    parts = []
    for tick in range(5):
        value = tick * step
        y = bottom - (bottom - top) * value / ceiling
        parts.extend([
            line(left, y, right, y),
            label(left - 10, y + 5, value, 12, "end", MUTED),
        ])
    parts.append(line(left, top, left, bottom, MUTED))
    positions = [left + (right - left) * (i + 0.5) / len(counts)
                 for i in range(len(counts))]
    points = [(x, bottom - (bottom - top) * value / ceiling)
              for x, value in zip(positions, counts)]
    if len(points) > 1:
        coords = " ".join(f"{x:.2f},{y:.2f}" for x, y in points)
        parts.append(f'<polyline points="{coords}" fill="none" '
                     f'stroke="{TEAL}" stroke-width="3"/>')
    for segment, count, (x, y) in zip(segments, counts, points):
        parts.extend([
            f'<circle cx="{x:.2f}" cy="{y:.2f}" r="5" fill="{TEAL}"/>',
            label(x, y - 12, count, 15, "middle", bold=True),
            label(x, 285, f'{timecode(segment["start"])}–{timecode(segment["end"])}',
                  12, "middle", MUTED),
        ])
    parts.append(label((left + right) / 2, 315, "Сегменти (у порядку транскрипції)",
                       13, "middle", MUTED))
    return svg(width, 340, "Кількість слів у сегментах",
               "Слів на сегмент · не показник складності або якості лекції", parts)


def keyword_chart(segments):
    """Make a heatmap of exact word occurrences in each segment."""
    tokens = [tokenize(segment["text"]) for segment in segments]
    counts = [[words.count(keyword) for words in tokens] for keyword in KEYWORDS]
    cell_w, cell_h, left, top = 110, 40, 145, 113
    width = max(720, left + cell_w * len(segments) + 30)
    height = top + cell_h * len(KEYWORDS) + 58
    maximum = max(1, max((count for row in counts for count in row), default=0))
    parts = []
    for column, segment in enumerate(segments):
        x = left + column * cell_w
        parts.append(label(x + (cell_w - 6) / 2, top - 12,
                           timecode(segment["start"]), 13, "middle", MUTED))
    for row, keyword in enumerate(KEYWORDS):
        y = top + row * cell_h
        parts.append(label(left - 12, y + 22, keyword, 15, "end", bold=True))
        for column, count in enumerate(counts[row]):
            x = left + column * cell_w
            if count:
                ratio = count / maximum
                shade = tuple(round(a + (b - a) * ratio)
                              for a, b in zip((166, 212, 229), (25, 83, 125)))
                color = "#%02x%02x%02x" % shade
                text_color = "#ffffff" if ratio >= 0.65 else INK
            else:
                color, text_color = "#edf2f7", MUTED
            parts.extend([
                rect(x, y, cell_w - 6, cell_h - 6, color, 4),
                label(x + (cell_w - 6) / 2, y + 23, count,
                      15, "middle", text_color, True),
            ])
    parts.append(label(28, height - 20,
                       "0 = немає згадувань; числа = точна кількість збігів у сегменті.",
                       13, color=MUTED))
    return svg(width, height, "Часовий розподіл термінів",
               "Точні збіги слів · час початку кожного сегмента", parts)


def build_report(lecture, analysis, charts):
    """Create one self-contained HTML page: all charts are inline SVG."""
    title = escape(lecture["title"])
    stats = [
        ("Тривалість, с", analysis["duration_seconds"]),
        ("Сегменти", analysis["segment_count"]),
        ("Слова", analysis["word_count"]),
        ("Унікальні слова", analysis["unique_word_count"]),
        ("Слів за хвилину", analysis["words_per_minute"]),
    ]
    metrics = "".join(
        f'<div class="metric"><span>{escape(name)}</span>'
        f'<strong>{escape(str(value))}</strong></div>' for name, value in stats
    )
    panels = "".join(f'<section class="panel">{chart}</section>' for chart in charts)
    return f'''<!doctype html>
<html lang="uk"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>YouTube Transcript MCP — {title}</title>
<style>
* {{ box-sizing: border-box; }}
body {{ margin: 0; font: 16px/1.55 'Segoe UI', Arial, sans-serif;
       color: #17263b; background: #f0f4f8; }}
main {{ max-width: 1000px; margin: auto; padding: 28px 18px 48px; }}
h1 {{ margin: 8px 0; font-size: clamp(22px, 4vw, 34px); line-height: 1.2; }}
p {{ margin: 8px 0 18px; }}
.eyebrow {{ color: #246b9b; font-size: 13px; font-weight: 700; letter-spacing: 1px; }}
.metrics {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(135px,1fr)); gap: 12px; }}
.metric, .panel {{ background: white; border: 1px solid #dbe5ee; border-radius: 12px; }}
.metric {{ padding: 15px; }}
.metric span {{ display: block; font-size: 13px; color: #52657a; }}
.metric strong {{ display: block; font-size: 27px; }}
.panel {{ margin-top: 16px; padding: 10px; overflow-x: auto; }}
svg {{ display: block; width: 100%; height: auto; min-width: 580px; }}
footer {{ margin-top: 24px; font-size: 13px; color: #52657a; }}
@media print {{ body {{ background: white; }} main {{ padding: 0; }}
.panel {{ break-inside: avoid; }} svg {{ min-width: 0; }} }}
</style></head><body><main>
<div class="eyebrow">YOUTUBE TRANSCRIPT MCP · CP4 · ML01</div>
<h1>{title}</h1>
<p>Описова статистика синтетичної транскрипції. Розраховано локально, без мовної моделі.</p>
<div class="metrics">{metrics}</div>{panels}
<footer>Джерело: data/lecture_demo.json (synthetic_demo). Не є даними реального відео YouTube.
Частоти обчислено через functions.tokenize(); збіги не є семантичним аналізом.
Часові позначки в тепловій карті відповідають початку сегментів, а не точному моменту вимови.</footer>
</main></body></html>'''


def main():
    lecture = get_transcript(LECTURE_ID)
    analysis = analyze_transcript(LECTURE_ID)
    segments = lecture["segments"]
    charts = {
        "01_word_frequency.svg": frequency_chart(analysis),
        "02_words_by_segment.svg": segment_chart(segments),
        "03_keyword_timeline.svg": keyword_chart(segments),
    }
    OUTPUT.mkdir(exist_ok=True)
    for name, content in charts.items():
        path = OUTPUT / name
        path.write_text(content, encoding="utf-8")
        print("Saved:", path)
    report = OUTPUT / "report.html"
    report.write_text(build_report(lecture, analysis, charts.values()), encoding="utf-8")
    print("Saved:", report)
    print("[CHARTS GENERATED]")


if __name__ == "__main__":
    main()
