# Academic Literature Assistant — CP4 final-template

## Why
Turn an academic question into a small read-only, verifiable tool.
All titles are fictional. Metadata cannot establish findings or publication quality.

## Start here
Extract this ZIP into a new folder (never overwrite your own work). Open that folder in VS Code if desired. Python 3.12 is required. CP0 needs no packages or network after extraction; CP1–CP4 require initial dependency access. No AI account, API key, GitHub login or port forwarding is needed to run the probe.

Windows PowerShell: `py -3.12 prepare.py`
Ubuntu: `python3.12 prepare.py`

The script creates .venv, installs the pinned MCP package with the verified constraints, checks dependencies and runs the probe. Repeat with .venv/Scripts/python.exe probe.py (Windows) or .venv/bin/python probe.py (Ubuntu).

## What to do
Personalise this project for your own academic question. Change permitted data or logic, independently predict results, add or update positive and negative tests, and document your own changes.

Registered MCP tools: get_reference, filter_references, count_by_method.
Inspect expected.json only after predicting the valid and invalid results. CP0 verifies ordinary functions; CP1–CP4 execute actual MCP standard input/output (stdio) requests through the SDK. A passing probe is not evidence of a model call.

## Files
- data/: synthetic data; use no sensitive data.
- functions.py: ordinary Python logic.
- schemas.py: output contracts.
- server.py (CP1+): MCP registration.
- expected.json and probe.py: repeatable checks, invalid input and recovery.
- describe_tools.py (CP1+): actual discovered tool names and descriptions.
- fresh_imports.py: clears only the two local generated module caches before loading current source; rapid edits cannot silently reuse stale bytecode.

## Guided development
Read AGENTS.md and PROMPTS.md for optional AI assistance. Day 2: adapt two tools in a personal CP2 copy. Day 4: continue that copy and register the third using CP3/CP4 as separate recovery references. No AI account required. Review each change and predict tests independently.

## Personal adaptation
Add a fictional education entry with a 2026 year and review method. Predict the new filter count and update the test before running it.
Keep the supplied checkpoint unchanged as a backup. Make your own copy. Do not change tests simply to hide an incorrect result.

## Recovery and submission
If stuck, save your personal files and extract the matching checkpoint into a separate folder. Run prepare.py. Use Essential browser exercises if setup blocks learning. Submit your own source, permitted data, test evidence and run instructions privately; exclude .venv, secrets and logs. No remote publishing is required.
