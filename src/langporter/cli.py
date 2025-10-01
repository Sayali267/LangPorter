
from __future__ import annotations
import typer
from rich import print
from .config import Settings
from .core import test_connections, migrate_all
from .version import __version__

app = typer.Typer(help="SmithBridge: LangSmith workspace migrator")

@app.callback()
def main(version: bool = typer.Option(False, "--version", help="Show version and exit")):
    if version:
        print(f"smithbridge-migrator v{__version__}")
        raise typer.Exit()

@app.command(help="Validate credentials/base URLs for source & target.")
def test(verbose: bool = typer.Option(False, "--verbose", "-v", help="Verbose output"),
         config: str | None = typer.Option(None, "--config", "-c", help="Path to smithbridge.toml")):
    s = Settings.load(config_path=config)
    ok = test_connections(s, verbose=verbose)
    raise typer.Exit(code=0 if ok else 1)

@app.command(help="Migrate data from source → target.")
def run(
    project: str | None = typer.Option(None, "--project", help="Limit to a project"),
    since: str | None = typer.Option(None, "--since", help="YYYY-MM-DD"),
    until: str | None = typer.Option(None, "--until", help="YYYY-MM-DD"),
    dry_run: bool = typer.Option(False, "--dry-run", help="Plan only, no writes"),
    batch: int = typer.Option(500, "--batch", help="Batch size"),
    config: str | None = typer.Option(None, "--config", "-c", help="Path to smithbridge.toml"),
):
    s = Settings.load(config_path=config)
    n = migrate_all(s, project=project, since=since, until=until, dry_run=dry_run, batch=batch)
    if not dry_run:
        print(f":sparkles: Done. Imported {n} runs.")
