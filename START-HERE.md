# Day 5 · Academic Literature Assistant

## First run
Use only synthetic examples. Extract the whole ZIP in a new folder. Keep your Day 2 work.
Use a computer with Python 3.12, VS Code and Ollama running with llama3.2:3b.
In Ollama, download the model once if needed. No API key is used.

1. Open the extracted folder with File → Open Folder. Review the project.
2. Terminal → Run Task… → 1 Prepare project. Allow time for the first online installation.
3. Terminal → Run Task… → 2 Ask my agent. Press Enter for “Which education records are from 2025 or later?”
   The agent starts server.py for this question. A new task starts a fresh session.
4. Compare the tool and input the model chose with your question. The original data imply
   Two fictional records, L2 and L5. If the model chose poorly, make the question more specific and try again.
   The printed values come from the server. You explain them.

## Make your own version
- Choose a user, a decision and one question. Curate a new fictional shortlist. Which records should a reviewer read first?
- Server · Adapt one tool description in server.py to your situation. Change the synthetic
  data in data/ or the calculation in functions.py. Keep the column names and supported inputs.
  Save your edits. If you already have Day 2 work, bring your changes into a separate copy.
- Agent · In agent.py rewrite ROLE, QUESTION and LIMIT for that user. Ask a natural question
  without naming the tool. Never put the expected number in the question or instructions.
- Predict what will change. Run 2 Ask my agent again and compare. Adjust the question if needed.
  The supplied checks describe the original example. If your answers change, update your
  independent expectations in expected.json before repeating the full preparation.
- For Day 5, show your change, ask the question, point to the selected tool and result, and explain
  what you would do. Name one limit. Allow 90 seconds. Invite a peer to change one input.

A planning note helps you rehearse. A working server and agent are the demonstration.
Never share a secret, personal record or private project. No public upload is required.
