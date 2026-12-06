from stockmon import alerts
from stockmon.cli import console
from stockmon.providers import get_provider
provider = get_provider()

from rich import print as rprint
from rich import box
from rich.console import Console
from rich.table import Table

from typing import Annotated
import typer
alert_app = typer.Typer(help="Create and check stock alerts.")

@alert_app.command()
def add(
        type: Annotated[str, typer.Argument(help="Alert type: above, below, cross_sma or change")],
        value: Annotated[float, typer.Argument(help="Price (above/below), days (cross_sma) or percent (change)")],
        tickers: Annotated[list[str], typer.Argument(help="Ticker, ex.: PETR4 PETR3")],
    ) -> None:
    """create a new alert"""
    type = type.upper()
    if type not in alerts.ALERT_TYPES:
        rprint(f"[red]Invalid type '{type.lower()}'[/red]\nEx.: stockmon alert add [above|below|cross_sma|change] <value> PETR3")
        raise typer.Exit(1)
    if type == "CROSS_SMA":
        if not value.is_integer() or value <= 0:
            rprint("[red]cross_sma needs a positive whole number of days[/red]")
            raise typer.Exit(1)
        value = int(value)

    tickers = [alerts.normalize_ticker(t) for t in tickers]
    added = [a[0] for a in alerts.add(tickers, type, value)]
    if not added:
        rprint("Nothing new to add")
    else:
        not_added = list(set(tickers) - set(added))
        rprint(f"[green]{"[/green], [green]".join(added)}[/green] (added)")
        if not_added:
            rprint(f"[yellow]{"[/yellow], [yellow]".join(not_added)}[/yellow] (already tracked)")

@alert_app.command("list")
def list_alerts():
    """show all registered alerts"""
    table = Table(box=box.SIMPLE, header_style="dim")

    table.add_column("id")
    table.add_column("ticker")
    table.add_column("type")
    table.add_column("value")

    tickers = alerts.load()
    if not tickers:
        rprint("Alert list is empty")
        return

    for i, t in enumerate(tickers):
        table.add_row(str(i), t[0].removesuffix(".SA"), t[1].lower(), f"{["","R$"][t[1] in ["ABOVE","BELOW"]]}{t[2]}{["","d"][t[1] == "CROSS_SMA"]}{["","%"][t[1] == "CHANGE"]}")
    
    console.print(table)


@alert_app.command()
def remove(
        start_id: Annotated[int, typer.Argument(help="Id of the alert to remove (see `stockmon alert list`)")],
        end_id: Annotated[int | None, typer.Argument(help="Optional: last id, to remove a range")] = None,
    ):
    """remove one alert, or a range of alerts"""
    try:
        removed = alerts.remove(start_id, -2 if end_id is None else end_id)
    except IndexError as e:
        rprint(f"[red]{e}[/red]")
        raise typer.Exit(1)

    if not removed:
        rprint("Nothing to remove")
    else:
        for a in removed:
            rprint(f"[red]{a[0].removesuffix('.SA')} {a[1].lower()} {a[2]}[/red] (removed)")


@alert_app.command()
def check():
    """Verifica todos os alertas ativos uma vez."""
    ...


@alert_app.command()
def watch(
    every: Annotated[int, typer.Option("--every", "-e", min=60, help="Intervalo entre verificações, em segundos")] = 60,
    until: Annotated[str | None, typer.Option(help="Horário para parar, ex.: 17:00")] = None,
):
    """Verifica os alertas repetidamente até você apertar Ctrl+C."""
    ...


def _executar_check():
    """Lógica compartilhada por `check` e `watch`."""
    ...