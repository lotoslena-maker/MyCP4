# PROJECT NOTES — YouTube Transcript MCP

**CP4 · Day 5 · Educational project · Status as of 23 December 2026**

## 1. Academic problem statement

**Ukrainian title (English translation):** Intelligent Video Lecture Transcript Analysis System Using MCP and a Local Large Language Model.

**English title:** Intelligent Video Lecture Transcript Analysis System Using MCP and a Local Large Language Model.

**Intended user:** A teacher or learner who studies an educational video lecture and prepares revision materials.

**Academic question:** How can deterministic transcript analysis be combined with a local language model so that a user can obtain reproducible text statistics, locate relevant segments, and prepare learning materials in Ukrainian?

**Decision supported by the system:** Identify which segments should be reread to study a particular concept and use the transcript to prepare lecture notes and self-assessment questions. The user makes the final decision and evaluates the correctness of the learning materials.

**Main natural-language demonstration request:**

```text
Create lecture notes in Ukrainian for lecture ML01. Include key concepts and three review questions.
```

The request does not name an MCP tool or contain the expected numerical results. The model must independently select an appropriate tool.

## 2. Data, provenance, and scope of use

The project uses a custom synthetic example, `data/lecture_demo.json`, an English-language transcript of educational lecture `ML01` (Introduction to Machine Learning). The provenance label is `synthetic_demo`. The data were not retrieved from YouTube, do not belong to a real person, and contain no private information.

| Field | Type | Description |
|---|---|---|
| `lecture_id` | `str` | Identifier `ML01`. |
| `title` | `str` | Lecture title. |
| `language` | `str` | Transcript language (`en`). |
| `source` | `str` | Provenance (`synthetic_demo`). |
| `segments` | `list[TranscriptSegment]` | Four text segments. |
| `start`, `end` | `int` | Segment start and end in seconds. |
| `text` | `str` | Segment text. |

Reference content:

| Time, s | Synthetic text |
|---|---|
| 0–15 | Machine learning uses data to train a model. |
| 15–30 | Training adjusts model parameters to reduce prediction error. |
| 30–45 | Validation data helps evaluate how well the model generalizes. |
| 45–60 | A test set estimates performance on previously unseen examples. |

## 3. Three custom MCP tools

| Name | Input parameters | Output schema | Purpose |
|---|---|---|---|
| `get_transcript` | `lecture_id: str` | `Transcript` | Retrieve the lecture text with segment time boundaries. |
| `analyze_transcript` | `lecture_id: str` | `TranscriptAnalysis` | Calculate deterministic descriptive statistics. |
| `search_transcript` | `lecture_id: str`, `keyword: str` | `TranscriptSearch` | Find a single word and corresponding segments. |

All three tools are designed to read fixed local data. They do not write files, execute arbitrary commands, or use external APIs.

## 4. Custom changes to the original template

The original CP4 Academic Literature Assistant passed its tests before being adapted in a separate folder, `MyCP4`. The earlier work in `MyCP2` was not overwritten.

| Component | Custom adaptation |
|---|---|
| Data | Created a synthetic transcript with timestamps. |
| `functions.py` | Implemented data reading and validation, tokenization, frequency counting, and keyword search. |
| `schemas.py` | Defined typed contracts for the transcript, statistics, and search results. |
| `server.py` | Registered three custom tools while retaining `ToolError` handling and `stdio` transport. |
| `expected.json` | Defined the expected catalogue, arguments, results, and invalid inputs. |
| `agent.py` | Adapted `ROLE`, `QUESTION`, `LIMIT`, and tool selection; added a second LLM call to generate learning materials from retrieved text. Added a 14-term glossary and Ollama error diagnostics. |
| `visualization.py` | Implemented three SVG charts and an HTML report independently of the model. |
| `.vscode/tasks.json` | Added Ollama startup, tool listing, automated testing, and chart generation tasks. |

The project retains `prepare.py`, `probe.py`, `describe_tools.py`, the catalogue-checking structure, and the pinned SDK version. Visualization is a separate program, not an MCP tool with write access.

## 5. Independent prediction of results

The expected values were determined from the content of the four segments before final testing. They do not depend on an LLM response.

### 5.1. Statistical calculations

