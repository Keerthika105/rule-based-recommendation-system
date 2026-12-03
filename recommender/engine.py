"""Problems 2-5: counting, favorite category, ranking, recommendation rules."""
from typing import Dict, Iterable, List, Optional, Tuple

from .parser import Event

# Problem 3 weights: a LIKE signals stronger interest than a VIEW.
DEFAULT_WEIGHTS: Dict[str, int] = {"VIEW": 1, "LIKE": 3}
# Problem 5 weights: VIEW and LIKE count equally.
EQUAL_WEIGHTS: Dict[str, int] = {"VIEW": 1, "LIKE": 1}


def _for_user(events: Iterable[Event], user: Optional[str]) -> List[Event]:
    return [e for e in events if user is None or e.user == user]


def _count(events: Iterable[Event], action: str) -> Dict[str, int]:
    counts: Dict[str, int] = {}
    for e in events:
        if e.action == action:
            counts[e.item] = counts.get(e.item, 0) + 1
    return counts


def _ranked(counts: Dict[str, int]) -> List[Tuple[str, int]]:
    """Sort by count descending, ties broken alphabetically (deterministic)."""
    return sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))


# Problem 2 ---------------------------------------------------------------
def view_counts(events: Iterable[Event], user: Optional[str] = None) -> Dict[str, int]:
    """How many times each item was viewed."""
    return _count(_for_user(events, user), "VIEW")


def like_counts(events: Iterable[Event], user: Optional[str] = None) -> Dict[str, int]:
    """How many times each item was liked."""
    return _count(_for_user(events, user), "LIKE")


# Problem 3 ---------------------------------------------------------------
def category_scores(
    events: Iterable[Event],
    weights: Optional[Dict[str, int]] = None,
    user: Optional[str] = None,
) -> Dict[str, int]:
    """Weighted interest score per category."""
    weights = DEFAULT_WEIGHTS if weights is None else weights
    scores: Dict[str, int] = {}
    for e in _for_user(events, user):
        scores[e.category] = scores.get(e.category, 0) + weights.get(e.action, 0)
    return scores


def favorite_category(
    events: Iterable[Event], user: Optional[str] = None
) -> Optional[Tuple[str, int]]:
    """Category with the highest weighted score (ties -> alphabetical)."""
    scores = category_scores(events, DEFAULT_WEIGHTS, user)
    if not scores:
        return None
    best = min(scores, key=lambda c: (-scores[c], c))
    return best, scores[best]


# Problem 4 ---------------------------------------------------------------
def top_liked(events: Iterable[Event], n: int = 3, user: Optional[str] = None) -> List[str]:
    """Top-N most liked items (ties -> alphabetical)."""
    return [item for item, _ in _ranked(like_counts(events, user))[:n]]


# Problem 5 ---------------------------------------------------------------
def recommend_category(
    events: Iterable[Event], user: Optional[str] = None
) -> Optional[str]:
    """Category to recommend from: most VIEW+LIKE interactions."""
    scores = category_scores(events, EQUAL_WEIGHTS, user)
    if not scores:
        return None
    return min(scores, key=lambda c: (-scores[c], c))


# Bonus: full rule-based recommendation ------------------------------------
def recommend_items(events: Iterable[Event], user: str, n: int = 3) -> List[str]:
    """Recommend items to a user.

    Rules:
      1. Find the user's favorite category.
      2. Collect items in that category the user has NOT interacted with yet.
      3. Rank them by overall popularity (views + likes by all users).
    """
    events = list(events)
    fav = recommend_category(events, user)
    if fav is None:
        return []
    seen = {e.item for e in events if e.user == user}
    popularity: Dict[str, int] = {}
    for e in events:
        if e.category == fav and e.item not in seen:
            popularity[e.item] = popularity.get(e.item, 0) + 1
    return [item for item, _ in _ranked(popularity)[:n]]
