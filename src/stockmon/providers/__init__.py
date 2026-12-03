from datetime import timedelta

from stockmon.config import QUOTES_CACHE_PATH
from stockmon.providers.base import DataProvider
from stockmon.providers.cached_provider import CachedProvider
from stockmon.providers.yfinance_provider import YFinanceProvider

DEFAULT_MAX_AGE = timedelta(minutes=15)


def get_provider (max_age : timedelta = DEFAULT_MAX_AGE) -> DataProvider:
    return CachedProvider(
        inner=YFinanceProvider(),
        cached_path=QUOTES_CACHE_PATH,
        max_age=max_age,
    )
