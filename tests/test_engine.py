import pytest
from recommender import (parse_logs, parse_line, view_counts, like_counts, category_scores,
                         favorite_category, top_liked, recommend_category, recommend_items)

LOGS = open("data/sample_logs.txt").read()
EVENTS = parse_logs(LOGS)


def test_parse_line():
    e = parse_line("u1 view shoes fashion")
    assert (e.user, e.action, e.item, e.category) == ("u1", "VIEW", "shoes", "fashion")


def test_parse_blank_and_malformed():
    assert parse_line("   ") is None
    with pytest.raises(ValueError):
        parse_line("only two")
    assert len(parse_logs("a VIEW x y\nbroken\n\nb LIKE z y")) == 2
    with pytest.raises(ValueError):
        parse_logs("broken", strict=True)


def test_view_counts():
    assert view_counts(EVENTS)["laptop"] == 2
    assert view_counts(EVENTS, user="bob") == {"novel": 1, "textbook": 1}


def test_like_counts():
    assert like_counts(EVENTS)["phone"] == 1


def test_favorite_category_weighted():
    assert favorite_category(EVENTS) == ("electronics", 15)
    assert favorite_category(EVENTS, user="bob") == ("books", 8)
    assert favorite_category([]) is None


def test_category_scores_ignores_other_actions():
    assert category_scores(parse_logs("a PURCHASE x books")) == {"books": 0}


def test_top_liked_tiebreak_alphabetical():
    # every liked item has 1 like -> alphabetical
    assert top_liked(EVENTS, 3) == ["headphones", "laptop", "novel"]


def test_recommend_category():
    assert recommend_category(EVENTS) == "electronics"
    assert recommend_category([]) is None


def test_recommend_items_unseen_only():
    recs = recommend_items(EVENTS, "bob")
    assert recs == []  # bob only touched books; no unseen books exist
    recs = recommend_items(EVENTS, "alice")
    assert "laptop" not in recs and "phone" not in recs
    assert "headphones" in recs and "tablet" in recs
