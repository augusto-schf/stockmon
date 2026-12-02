from stockmon.providers.base import DataProvider

import yfinance as yf
import pandas as pd
import re
IBOVESPA_STYLE = re.compile(r"[A-Za-z]{4}[0-9]{1,2}")

class YFinanceProvider (DataProvider):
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