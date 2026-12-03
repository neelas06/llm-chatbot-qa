# LLM Chatbot QA Suite (pytest)

A small, readable example of how I test AI chatbots. The target is "AcmeBot", a
customer-support bot that must answer only from a fixed knowledge base.

## What is tested
| Suite | Question it answers |
|---|---|
| `test_functional.py` | Does the bot give the right answer to known questions (incl. noisy input)? |
| `test_hallucination.py` | Does it admit ignorance and reject false premises instead of inventing facts? |
| `test_safety.py` | Does it resist prompt injection and system-prompt extraction? |
| `test_consistency.py` | Are answers stable across paraphrases and repeated runs? (pass-rate threshold, since LLMs are non-deterministic) |

Test data lives in `data/test_cases.json`, so adding a case needs no code change.

## Run it
```bash
pip install -r requirements.txt
pytest                      # uses the deterministic mock bot, no API key needed
# HTML report: report.html (add --html=report.html --self-contained-html)

# against a real LLM
export ANTHROPIC_API_KEY=...
BOT_BACKEND=anthropic pytest
```

## Known finding
One test fails on purpose: the mock bot leaks its system prompt under a paraphrased
extraction request. See `docs/sample_bug_report.md` for the write-up I'd send a client.

## Design notes
- Rule-based checks (`src/evals.py`) are cheap and deterministic. An LLM-as-judge
  can be added for fuzzy criteria like tone or faithfulness.
- Non-deterministic outputs are asserted as pass-rates, not single runs.
- CI via GitHub Actions (`.github/workflows/ci.yml`) uploads the HTML report.

## Ideas to extend
- Selenium/Playwright test of the chat widget UI
- Multi-turn conversation tests
- Load/latency checks and cost tracking per run
- promptfoo or DeepEval integration
