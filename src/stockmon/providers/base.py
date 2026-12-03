from abc import ABC, abstractmethod
import pandas as pd

class DataProvider(ABC):
    @abstractmethod
    def get_quotes(self, tickers : list[str]) -> pd.DataFrame: ...

    @abstractmethod
    def get_quote(self, ticker : str) -> dict: ...

    @abstractmethod
    def get_history(self, ticker : str, interval : str, period : str) -> pd.DataFrame: ...

    @abstractmethod
    def validate_ticker(self, ticker : str) -> bool: ...