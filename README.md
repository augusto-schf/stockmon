# stockmon

A command-line tool to track and analyse stock market data.

Keep a watchlist of tickers, check current quotes, set price alerts, and export price history to CSV for basic statistical analysis.

> **Status:** under active development. Commands and file formats may change.

## Author

Augusto S. Huff
Undergraduate student at IMPA Tech, Rio de Janeiro, Brazil
al.augusto.huff@impatech.edu.br

## Requirements

- Python 3.11+
- [typer](https://typer.tiangolo.com/)
- [rich](https://github.com/Textualize/rich)
- [pandas](https://pandas.pydata.org/)
- [yfinance](https://github.com/ranaroussi/yfinance)

Development: `pytest`, `pytest-cov`, `ruff`.

## Installation

```bash
git clone https://github.com/augusto-schf/stockmon.git
cd stockmon
pip install -e ".[dev]"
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
stockmon alert check                      # check all alerts once (planned)
stockmon alert watch --every 300 --until 18:00   # check repeatedly until 18:00 or Ctrl+C (planned)
```

The alert type comes first, then its value, then one or more tickers. `cross_sma` takes a whole number of days. `--every` is in seconds (minimum 60).

## Caching

Quotes are cached locally to avoid hitting Yahoo Finance rate limits. All requests go through a cached provider: a layer between the commands and `yfinance` that reuses saved quotes while they are fresh and fetches only the outdated ones, in a single batch.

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

## Notes

Market data is provided by Yahoo Finance through `yfinance` and may be delayed or incomplete. This project is for educational purposes and is not financial advice.

AI tools were used as an aid during development. All code was reviewed by the author, who takes full responsibility for the final result.

## License

MIT. See [LICENSE](LICENSE).
