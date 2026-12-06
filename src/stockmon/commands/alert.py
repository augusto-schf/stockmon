from stockmon import alerts

from rich import print as rprint
from typing import Annotated
import typer
alert_app = typer.Typer(help="Create and check stock alerts.")

@alert_app.command()
def add(
        ticker: Annotated[list[str], typer.Argument(help="Ticker, ex.: PETR4")],
        above: Annotated[float | None, typer.Option(help="Warn when ticker value is above certain value")] = None,
        below: Annotated[float | None, typer.Option(help="Warn when ticker value is under certain value")] = None,
        cross_sma: Annotated[int | None, typer.Option(help="Warn when ticker value cross n days mean")] = None,
    ) -> None:
    """create a new alert"""
    tickers = [alerts.normalize_ticker(t) for t in tickers]
    added = alerts.add(tickers, above, below, cross_sma)
    if not added:
        rprint("Nothing new to add")
    else:
        not_added = list(set(tickers) - set(added))
        rprint(f"[green]{"[/green], [green]".join(added)}[/green] (added)")
        if not_added:
            rprint(f"[yellow]{"[/yellow], [yellow]".join(not_added)}[/yellow] (already tracked)")

@alert_app.command("list")
def list_alerts():
    """Mostra os alertas cadastrados."""
    ...


@alert_app.command()
def remove(
        alert_ids: Annotated[list[int], typer.Argument(help="Id(s) dos alertas a remover")],
    ):
    """remove one or more alerts"""
    tickers = [alerts.normalize_ticker(t) for t in tickers]
    removed = alerts.remove(tickers)
    if not removed:
        rprint("Nothing to remove")
    else:
        not_removed = list(set(tickers) - set(removed))
        rprint(f"[red]{"[/red], [red]".join(removed)}[/red] (removed)")
        if not_removed:
            rprint(f"[yellow]{"[/yellow], [yellow]".join(not_removed)}[/yellow] (already out)")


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