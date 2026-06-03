import json
import os
from typing import List, Dict, Any

from event import VALID_TYPES, VALID_REPEATS

DATA_FILE = os.path.expanduser("~/.life_events.json")


def validate_event_data(event: Dict[str, Any]) -> bool:
    required_fields = ["name", "date", "type", "repeat"]
    for field in required_fields:
        if field not in event:
            return False
    
    if event["type"] not in VALID_TYPES:
        return False
    
    if event["repeat"] not in VALID_REPEATS:
        return False
    
    return True


def load_events() -> List[Dict[str, Any]]:
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            events = json.load(f)
            valid_events = [e for e in events if validate_event_data(e)]
            return valid_events
    except (json.JSONDecodeError, IOError):
        return []


def save_events(events: List[Dict[str, Any]]) -> None:
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(events, f, ensure_ascii=False, indent=2)


def add_event(event: Dict[str, Any]) -> None:
    events = load_events()
    event["id"] = len(events) + 1
    events.append(event)
    save_events(events)


def get_event_by_id(event_id: int) -> Dict[str, Any]:
    events = load_events()
    for event in events:
        if event["id"] == event_id:
            return event
    return None
