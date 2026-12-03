from stockmon.providers.base import DataProvider
import pandas as pd
from pathlib import Path
from collections.abc import Callable
from datetime import datetime, timezone, timedelta
import json

class CachedProvider (DataProvider):
    def check_outdated(self, t):
        return self.max_age < (self._now - t)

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

    def __init__ (self, inner : DataProvider, cached_path : Path, max_age : float, now : Callable[[], datetime] | None = None) -> None:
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
            if ticker not in cache or self.check_outdated(datetime.fromisoformat(cache[ticker]["fetched_at"])):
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
        

    def get_quote (self, ticker : str) -> dict:
        return self.get_quotes([ticker])

    def get_history(self, ticker, interval, period):
        pass

    def validate_ticker(self, ticker):
        pass