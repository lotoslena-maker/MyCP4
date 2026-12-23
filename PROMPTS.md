# Academic Literature Assistant — guided AI-assisted coding

Optional; no AI service required. Read AGENTS.md first. Work in your own folder. State your own question and independent predictions; the example is not a submission. Use get_reference and filter_references on fictional metadata. Add a fictional L7 education record from 2026 with method review; filter education since 2025 should yield L2/L5/L7 (3). Personalise retrieval to L7 and predict fields. Add count_by_method; education counts should be survey 1, experiment 1, review 2. Preserve the permitted topics/year range and reject unknown IDs or topics. No claim about real publications or quality.

## 1. Understand

Read AGENTS.md, PROMPTS.md, data, functions.py, schemas.py, server.py and expected.json. Explain the two registered tools, inputs, outputs, validation and how the probe works. Do not change files.

## 2. Prepare

Explain each command before running it. Use Python 3.12 and the supplied prepare.py in this folder; do not install globally. Run the existing probe; report actual PASS/FAIL and the smallest safe error. Do not modify files to hide a failure.

## 3. Modify tools

Adapt the existing two registered read-only tools to my specified question and dataset. Propose the changes first. Preserve semantic validation, structured outputs and the two-tool catalogue. Review each diff with me. Case context: Use get_reference and filter_references on fictional metadata. Add a fictional L7 education record from 2026 with method review; filter education since 2025 should yield L2/L5/L7 (3). Personalise retrieval to L7 and predict fields. Add count_by_method; education counts should be survey 1, experiment 1, review 2. Preserve the permitted topics/year range and reject unknown IDs or topics. No claim about real publications or quality.

## 4. Add third tool

In the existing Day 2 folder, propose the third read-only operation, input/output contract and validation. Register it in server.py, update schemas.py if needed and add its expected.json check. Set checkpoint to 3. Do not overwrite the two adapted tools. Case context: Use get_reference and filter_references on fictional metadata. Add a fictional L7 education record from 2026 with method review; filter education since 2025 should yield L2/L5/L7 (3). Personalise retrieval to L7 and predict fields. Add count_by_method; education counts should be survey 1, experiment 1, review 2. Preserve the permitted topics/year range and reject unknown IDs or topics. No claim about real publications or quality.

## 5. Validation

Identify invalid, missing and boundary arguments. Add explicit controlled rejection without inventing data, arbitrary file paths, writes or commands. Explain how a valid retry recovers. Case context: Use get_reference and filter_references on fictional metadata. Add a fictional L7 education record from 2026 with method review; filter education since 2025 should yield L2/L5/L7 (3). Personalise retrieval to L7 and predict fields. Add count_by_method; education counts should be survey 1, experiment 1, review 2. Preserve the permitted topics/year range and reject unknown IDs or topics. No claim about real publications or quality.

## 6. Tests

Use my independently calculated expected values. Extend checks for positive, negative and recovery cases. Run the real local probe. Do not alter expectations just to obtain PASS. Report actual status and separate model evidence. Case context: Use get_reference and filter_references on fictional metadata. Add a fictional L7 education record from 2026 with method review; filter education since 2025 should yield L2/L5/L7 (3). Personalise retrieval to L7 and predict fields. Add count_by_method; education counts should be survey 1, experiment 1, review 2. Preserve the permitted topics/year range and reject unknown IDs or topics. No claim about real publications or quality.

## 7. Debug

Identify whether the failure is setup, plain function, schema, registration or call. Suggest the smallest reviewed fix; do not delete my work, reinstall globally or disable validation. Rerun the failing and relevant existing checks.

## 8. Document

Update README and project notes: purpose, data provenance, three tool contracts, personal changes, independently predicted values, actual test results, run commands, version and limitation. Do not claim unobserved execution or include secrets.
