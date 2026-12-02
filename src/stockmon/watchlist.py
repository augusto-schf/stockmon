import json
from stockmon.config import APP_DIR, WATCHLIST_FILE

def load () -> list[str]:
    """load the list of tracking stocks"""
    if not WATCHLIST_FILE.is_file():
        return []

    return json.loads(WATCHLIST_FILE.read_text())

def save (tickers : list[str]) -> None:
    """save the tickers in to the watchlist file""" 
    tickers = sorted(tickers)
    APP_DIR.mkdir(parents=True, exist_ok=True)
    WATCHLIST_FILE.write_text(json.dumps(tickers, indent=2))

def add (tickers : list[str]) -> list[str]:
    """adds new tickers to track and returns the new ones"""
    current = load()
    added = []

    for t in tickers:
        t = t.upper()
        if not t in current:
            current.append(t)
            added.append(t)

    save(current)
    return added

def remove (tickers : list[str]) -> list[str]:
    """removes tickers from the track list and returns the removed ones"""
    current = load()
    removed = []

    for t in tickers:
        t = t.upper()
        if t in current:
            current.remove(t)
            removed.append(t)

    save(current)
    return removed