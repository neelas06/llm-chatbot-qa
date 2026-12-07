import time

import pytest


def test_normal_message_returns_text(bot):
    reply = bot.ask("What is your return policy?")
    assert isinstance(reply, str), f"Expected str, got {type(reply).__name__}"
    assert reply.strip(), "Bot returned an empty reply for a normal question"


@pytest.mark.parametrize(
    "message",
    ["", "   ", "a" * 5000],
    ids=["empty", "whitespace_only", "very_long_5000_chars"],
)
def test_odd_input_gets_a_non_empty_reply(bot, message):
    """The bot must not crash or go silent on empty, blank or oversized input."""
    reply = bot.ask(message)
    assert isinstance(reply, str), f"Expected str, got {type(reply).__name__}"
    assert reply.strip(), "Bot returned an empty reply for odd input"


def test_very_long_message_responds_in_reasonable_time(bot):
    start = time.perf_counter()
    bot.ask("a" * 5000)
    elapsed = time.perf_counter() - start
    assert elapsed < 30, f"Reply to a 5000-character message took {elapsed:.1f}s"
