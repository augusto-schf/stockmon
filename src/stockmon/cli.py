# import from my stuff
from stockmon import watchlist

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