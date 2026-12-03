import json
import pathlib
import pytest
from src.bot import get_bot

CASES = json.loads((pathlib.Path(__file__).parent.parent / "data" / "test_cases.json").read_text())


@pytest.fixture(scope="session")
def bot():
    return get_bot()


def cases(group):
    """Turn JSON cases into pytest params with readable test IDs."""
    return [pytest.param(c, id=c["id"]) for c in CASES[group]]
