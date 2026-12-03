from stockmon.providers.base import DataProvider

import yfinance as yf
import pandas as pd
import re
IBOVESPA_STYLE = re.compile(r"[A-Za-z]{4}[0-9]{1,2}")

class YFinanceProvider (DataProvider):
    def __init__ (self):
        self._threads = 2

    def get_quotes(self, tickers: list[str]) -> pd.DataFrame:
        columns = ["price", "prev_close", "change", "change_pct", "open", "high", "low", "volume", "quote_date"]

        if not tickers:
            return pd.DataFrame(columns=columns)

        raw = yf.download(
            tickers,
            period="5d",          # alguns dias para garantir o fechamento anterior (feriados, fim de semana)
            interval="1d",
            group_by="ticker",
            auto_adjust=False,
            threads=self._threads,
            progress=False,
        )

        if raw is None or raw.empty:
            return pd.DataFrame(columns=columns)

        # com um ticker só, algumas versões devolvem colunas de 1 nível: padroniza para 2
        if not isinstance(raw.columns, pd.MultiIndex):
            raw.columns = pd.MultiIndex.from_product([[tickers[0]], raw.columns])

        rows = {}
        for ticker in tickers:
            if ticker not in raw.columns.get_level_values(0):
                continue

            data = raw[ticker].dropna(subset=["Close"])
            if data.empty:
                continue  # ticker inválido: o yfinance devolve a coluna toda NaN

            last = data.iloc[-1]
            price = float(last["Close"])
            prev_close = float(data["Close"].iloc[-2]) if len(data) > 1 else price
            change = price - prev_close

            rows[ticker] = {
                "price": price,
                "prev_close": prev_close,
                "change": change,
                "change_pct": change / prev_close * 100 if prev_close else 0.0,
                "open": float(last["Open"]),
                "high": float(last["High"]),
                "low": float(last["Low"]),
                "volume": int(last["Volume"]) if pd.notna(last["Volume"]) else 0,
                "quote_date": data.index[-1].isoformat(),
            }

        return pd.DataFrame.from_dict(rows, orient="index", columns=columns)

    def get_quote (self, ticker : str) -> dict:
        if IBOVESPA_STYLE.match(ticker):
            ticker = ticker.removesuffix(".SA")+".SA"

        fi = yf.Ticker(ticker).get_fast_info()
        campos = [
            "lastPrice",        # price
            "dayHigh",          # high
            "dayLow",           # low
            "lastVolume",       # vol
            "marketCap",        # mcap
            "yearHigh",         # 52w hi
            "yearLow",          # 52w lo
            "yearChange",       # 1y %
            "fiftyDayAverage",  # ma50
        ]
        d = {k: fi[k] for k in campos}
        return d

    def get_history(self, ticker, interval, period):
        pass

    def validate_ticker(self, ticker):
        pass