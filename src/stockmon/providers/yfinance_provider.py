"""Fonte de dados usando a biblioteca yfinance (Yahoo Finance)."""

import logging
import math
from datetime import datetime

import pandas as pd
import yfinance as yf

from stockmon.providers.base import DataProvider

# O yfinance imprime avisos no terminal quando um ticker não existe
# (ex.: "possibly delisted"). Silenciamos para o stockmon mostrar as próprias mensagens.
logging.getLogger("yfinance").setLevel(logging.CRITICAL)


class TickerNotFoundError(Exception):
    """O ticker não existe ou não tem dados na fonte."""


class YFinanceProvider(DataProvider):
    def get_quote(self, ticker: str) -> dict:
        """Cotação atual (com atraso de ~15 min na B3)."""
        info = yf.Ticker(ticker).fast_info

        try:
            price = info.last_price
            previous_close = info.previous_close
        except (KeyError, TypeError) as e:
            raise TickerNotFoundError(ticker) from e

        # Ticker inválido costuma voltar como None ou NaN ("not a number")
        if price is None or math.isnan(price):
            raise TickerNotFoundError(ticker)

        change_pct = (price - previous_close) / previous_close * 100

        return {
            "ticker": ticker,
            "price": price,
            "previous_close": previous_close,
            "change_pct": change_pct,
            "day_high": info.day_high,
            "day_low": info.day_low,
            "volume": info.last_volume,
            "currency": info.currency,
            "fetched_at": datetime.now(),
        }

    def get_history(self, ticker: str, interval: str, period: str) -> pd.DataFrame:
        """Série histórica de preços.

        interval: espaço entre os dados  -> "1m", "5m", "15m", "1h", "1d", "1wk", "1mo"
        period:   tamanho total da série -> "1d", "5d", "1mo", "3mo", "6mo", "1y", "5y", "max"
        """
        df = yf.Ticker(ticker).history(period=period, interval=interval)

        if df.empty:
            raise TickerNotFoundError(ticker)

        # Padroniza: só as colunas que importam, com nomes em minúsculo
        df = df[["Open", "High", "Low", "Close", "Volume"]]
        df.columns = ["open", "high", "low", "close", "volume"]
        df.index.name = "datetime"
        return df

    def validate_ticker(self, ticker: str) -> bool:
        """True se o ticker existe e tem dados recentes."""
        try:
            df = yf.Ticker(ticker).history(period="5d", interval="1d")
        except Exception:
            return False
        return not df.empty
