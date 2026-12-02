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
stockmon list                # show the watchlist
stockmon info PETR4          # current quote
stockmon --help
```

## Notes

Market data is provided by Yahoo Finance through `yfinance` and may be delayed or incomplete. This project is for educational purposes and is not financial advice.

AI tools were used as an aid during development. All code was reviewed by the author, who takes full responsibility for the final result.

## License

MIT. See [LICENSE](LICENSE).
