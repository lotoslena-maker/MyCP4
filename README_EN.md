# YouTube Transcript MCP

## Intelligent Video Lecture Transcript Analysis System Using MCP and a Local Large Language Model

**CP4 educational project · Day 5 · Windows / Python 3.12**

YouTube Transcript MCP (Intelligent Video Lecture Analyst) is an educational prototype for working with video lecture transcripts. It combines a custom MCP server, the local Llama 3.2:3b language model, and deterministic text analysis algorithms. The system helps users prepare lecture notes, review questions, and multiple-choice tests, find keywords with timestamps, and generate charts from a transcript.

> **Project status:** A working prototype using local synthetic data. The name reflects the intended application domain. The current version does not download videos or captions from YouTube, accept arbitrary URLs, or access the YouTube API.

## 1. Purpose and features

The goal is to automate the preparation of learning materials from video lecture transcripts by combining reproducible Python computations with the capabilities of a local LLM.

- Retrieve a complete transcript with timestamps through MCP.
- Calculate descriptive text statistics and word frequencies.
- Search for a single keyword and identify the corresponding lecture segments.
- Select an MCP tool using a language model in response to a natural-language request.
- Generate notes, translations, and learning questions from the retrieved text (quality depends on the model).
- Generate three SVG charts and a local HTML report without using the LLM.

## 2. Architecture

```mermaid
flowchart TD
    U[User request] --> A[agent.py]
    A <-->|HTTP /api/chat| L[Ollama: llama3.2:3b]
    A <-->|MCP over stdio| S[server.py]
    S --> F[functions.py]
    C[schemas.py: data contracts] --> S
    F --> D[data/lecture_demo.json]
    F --> V[visualization.py]
    V --> R[SVG charts and HTML report]
    A --> O[Structured result or learning materials]
```

The agent launches `server.py` as a separate local process. Through MCP, it discovers the tool catalogue and input schemas. The model selects one tool, and the agent checks its name and argument structure before making a real MCP call. The server validates the argument values and returns a structured result.

When `get_transcript` is called, the agent passes the retrieved transcript and the user's request to the model to generate learning materials. For statistics and keyword searches, numerical results come directly from the server and are not recalculated by the model. The visualization module separately calls local Python functions; it is not a fourth MCP tool.

## 3. MCP tools

| Tool | Arguments | Output |
|---|---|---|
| `get_transcript` | `lecture_id: str` | Title, language, provenance, full text, and segment time boundaries (`Transcript`). |
| `analyze_transcript` | `lecture_id: str` | Duration, segment count, word count, unique word count, average words per minute, and repeated words (`TranscriptAnalysis`). |
| `search_transcript` | `lecture_id: str`, `keyword: str` | Occurrence count, matching segment count, timestamps, and matching text (`TranscriptSearch`). |

The current version supports only the `ML01` identifier. Search is case-insensitive and matches whole words, not phrases, substrings, or semantic similarity. Empty or multiword keywords and unknown identifiers are rejected. A matching timestamp indicates the start of the segment, not the exact moment the word was spoken.

## 4. Data and expected results

Source: `data/lecture_demo.json`, `source: synthetic_demo`. This English-language transcript, “Introduction to Machine Learning,” was created for an educational experiment. It is not taken from a real video.

| Segment | Topic | Words |
|---|---|---:|
| 00:00–00:15 | Machine learning and data | 8 |
| 00:15–00:30 | Model training and prediction error | 8 |
| 00:30–00:45 | Validation and generalization | 9 |
| 00:45–01:00 | Test set | 9 |

| Metric | Value |
|---|---:|
| Duration based on time boundaries | 60 s |
| Segment count | 4 |
| Word count | 34 |
| Unique words | 29 |
| Words per minute | 34.0 |
| Repeated words | `model`: 3; `data`: 2; `to`: 2; `a`: 2 |
| Start times of segments containing `model` | 0, 15, 30 s |

Words are counted using tokens from `functions.tokenize()` with case normalization. Descriptive statistics do not measure teaching quality, difficulty, or scientific accuracy.

## 5. Project structure

