# import from my stuff
from stockmon import watchlist
from stockmon.providers import get_provider
provider = get_provider()

# import rich and typer stuff
from rich import print as rprint
from rich import box
from rich.console import Console
from rich.table import Table
console = Console()

import typer
app = typer.Typer(help="A CLI tool to track and analyse stock market data")

# test command
@app.command(name="hello", hidden=True)
def hello() -> None:
    rprint("Hello, World!")

@app.command(name="track")
@app.command(name="add", hidden=True)
def track(tickers : list[str]) -> None:
    """add stocks to the track list"""
    tickers = list(map(str.upper, tickers))
    added = watchlist.add(tickers)
    if not added:
        rprint("Nothing new to add")
    else:
        not_added = list(set(tickers) - set(added))
        rprint(f"[green]{"[/green], [green]".join(added)}[/green] (added)")
        if not_added:
            rprint(f"[yellow]{"[/yellow], [yellow]".join(not_added)}[/yellow] (already tracked)")

@app.command(name="untrack")
@app.command(name="remove", hidden=True)
def untrack(tickers : list[str]) -> None:
    """remove stocks from track list"""
    tickers = list(map(lambda t : t.upper(), tickers))
    removed = watchlist.remove(tickers)
    if not removed:
        rprint("Nothing to remove")
    else:
        not_removed = list(set(tickers) - set(removed))
        rprint(f"[red]{"[/red], [red]".join(removed)}[/red] (removed)")
        if not_removed:
            rprint(f"[yellow]{"[/yellow], [yellow]".join(not_removed)}[/yellow] (already out)")

@app.command(name="list")
def list_() -> None:
    """list all tracked stocks"""
    table = Table(box=box.SIMPLE, header_style="dim")

    table.add_column("ticker")
    table.add_column("last_price")
    table.add_column("last_date")
    table.add_column("last_change")
    table.add_column("last_percent")

    tickers = watchlist.load()
    for t in tickers:
        table.add_row(t)

    console.print(table)

@app.command(name="info")
def info (ticker : str) -> None:
    data = provider.get_quote(ticker)
    table = Table(box=box.SIMPLE, header_style="dim")
    
    table.add_column("ticker")
    table.add_column("price")
    table.add_column("high")
    table.add_column("low")
    table.add_column("vol")
    table.add_column("mcap")
    table.add_column("52w hi")
    table.add_column("52w lo")
    table.add_column("1y %")
    table.add_column("ma50")

    price = data["lastPrice"]

    def vs_price(value: float) -> str:
        """Verde se maior que o preço atual, vermelho se menor."""
        if value > price:
            return f"[green]{value:.2f}[/green]"
        if value < price:
            return f"[red]{value:.2f}[/red]"
        return f"{value:.2f}"

    change = data["yearChange"]
    color = "green" if change > 0 else "red" if change < 0 else "white"

    table.add_row(
        ticker.upper(),
        f"{price:.2f}",
        vs_price(data["dayHigh"]),
        vs_price(data["dayLow"]),
        str(data["lastVolume"]),
        str(data["marketCap"]),
        vs_price(data["yearHigh"]),
        vs_price(data["yearLow"]),
        f"[{color}]{change:+.1%}[/{color}]",
        vs_price(data["fiftyDayAverage"]),
    )

    console.print(table)