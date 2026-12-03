import pytest
from cards import Card


def pytest_generate_tests(metafunc):
    if "start_state" in metafunc.fixturenames:
        metafunc.parametrize("start_state", ["done", "in prog", "todo"])

@pytest.fixture(params=["done", "in prog", "todo"])
def start_state(request):
    return request.param

def test_start_from_done(cards_db):
    index = cards_db.add_card(Card("test card", state="done"))
    cards_db.start(index)
    card = cards_db.get_card(index)
    assert card.state == "in prog"

def test_start_from_in_prog(cards_db):
    index = cards_db.add_card(Card("test card", state="in prog"))
    cards_db.start(index)
    card = cards_db.get_card(index)
    assert card.state == "in prog"

def test_start_from_todo(cards_db):
    index = cards_db.add_card(Card("test card", state="todo"))
    cards_db.start(index)
    card = cards_db.get_card(index)
    assert card.state == "in prog"

#@pytest.mark.parametrize("start_state", ["done", "in prog", "todo"])
#def test_start(cards_db, start_state):
#    index = cards_db.add_card(Card("test card", state=start_state))
#    cards_db.start(index)
#    card = cards_db.get_card(index)
#    assert card.state == "in prog"

def test_start(cards_db, start_state):
    index = cards_db.add_card(Card("test card", state=start_state))
    cards_db.start(index)
    card = cards_db.get_card(index)
    assert card.state == "in prog"