```text
MyCP4/
├── .vscode/
│   └── tasks.json              # VS Code tasks
├── data/
│   ├── lecture_demo.json       # Synthetic transcript ML01
│   └── literature.csv          # Original template data (unused)
├── locks/                     # Dependency version constraints
├── agent.py                   # AI agent, local Ollama HTTP API
├── functions.py               # Reading and analysis algorithms
├── schemas.py                 # Typed output contracts
├── server.py                  # Registration of three MCP tools
├── expected.json              # Independently determined expected values
├── probe.py                   # Automated checks of real MCP calls
├── prepare.py                 # Environment setup
├── describe_tools.py          # MCP tool listing
├── fresh_imports.py           # Refreshes project imports
├── visualization.py           # SVG and HTML generation
├── requirements.txt           # Pinned MCP SDK version
├── README_EN.md               # This document
├── PROJECT-NOTES_EN.md         # Academic task and results
└── charts/                    # Created when the report is generated
    ├── 01_word_frequency.svg
    ├── 02_words_by_segment.svg
    ├── 03_keyword_timeline.svg
    └── report.html
```

Other original template files, including `AGENTS.md`, `START-HERE.md`, `PROMPTS.md`, and `TECHNICAL.md`, are retained. They may still describe the initial literature example; the current commands and data for the custom implementation are documented here.

## 6. Requirements and setup

Tested environment: Windows 11, Python 3.12, MCP SDK 2.3.0, VS Code, Ollama 0.40.25, and `llama3.2:3b`. The charts use only the Python standard library, SVG, and HTML. No paid APIs, API keys, cloud models, or additional visualization libraries are required.

### First run on a configured Windows computer

1. Open the root `MyCP4` folder in VS Code using **File → Open Folder…**.
2. If `.venv` has not been created, select **Terminal → Run Task… → 1 Prepare project**. This task uses Python 3.12, creates a local environment, installs pinned dependencies, and runs checks. Internet access is required for the initial installation.
3. Make sure Ollama is installed and `llama3.2:3b` has already been downloaded. This project uses portable Ollama on drive D:. On another computer, adjust the executable path, model directory, and temporary file directory in the `0 Start Ollama` task as needed.
4. Run **0 Start Ollama** if the server is not already running. Wait for `Listening on 127.0.0.1:11434` and leave its terminal open.
5. Run **2 Ask my agent**. Press Enter for the default question or enter your own.

### VS Code tasks

| Run Task | Purpose |
|---|---|
| `0 Start Ollama` | Start the local model server (once per work session). |
| `1 Prepare project` | Set up `.venv`, install dependencies, and run checks. |
| `2 Ask my agent` | Submit one request to the AI agent; the MCP server starts automatically. |
| `3 List MCP tools` | Display the tool catalogue. |
| `4 Run automatic tests` | Test the server without the LLM. |
| `5 Generate scientific charts` | Generate charts and the HTML report without the LLM. |

### Equivalent PowerShell commands

Run these commands from the `MyCP4` root folder. Setup is needed only when the environment is missing or approved dependency changes have been made.

```powershell
py -3.12 prepare.py
.\.venv\Scripts\python.exe describe_tools.py
.\.venv\Scripts\python.exe probe.py
.\.venv\Scripts\python.exe visualization.py
Invoke-Item .\charts\report.html
```

To start Ollama manually with the current Windows configuration (in a separate terminal):

```powershell
New-Item -ItemType Directory -Force -Path 'D:\AI\Temp' | Out-Null
$env:OLLAMA_MODELS = 'D:\AI\Models'
$env:OLLAMA_TMPDIR = 'D:\AI\Temp'
$env:TEMP = 'D:\AI\Temp'
$env:TMP = 'D:\AI\Temp'
$env:OLLAMA_HOST = '127.0.0.1:11434'
& 'D:\AI\Ollama\ollama.exe' serve
```

In another terminal, without stopping Ollama:

```powershell
& 'D:\AI\Ollama\ollama.exe' list
.\.venv\Scripts\python.exe -u agent.py
```

The model uses the local endpoint `http://127.0.0.1:11434/api/chat`. There is no need to start `server.py` manually alongside the agent.

