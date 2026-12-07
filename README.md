# stockmon

CLI tool to track stocks, set price alerts and export data — with B3 support.

![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)
![Python 3.12+](https://img.shields.io/badge/python-3.12%2B-blue.svg)

<!-- TODO: record the demo GIF and save it as docs/demo.gif -->
![demo](docs/demo.gif)

> **Status:** under active development. Commands and file formats may change.

## Features

- **Watchlist:** add and remove tickers, and see them all with their latest quotes.
- **Quotes:** current price, change, high, low and volume for any ticker.
- **Price alerts:** create, list and remove alerts of four types: `above`, `below`, `cross_sma` (crosses an n-day moving average) and `change` (percent change). Checking them is on the [roadmap](#roadmap).
- **B3 support:** `PETR4` becomes `PETR4.SA` automatically, and the cache follows B3 trading hours.
- **Local cache:** quotes are reused while fresh, avoiding Yahoo Finance rate limits.

## Installation

[pipx](https://pipx.pypa.io/) installs Python command-line tools in isolated environments and puts them on your `PATH`.

Install pipx:

```bash
sudo apt install pipx                # Debian/Ubuntu
brew install pipx                    # macOS
python3 -m pip install --user pipx   # any system with pip
pipx ensurepath                      # then restart the terminal
```

Install stockmon:

```bash
pipx install git+https://github.com/augusto-schf/stockmon
```

Requires Python 3.12+. Dependencies ([typer](https://typer.tiangolo.com/), [rich](https://github.com/Textualize/rich), [pandas](https://pandas.pydata.org/), [yfinance](https://github.com/ranaroussi/yfinance)) are installed automatically.

## Quick start

```bash
stockmon track PETR4 VALE3 AAPL     # add tickers to the watchlist
stockmon list                       # watchlist with the latest quotes
stockmon alert add above 40 PETR4   # alert when PETR4 goes above 40
stockmon alert list                 # show alerts and their ids
```

## Usage

```bash
stockmon track PETR4 VALE3   # add tickers to the watchlist
stockmon untrack VALE3       # remove tickers
stockmon list                # show the watchlist with the latest quotes
stockmon info PETR4 ITUB4    # current quote for one or more tickers
stockmon reset               # delete all user data (asks for confirmation)
stockmon --help
```

B3 tickers get the `.SA` suffix automatically (`PETR4` becomes `PETR4.SA`). Other tickers, such as `AAPL`, are used as typed.

### Alerts

```bash
stockmon alert add above 40 PETR4 VALE3   # price goes above 40
stockmon alert add below 35 PETR4         # price goes below 35
stockmon alert add cross_sma 20 PETR4     # price crosses its 20-day moving average
stockmon alert add change 5 ITUB4         # price changes by 5%
stockmon alert list                       # show all alerts and their ids
stockmon alert remove 2                   # remove alert 2
stockmon alert remove 1 3                 # remove alerts 1 to 3
```

The alert type comes first, then its value, then one or more tickers. `cross_sma` takes a whole number of days.

## Caching

All requests go through a cached provider: a layer between the commands and `yfinance` that reuses saved quotes while they are fresh and fetches only the outdated ones, in a single batch.

A cached quote is outdated when:

- it is older than 15 minutes (non-B3 tickers, and B3 tickers during trading hours);
- it was fetched before the last close (B3 tickers outside trading hours). The closing price is fetched once and reused until the market opens again.

B3 trading hours are set in `config.py`: 10:00 to 18:00 Brasília time, plus a 20-minute margin because B3 data from Yahoo Finance is delayed. B3 changes its hours twice a year, so these values may need updating. Holidays are not handled yet.

The `updated` column shows when each quote was fetched.

User data is stored in the standard application folder of your system:

| System  | Folder                                    |
|---------|-------------------------------------------|
| Linux   | `~/.config/stockmon/`                     |
| macOS   | `~/Library/Application Support/stockmon/` |
| Windows | `%APPDATA%\stockmon\`                     |

`watchlist.json` holds the watchlist, `alerts.json` holds the alerts, and `cache/quotes.json` holds the cached quotes. The cache can be deleted at any time; it is rebuilt on the next request.

## Development

```bash
git clone https://github.com/augusto-schf/stockmon.git
cd stockmon
pip install -e ".[dev]"   # editable install with pytest, pytest-cov and ruff
pytest                    # run the tests
pytest --cov=stockmon     # with coverage
ruff check .              # lint
```

## Roadmap

- `stockmon alert check`: check all alerts once.
- `stockmon alert watch --every 300 --until 18:00`: check alerts repeatedly until a given time or Ctrl+C.
- `stockmon save PETR4 -t 1d -r 6mo`: export price history to CSV, with custom interval and range.
- `stockmon data interp` and `stockmon data stats`: fill gaps in a report and generate statistics (moving average, median, mode and more).
- Daily automatic report updates, merging compatible reports.
- B3 holiday calendar.

## Notes

Market data is provided by Yahoo Finance through `yfinance` and may be delayed or incomplete. This project is for educational purposes and is not financial advice.

AI tools were used as an aid during development. All code was reviewed by the author, who takes full responsibility for the final result.

## Author

Augusto S. Huff
Undergraduate student at IMPA Tech, Rio de Janeiro, Brazil
al.augusto.huff@impatech.edu.br

## License

MIT. See [LICENSE](LICENSE).
