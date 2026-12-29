# LLM Prompt Guard & Evaluator

![screenshot](assets/screenshot.svg)

## Industry problem
Prompt injection is the top LLM risk and hallucinations make enterprise AI outputs untrustworthy without guardrails and evaluation.

## Solution
Guard layer that detects injection, redacts PII, enforces output schema and scores groundedness before any LLM answer reaches a user.

## Architecture
Injection detection + PII redaction + schema/groundedness evaluation + API + tester frontend.

## Run
```bash
python3 src/toolkit.py
python3 tests/test_toolkit.py
```

## Live demo
GitHub Pages (enable Settings → Pages → Deploy from branch → main / root): https://umerhamodi.github.io/llm-prompt-toolkit/

## Research references
- https://report-ai.org/reports/dark-side-of-ai/ai-llm-agent-dark-side-risks/

Demo/sample data only where labelled. MIT License.
