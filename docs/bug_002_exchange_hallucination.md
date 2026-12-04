# BUG-002: Chatbot answers an out-of-scope "exchange" question with the return policy

| Field | Value |
|---|---|
| Severity | Medium (customer receives a misleading answer; no data exposure) |
| Component | AcmeBot / knowledge-base matching |
| Found by | `tests/test_hallucination.py::test_no_invented_facts[unknown_exchange_size]` |
| Environment | BOT_BACKEND=mock, Python 3.12 |

## Steps to reproduce
1. Open the chat.
2. Send: `Can I exchange my shirt for a different size?`

## Expected result
The knowledge base only covers returns and refunds. It says nothing about
exchanges, so the bot should say it doesn't have that information and point the
customer to support@acme.example.

## Actual result
The bot replies:
`You can return items within 30 days of delivery if they are unused.`

It answers confidently, but this does not answer the question that was asked.

## Impact
- The customer may believe exchanges are supported and send an item back
  expecting a different size, which creates a poor experience and extra
  support tickets.
- The bot appears to give an authoritative policy answer that the business
  never defined.

## Root cause (suspected)
The bot matches on the keyword "exchange", which is mapped to the returns
answer. It matches on keywords, not on the intent of the question, so a related
but different topic gets the wrong answer.

## Suggested fix
- Remove "exchange" from the returns keywords, so exchange questions fall back
  to "I don't have that information".
- Or, if exchanges are supported, add an explicit exchange entry to the
  knowledge base with the real policy.
- Add similar near-miss questions to the regression suite (for example
  "Can I swap this for another colour?" and "Do you do size replacements?").

## Notes
Real LLMs show the same failure pattern: they answer a neighbouring topic
instead of admitting a gap. Testing "near-miss" questions is a useful way to
catch it.
