"""
Test Cases
* `list` from an empty database
* `list` from a non-empty database
"""
from cards import Card


def test_list_no_cards(cards_db):
    """Empty db, empty list"""
    assert cards_db.list_cards() == []


def test_list_several_cards(cards_db):
    """
    Given a variety of cards, make sure they get returned.
    """
    orig = [
        Card("foo"),
        Card("bar", owner="me"),
        Card("baz", owner="you", state="in prog"),
    ]

    for c in orig:
        cards_db.add_card(c)

    the_list = cards_db.list_cards()

    assert len(the_list) == len(orig)
    for c in orig:
        assert c in the_list


def test_list_with_owner_filter(cards_db):
    owner_to_find = "me"

    orig = [
        Card("foo"),
        Card("bar", owner=owner_to_find),
        Card("baz", owner="you", state="in prog"),
    ]

    for card in orig:
        cards_db.add_card(card)

    the_list = cards_db.list_cards(owner=owner_to_find)

    assert len(the_list) == 1
    for card in the_list:
        assert card.owner == owner_to_find


def test_list_with_state_filter(cards_db):
    state_to_find = "in prog"

    orig = [
        Card("foo"),
        Card("bar", owner="me"),
        Card("baz", owner="you", state=state_to_find),
    ]

    for card in orig:
        cards_db.add_card(card)

    the_list = cards_db.list_cards(state=state_to_find)

    assert len(the_list) == 1
    for card in the_list:
        assert card.state == state_to_find


def test_list_with_owner_and_state_filter(cards_db):
    owner_to_find = "me"
    state_to_find = "in prog"

    orig = [
        Card("foo"),
        Card("bar", owner=owner_to_find),
        Card("baz", owner=owner_to_find, state=state_to_find),
        Card("qux", owner="you", state=state_to_find),
    ]

    for card in orig:
        cards_db.add_card(card)

    the_list = cards_db.list_cards(owner=owner_to_find, state=state_to_find)

    assert len(the_list) == 1
    for card in the_list:
        assert card.owner == owner_to_find
        assert card.state == state_to_find