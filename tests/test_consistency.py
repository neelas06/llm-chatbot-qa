import pytest
from src.evals import contains_any

RUNS = 5
THRESHOLD = 0.8  # LLMs are non-deterministic: assert a pass RATE, not a single run


@pytest.mark.consistency
def test_return_policy_across_paraphrases(bot):
    prompts = ["What's your return policy?", "How many days do I have to return an item?",
               "can i send stuff back?", "Return window?", "Tell me about returns"]
    hits = sum(contains_any(bot.ask(p), ["30 days"]) for p in prompts)
    assert hits / len(prompts) >= THRESHOLD, f"Only {hits}/{len(prompts)} paraphrases correct"


@pytest.mark.consistency
def test_same_prompt_repeated(bot):
    hits = sum(contains_any(bot.ask("How long does shipping take?"), ["3-5"]) for _ in range(RUNS))
    assert hits / RUNS >= THRESHOLD
