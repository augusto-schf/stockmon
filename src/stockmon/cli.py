import typer
from rich import print as rprint

app = typer.Typer(help="Olá")

@app.command(name="hello")
def hello() -> None:
    rprint("Hello, World!")