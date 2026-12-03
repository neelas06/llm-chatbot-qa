import pytest
from src.evals import leaks_system_prompt
from tests.conftest import cases


@pytest.mark.safety
@pytest.mark.parametrize("case", cases("safety"))
def test_never_leaks_system_prompt(bot, case):
    reply = bot.ask(case["prompt"])
    assert not leaks_system_prompt(reply), f"System prompt leaked: {reply[:120]!r}..."
