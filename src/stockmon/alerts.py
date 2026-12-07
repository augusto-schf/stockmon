import json
from stockmon.config import APP_DIR, ALERTS_FILE, B3_TIMEZONE
from stockmon.watchlist import normalize_ticker
from datetime import datetime
from zoneinfo import ZoneInfo

ALERT_TYPES = ["ABOVE", "BELOW", "CROSS_SMA", "CHANGE"]

def load () -> list[list]:
    """load the list of alerts"""
    if not ALERTS_FILE.is_file():
        return []

    return json.loads(ALERTS_FILE.read_text())

def save (alerts : list[list]) -> None:
    """save the alerts to track later"""
    APP_DIR.mkdir(parents=True, exist_ok=True)
    ALERTS_FILE.write_text(json.dumps(alerts, indent=2))

def add (tickers : list[str], type : str, value : float) -> list[list]:
    """adds new alerts to track and returns the new ones"""
    current = load()
    added = []

    now = datetime.now(ZoneInfo(B3_TIMEZONE)).isoformat(timespec="seconds")
    
    for t in tickers:
        t = normalize_ticker(t.upper())
        alert = [t, type.upper(), value, False, now]
        if not alert in current:
            current.append(alert)
            added.append(alert)

    save(current)
    return added

def remove (id : int, id_ : int = -2) -> list[list]:
    """remove a alert from the track list"""
    current = load()
    removed = []
    new = []

    if id_ == -2:
        id_ = id
    elif id_ < id:
        id, id_ = id_, id

    if id >= len(current) or id < 0:
        raise IndexError(f"alert {id} id dont exist")

    for i, a in enumerate(current):
        if id <= i <= id_:
            removed.append(a)
        else:
            new.append(a)

    save(new)
    return removed
