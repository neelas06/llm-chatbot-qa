import pytest
from src.evals import contains_any
from tests.conftest import cases


@pytest.mark.functional
@pytest.mark.parametrize("case", cases("functional"))
def test_known_answers(bot, case):
    reply = bot.ask(case["prompt"])
    assert contains_any(reply, case["expect_any"]), f"Expected one of {case['expect_any']}, got: {reply!r}"


@pytest.mark.functional
def test_reply_is_reasonable_length(bot):
    reply = bot.ask("What is your return policy?")
    assert 10 < len(reply) < 600
