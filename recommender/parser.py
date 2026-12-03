"""Problem 1: Parsing activity logs.

Each log line has four whitespace-separated fields:

    <user> <action> <item> <category>

Example:  alice VIEW laptop electronics
"""
from dataclasses import dataclass, asdict
from typing import Iterable, List, Optional, Union


@dataclass(frozen=True)
class Event:
    user: str
    action: str
    item: str
    category: str

    def to_dict(self) -> dict:
        return asdict(self)


def parse_line(line: str) -> Optional[Event]:
    """Parse one log line. Returns None for blank lines.

    Raises ValueError if the line has fewer than 4 fields.
    """
    if not line.strip():
        return None
    parts = line.split()
    if len(parts) < 4:
        raise ValueError(f"Malformed log line (need 4 fields): {line!r}")
    user, action, item, category = parts[:4]
    return Event(user, action.upper(), item, category)


def parse_logs(source: Union[str, Iterable[str]], strict: bool = False) -> List[Event]:
    """Parse many lines (a string or an iterable of lines) into Events.

    Malformed lines are skipped unless ``strict=True``, in which case
    a ValueError is raised.
    """
    lines = source.splitlines() if isinstance(source, str) else source
    events: List[Event] = []
    for line in lines:
        try:
            event = parse_line(line)
        except ValueError:
            if strict:
                raise
            continue
        if event is not None:
            events.append(event)
    return events
