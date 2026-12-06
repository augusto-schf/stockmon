# import from my stuff
from stockmon import watchlist
from stockmon.config import APP_DIR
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

from stockmon.commands.alert import alert_app
app.add_typer(alert_app, name="alert")

import sys
if sys.argv[1:2] == ["--help"]:
    from stockmon.banner import render_banner
    banner = render_banner()
    if banner is not None:
        console.print(banner, end="")

import shutil
from datetime import datetime

def format_updated (fetched_at : str) -> str:
    """convert the cache timestamp (UTC) to local time"""
    return datetime.fromisoformat(fetched_at).astimezone().strftime("%d/%m %H:%M")

# test command
@app.command(name="hello", hidden=True)
def hello() -> None:
    rprint("Hello, World!")

@app.command(name="reset")
def reset() -> None:
    """delete all stockmon user data (watchlist and cache)"""
    answer = console.input("Are you sure? [green]Y[/green]/[red]N[/red] ")
    if answer.strip().lower() not in ("y", "yes"):
        rprint("Cancelled")
        return

    shutil.rmtree(APP_DIR, ignore_errors=True)
    rprint(f"[red]Deleted {APP_DIR}[/red]")

@app.command(name="track")
@app.command(name="add", hidden=True)
def track(tickers : list[str]) -> None:
    """add stocks to the track list"""
    tickers = [watchlist.normalize_ticker(t) for t in tickers]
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
    tickers = [watchlist.normalize_ticker(t) for t in tickers]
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
    table.add_column("updated")

    tickers = [watchlist.normalize_ticker(t) for t in watchlist.load()]
    if not tickers:
        rprint("Watchlist is empty")
        return

    data = provider.get_quotes(tickers)

    for t in tickers:
        if t not in data.index:
            table.add_row(t.removesuffix(".SA"), "-", "-", "-", "-", "-")
            continue

        row = data.loc[t]
        pct = row["change_pct"]
        color = "green" if pct > 0 else "red" if pct < 0 else "white"
        table.add_row(
            t.removesuffix(".SA"),
            f"{row['price']:.2f}",
            str(row["quote_date"])[:10],
            f"[{color}]{row['change']:+.2f}[/{color}]",
            f"[{color}]{pct:+.2f}%[/{color}]",
            format_updated(row["fetched_at"]),
        )

    console.print(table)

@app.command(name="info")
def info (tickers : list[str]) -> None:
    tickers = [watchlist.normalize_ticker(t) for t in tickers]
    data = provider.get_quotes(tickers)

    if data.empty:
        rprint("[yellow]Nenhuma cotação encontrada.[/yellow]")
        raise typer.Exit(1)

    table = Table(box=box.SIMPLE, header_style="dim")
    for col in ["ticker", "price", "change", "high", "low", "vol", "date", "updated"]:
        table.add_column(col)

    for ticker, row in data.iterrows():
        pct = row["change_pct"]
        color = "green" if pct > 0 else "red" if pct < 0 else "white"
        table.add_row(
            ticker.removesuffix(".SA"),
            f"{row['price']:.2f}",
            f"[{color}]{pct:+.2f}%[/{color}]",
            f"{row['high']:.2f}",
            f"{row['low']:.2f}",
            f"{int(row['volume']):,}",
            str(row["quote_date"])[:10],
            format_updated(row["fetched_at"]),
        )

    console.print(table)

    missing = set(tickers) - set(data.index)
    if missing:
        rprint(f"[yellow]Não encontrado: {', '.join(sorted(missing))}[/yellow]")
