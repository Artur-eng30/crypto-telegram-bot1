import json
import os

STATE_FILE = "seen_news.json"


def load_seen_titles() -> set[str]:
    if not os.path.exists(STATE_FILE):
        return set()

    try:
        with open(STATE_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)

        if isinstance(data, list):
            return set(data)

        return set()
    except Exception:
        return set()


def save_seen_titles(seen_titles: set[str]) -> None:
    with open(STATE_FILE, "w", encoding="utf-8") as f:
        json.dump(list(seen_titles), f, ensure_ascii=False, indent=2)


SEEN_TITLES = load_seen_titles()


def is_seen(title: str) -> bool:
    return title in SEEN_TITLES


def mark_seen(title: str) -> None:
    SEEN_TITLES.add(title)
    save_seen_titles(SEEN_TITLES)