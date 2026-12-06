from pathlib import Path
from datetime import time, timedelta
import typer

APP_DIR = Path(typer.get_app_dir("stockmon")) # default folder to save user data
ALERTS_FILE = APP_DIR / "alerts.json" # locate watchlist.json file
WATCHLIST_FILE = APP_DIR / "watchlist.json" # locate watchlist.json file
QUOTES_CACHE_PATH = APP_DIR / "cache" / "quotes.json"

# B3 trading hours (Brasília local time). B3 changes them twice a year,
# following US daylight saving time: check b3.com.br and update these.
B3_TIMEZONE = "America/Sao_Paulo"
B3_OPEN = time(10, 0)
B3_CLOSE = time(18, 0) # end of the closing call
B3_DATA_DELAY = timedelta(minutes=20) # yfinance B3 quotes come delayed