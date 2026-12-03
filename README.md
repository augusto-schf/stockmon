# stockmon

A command-line tool to track and analyse stock market data.

Keep a watchlist of tickers, check current quotes, and export price history to CSV for basic statistical analysis.

> **Status:** under active development. Commands and file formats may change.

## Author

Augusto S. Huff
Undergraduate student at IMPA Tech, Rio de Janeiro, Brazil
al.augusto.huff@impatech.edu.br

## Requirements

- Python 3.11+
- [typer](https://typer.tiangolo.com/)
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
stockmon --help
```

B3 tickers get the `.SA` suffix automatically (`PETR4` becomes `PETR4.SA`). Other tickers, such as `AAPL`, are used as typed.

## Caching

Quotes are cached locally to avoid hitting Yahoo Finance rate limits. `list` and `info` only request new data for tickers whose cached quote is older than 15 minutes, and fetch all of them in a single batch. The `updated` column shows when each quote was fetched.

User data is stored in the standard application folder of your system:

| System  | Folder                                    |
|---------|-------------------------------------------|
| Linux   | `~/.config/stockmon/`                     |
| macOS   | `~/Library/Application Support/stockmon/` |
| Windows | `%APPDATA%\stockmon\`                     |

`watchlist.json` holds the watchlist and `cache/quotes.json` holds the cached quotes. The cache can be deleted at any time; it is rebuilt on the next request.

## Notes

Market data is provided by Yahoo Finance through `yfinance` and may be delayed or incomplete. This project is for educational purposes and is not financial advice.

AI tools were used as an aid during development. All code was reviewed by the author, who takes full responsibility for the final result.

## License

MIT. See [LICENSE](LICENSE).
