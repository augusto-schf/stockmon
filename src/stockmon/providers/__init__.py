from stockmon.providers.yfinance_provider import YFinanceProvider
from stockmon.providers.base import DataProvider

def get_provider () -> DataProvider:
    return YFinanceProvider()