- Duration based on time boundaries: `60 − 0 = 60` s.
- Segment count: `4`.
- Word count: `8 + 8 + 9 + 9 = 34`.
- Repeated words: `model` — 3; `data`, `to`, and `a` — 2 each.
- Unique word count: `34 − [(3 − 1) + 3 × (2 − 1)] = 29`.
- Average words per minute: `34 / (60 / 60) = 34.0`.

In the current example, all segments are contiguous. Duration is calculated as the difference between the largest `end` and the smallest `start`. Words are counted after case normalization according to the tokenization rule in `functions.tokenize()`. Words per minute is a descriptive measure based on synthetic time boundaries, not a measurement of actual speech.

### 5.2. Valid and invalid inputs

| Tool | Valid input | Independently expected result | Invalid input |
|---|---|---|---|
| `get_transcript` | `{"lecture_id":"ML01"}` | ML01, `en`, `synthetic_demo`, four segments with full text | `{"lecture_id":"ML99"}` |
| `analyze_transcript` | `{"lecture_id":"ML01"}` | 60 s, 4 segments, 34 words, 29 unique words, 34.0 words/min | `{"lecture_id":"ML99"}` |
| `search_transcript` | `{"lecture_id":"ML01","keyword":"model"}` | 3 occurrences in 3 segments, `timestamps: [0,15,30]` | `{"lecture_id":"ML01","keyword":""}` |

Expected behavior for invalid input: the server rejects the request, and the next valid call succeeds. Unknown identifiers must not be silently substituted, and validation must not be bypassed.

## 6. Actual test results

**Environment:** Windows, Python 3.12, MCP SDK 2.3.0, Ollama 0.40.25, and the `llama3.2:3b` model.

### 6.1. Direct MCP test (without an LLM)

The initial template setup completed with the message `No broken requirements found.` After the server was adapted and the agent and visualization module were updated, the automated check `4 Run automatic tests` was repeated. The following result was observed on 23 December 2026:

```text
PASS: 3 real MCP tools, invalid-input rejection and recovery.
```

This confirms that the three tools work, invalid inputs are rejected, and the server recovers after an error. The check does not establish the linguistic or scientific quality of model-generated text.

### 6.2. Separate runs with the local language model

| Scenario | Observed result |
|---|---|
| Original literature template | Llama selected `filter_references`; the expected records `L2` and `L5` were returned. |
| Lecture notes for ML01 | The transcript was retrieved and Ukrainian-language notes with three review questions were generated. Grammatical and terminology errors were observed. |
| Search for `model` | The model selected `search_transcript`; the server returned three occurrences in three segments: 0, 15, and 30 s. |
| Statistical analysis | The results included 29 unique words, 34.0 words/min, and the expected frequencies. The supplied log excerpt contained the end of the structured result; the full tool-selection line was not preserved in that excerpt. |
| Multiple-choice questions after the update | The model selected `get_transcript` and generated three questions with answer choices and indicated answers. Grammatical issues and some weaknesses in question content remained. |
| Ollama startup through VS Code | The new `0 Start Ollama` task was confirmed to work during local operation. |

Example of an actual successful search:

```text
Your question > Search lecture ML01 for the exact keyword "model".
Model selected: search_transcript
Arguments: {"lecture_id": "ML01", "keyword": "model"}
```

Key fields of the returned result:

```json
{
  "lecture_id": "ML01",
  "keyword": "model",
  "occurrence_count": 3,
  "matching_segment_count": 3,
  "timestamps": [0, 15, 30]
}
```

### 6.3. Observed errors and recovery

| Observation | Response and conclusion |
|---|---|
| `ConnectionRefusedError: [WinError 10061]` | Ollama was not accepting connections. After the server was started on `127.0.0.1:11434`, the agent successfully retrieved the transcript and generated notes. |
| `keyword: "word model"` | The server rejected the multiword argument (`Enter one non-empty keyword.`). After the request was clarified, the model passed `model`, and the server returned the expected result. |
| `No single valid tool was selected.` | A request for three multiple-choice questions did not produce one valid tool call. After clarifying the request with “Read the full transcript…”, the model selected `get_transcript` and completed the task. |

