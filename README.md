# LLM Prompt Toolkit

Prompt-engineering toolkit: versioned templates, structured-output validation, guardrails, and an offline evaluator for regression-testing prompts.

![Project screenshot](assets/screenshot.svg)

## Architecture
Template registry → variable rendering → guardrail checks → provider-agnostic client interface → evaluator scoring (format, keywords, length). Works offline with a mock provider; plug in any LLM API.

## Run
```bash
python3 -m src.demo
```

## Test
```bash
python3 -m unittest discover -s tests -v
```

## What this demonstrates
- Production-style structure, validation and error handling
- Automated tests with no paid service required for the demo
- Clear configuration through environment variables where applicable
- Honest scope: demo data is labelled and no fake customers or metrics are claimed

Built by Muhammad Umer Mubarik.
