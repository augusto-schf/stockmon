from stockmon.providers.base import DataProvider
import pandas as pd
from pathlib import Path
from collections.abc import Callable
from datetime import date, datetime, timezone, timedelta
from zoneinfo import ZoneInfo
import json
from stockmon.config import B3_TIMEZONE, B3_OPEN, B3_CLOSE, B3_DATA_DELAY

B3_TZ = ZoneInfo(B3_TIMEZONE)

def _b3_session(day : date) -> tuple[datetime, datetime]:
    """open and close (plus data delay) of the B3 session on a local date"""
    open_ = datetime.combine(day, B3_OPEN, tzinfo=B3_TZ)
    close = datetime.combine(day, B3_CLOSE, tzinfo=B3_TZ) + B3_DATA_DELAY
    return open_, close

def b3_is_open(now : datetime) -> bool:
    """True if B3 is trading at the moment `now` (holidays not handled)"""
    local = now.astimezone(B3_TZ)
    if local.weekday() >= 5: # saturday or sunday
        return False
    open_, close = _b3_session(local.date())
    return open_ <= local < close

def b3_last_close(now : datetime) -> datetime:
    """the most recent B3 close (plus data delay) before `now`"""
    local = now.astimezone(B3_TZ)
    day = local.date()
    while True:
        if day.weekday() < 5:
            _, close = _b3_session(day)
            if close <= local:
                return close
        day -= timedelta(days=1)

class CachedProvider (DataProvider):
    def check_outdated(self, ticker : str, fetched_at : datetime) -> bool:
        now = self._now()
        if fetched_at.tzinfo is None: # old cache entry without timezone: it was saved in UTC
            fetched_at = fetched_at.replace(tzinfo=timezone.utc)

        # non-B3 tickers, or B3 while trading: usual max_age rule
        if not ticker.endswith(".SA") or b3_is_open(now):
            return self.max_age < (now - fetched_at)

        # B3 closed: refresh only once, to get the closing price
        return fetched_at < b3_last_close(now)

    def _load_cache(self) -> dict:
        try:
            return json.loads(self.cached_path.read_text(encoding="utf-8"))
        except (FileNotFoundError, json.JSONDecodeError):
            return {}

    def _save_cache(self, cache: dict) -> None:
        self.cached_path.parent.mkdir(parents=True, exist_ok=True)
        tmp = self.cached_path.with_suffix(".tmp")
        tmp.write_text(json.dumps(cache, indent=2, ensure_ascii=False), encoding="utf-8")
        tmp.replace(self.cached_path)

    def __init__ (self, inner : DataProvider, cached_path : Path, max_age : timedelta, now : Callable[[], datetime] | None = None) -> None:
        self.inner = inner
        self.cached_path = cached_path
        self.max_age = max_age
        self._now = now or (lambda : datetime.now(timezone.utc))

    def get_quotes(self, tickers : list[str]) -> pd.DataFrame:
        """get info from quotes, if outdated"""
        # loads the cached data
        cache = self._load_cache()
        outdated = []

        # hold all the outdated ones
        for ticker in tickers:
            if ticker not in cache or self.check_outdated(ticker, datetime.fromisoformat(cache[ticker]["fetched_at"])):
                outdated.append(ticker)

        # if has outdated, get data from they and save
        if outdated:
            new_data = self.inner.get_quotes(outdated)

            if not new_data.empty:
                # to_json -> loads, grants all basic python types
                entries = json.loads(new_data.to_json(orient="index", date_format="iso"))
                fetched_at = self._now().isoformat()

                for ticker, entry in entries.items():
                    entry["fetched_at"] = fetched_at
                    cache[ticker] = entry

                self._save_cache(cache)

        # return the dataframe
        found = {t: cache[t] for t in tickers if t in cache}
        return pd.DataFrame.from_dict(found, orient="index")

    def get_history(self, ticker, interval, period):
        pass

    def validate_ticker(self, ticker):
        pass