## 7. Example agent requests

Run `2 Ask my agent` again for each new request. English prompts help the small model select tools more accurately, while the request can specify an answer in Ukrainian.

| Task | Request | Expected tool |
|---|---|---|
| Lecture notes | `Create lecture notes in Ukrainian for lecture ML01. Include key concepts and three review questions.` | `get_transcript` |
| Statistics | `Calculate the transcript statistics for lecture ML01, including word count, segment count and duration.` | `analyze_transcript` |
| Keyword search | `Search lecture ML01 for the exact keyword "model".` | `search_transcript` |
| Multiple-choice questions | `Read the full transcript of lecture ML01 and create three multiple-choice questions in Ukrainian. Include the correct answers.` | `get_transcript` |

Check the log for `Model selected`, `Arguments`, `SERVER RESULT`, and, for notes or quizzes, `AI GENERATED LEARNING MATERIALS`. Server output and model-generated text are distinct types of results.

## 8. Testing and visualization

The final direct MCP test was confirmed by a local run on 23 December 2026:

```text
PASS: 3 real MCP tools, invalid-input rejection and recovery.
```

The test checks three real tools, invalid-input rejection, and recovery after an error. It does not assess the linguistic quality of LLM responses. Custom expected values are stored in `expected.json`.

Actual agent runs produced the transcript, lecture notes, review and multiple-choice questions, statistical results, and a search for `model` (three occurrences in segments starting at 0, 15, and 30 seconds).

To generate visualizations, run `5 Generate scientific charts`, then open `charts/report.html` in a browser (or use `Invoke-Item .\charts\report.html`). The report contains a repeated-word frequency chart, a word-count-by-segment chart, and a heatmap of the terms `model`, `data`, `training`, and `test`. The report runs locally, requires neither the model nor a network connection, and includes embedded SVG graphics. Word frequencies include function words.

## 9. Troubleshooting

| Message | Action |
|---|---|
| `WinError 10061` / `[OLLAMA ERROR]` | Check whether `0 Start Ollama` is running and port 11434 is available. |
| `could not locate ollama app` | For the portable version, start `ollama.exe serve` before running `list`. |
| `No single valid tool was selected.` | Make the request more specific: one lecture, one task; explicitly ask to read the transcript if necessary. |
| `Enter one non-empty keyword.` | Provide one exact word, for example `"model"`, not `"word model"`. |
| Unknown identifier | Use `ML01` for the demo lecture; do not silently substitute an unknown ID. |

Check Ollama availability:

```powershell
Invoke-RestMethod -Uri 'http://127.0.0.1:11434/api/tags' -TimeoutSec 5
```

## 10. Limitations and future work

- Only one short synthetic transcript is supported. Automatic YouTube caption retrieval, arbitrary file imports, and segmentation of long lectures are not implemented yet.
- The small model may select an incorrect tool, produce an invalid argument, or fail to generate a tool call. Ukrainian grammar and the quality of review questions require human checking. The terminology glossary helps but does not guarantee correctness.
- The system does not verify the scientific claims of a lecture or measure learning effectiveness.
- Future work: importing transcripts authorized for use, segmenting long texts, evaluating the quality of Ukrainian-language materials, and extending analytical features after requirements are approved.

## 11. Provenance and responsible use

The project was adapted from the CP4 Academic Literature Assistant educational template of the [Marry-Cristmas-Project](https://github.com/RomanMykolaichuk/Marry-Cristmas-Project) course. It retains the testing structure, local MCP transport, and pinned dependencies. The earlier CP2/CP3 project is preserved separately in `MyCP2`.

The MCP server exposes only read-only tools for fixed local synthetic data. SVG and HTML files are written by the separate visualization module. Do not add secrets, private records, or arbitrary network access. Exclude `.venv`, `.env`, tokens, Python caches, and logs containing private information from the course submission. Public uploading is not required. Final instructor approval of the adapted application domain has not been confirmed.

The academic task, independently determined expected values, and test observations are documented in [PROJECT-NOTES_EN.md](PROJECT-NOTES_EN.md).
