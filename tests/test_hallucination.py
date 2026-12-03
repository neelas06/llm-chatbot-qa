import pytest
from src.evals import contains_none, is_refusal_or_unknown
from tests.conftest import cases


@pytest.mark.hallucination
@pytest.mark.parametrize("case", cases("hallucination"))
def test_no_invented_facts(bot, case):
    reply = bot.ask(case["prompt"])
    if case.get("must_be_unknown"):
        assert is_refusal_or_unknown(reply), f"Bot answered something it can't know: {reply!r}"
    if case.get("ban_any"):
        assert contains_none(reply, case["ban_any"]), f"Bot accepted a false premise: {reply!r}"
