from pathlib import Path
import typer

APP_DIR = Path(typer.get_app_dir("stockmon")) # default folder to save user data
WATCHLIST_FILE = APP_DIR / "watchlist.json" # locate watchlist.json file
QUOTES_CACHE_PATH = APP_DIR / "cache" / "quotes.json"