These cases illustrate the importance of server-side validation and the distinction between deterministic server execution and probabilistic tool selection by a language model.

### 6.4. Ukrainian scientific terminology

A glossary of recommended Ukrainian equivalents was added to the agent, including `machine learning`, `prediction error`, `validation`, and `test set`. In the post-update response, these terms were used more accurately than in the previous notes. However, grammatical errors in the phrase for validation data and poorly worded questions were still observed. This is a qualitative observation based on individual examples, not a controlled experiment or a statistically established improvement.

### 6.5. Visualization

A local HTML report was generated. The supplied screenshot confirmed that the report opened and displayed five numerical metrics (60 s, 4 segments, 34 words, 29 unique words, 34.0 words/min), the frequency chart, and the words-by-segment chart (8, 8, 9, 9). The heatmap is implemented in the module; its full appearance is not shown in that screenshot, so a separate visual verification of the third chart was not recorded.

## 7. Running and testing the project

From the `MyCP4` root folder in VS Code:

1. `0 Start Ollama` — if Ollama is not already running; leave its terminal open.
2. `3 List MCP tools` — verify the catalogue of three tools.
3. `4 Run automatic tests` — obtain the direct MCP test result.
4. `2 Ask my agent` — press Enter or enter a request; show the selected tool, arguments, and result.
5. `5 Generate scientific charts` — generate the report and open it in a browser.

Commands for verification independent of the LLM:

```powershell
.\.venv\Scripts\python.exe describe_tools.py
.\.venv\Scripts\python.exe probe.py
.\.venv\Scripts\python.exe visualization.py
Invoke-Item .\charts\report.html
```

If the environment does not exist, perform the initial setup using `1 Prepare project` or `py -3.12 prepare.py`. See [README_EN.md](README_EN.md) for detailed instructions.

## 8. Demonstration (90 seconds)

**Preparation:** Start Ollama, open the generated HTML report, and have the previously generated lecture notes available. LLM response time is not guaranteed.

| Time | Action |
|---|---|
| 0–15 s | State the purpose, intended user, synthetic data source, and custom changes to the template. |
| 15–30 s | Show the catalogue of three MCP tools and the actual `PASS` result. |
| 30–60 s | Ask a natural-language question about `model`; show `Model selected`, the arguments, and three matching segments. If the model response is delayed, use the previously obtained log and explicitly identify it as an earlier run. |
| 60–75 s | Show the generated Ukrainian-language notes and local report; explain the distinction between deterministic computation and language generation. |
| 75–90 s | Invite a peer to replace `model` with `data` (expected: two occurrences in segments starting at 0 and 30 s), state a limitation, and explain the user's next action. |

**Interpretation:** The three occurrences of `model` identify three segments that can be reread to review the topic of models. Word frequency alone does not establish the importance of a concept or the quality of learning.

## 9. Limitations, responsibility, and future work

- The current prototype does not connect to YouTube. It uses only the synthetic ML01 transcript, not material from a real lecture.
- Search is lexical; timestamps correspond to segment starts. The statistics are not measures of teaching effectiveness.
- Llama 3.2:3b sometimes produces incorrect tool calls or grammatically or substantively flawed learning materials. A person should review the notes, translations, and test questions before use.
- No separate quantitative experiment has been conducted to assess LLM quality, generalization to other lectures, or learning outcomes.
- Next steps: approved import of authorized transcripts, chunk-based processing of long lectures, evaluation criteria for Ukrainian-language generation, and additional analytical functions. These features have not been implemented yet.
- The change in the application domain of the original educational template requires instructor approval; such approval has not yet been confirmed.

**Conclusion:** A working local transcript analysis prototype has been implemented. The three custom MCP tools passed the final automated tests. Actual interaction with a local language model and separate generation of a graphical report were demonstrated. The results support a specific learning task but do not establish improved learning effectiveness.

**Template provenance:** [Marry-Cristmas-Project — MCP course](https://github.com/RomanMykolaichuk/Marry-Cristmas-Project), CP4 Academic Literature Assistant. The custom adaptation is developed in `MyCP4` while preserving earlier work. Public publication was not performed as part of the documented tests and is not required for the demonstration. Do not share secrets, private data, `.env`, `.venv`, or private logs.
