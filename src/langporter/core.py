
from __future__ import annotations
from typing import Optional, Iterable, Dict, Any
import httpx
from rich import print
from .config import Settings

def _client(api_key: str, base_url: str) -> httpx.Client:
    headers = {"x-api-key": api_key.strip()}
    base = base_url.rstrip("/")
    return httpx.Client(base_url=base, headers=headers, timeout=60)

def test_connections(s: Settings, verbose: bool = False) -> bool:
    try:
        with _client(s.source_api_key, s.source_base_url) as c1:
            r1 = c1.get("/api/info")
            r1.raise_for_status()
        with _client(s.target_api_key, s.target_base_url) as c2:
            r2 = c2.get("/api/info")
            r2.raise_for_status()
        if verbose:
            print(f"[green]Source OK:[/] {s.source_base_url} • [green]Target OK:[/] {s.target_base_url}")
        return True
    except Exception as e:
        print(f"[red]Connection failed:[/] {e}")
        return False

def _export_runs(client: httpx.Client, project: Optional[str], since: Optional[str], until: Optional[str], batch: int) -> Iterable[Dict[str, Any]]:
    # NOTE: This is a placeholder generator. Replace with real export calls per LangSmith API docs.
    # For now, yield a few fake runs to demonstrate flow.
    count = 3
    for i in range(count):
        yield {"id": f"run_{i}", "project": project or "demo", "inputs": {"q": "hello"}, "outputs": {"a": "world"}}

def _import_runs(client: httpx.Client, runs: Iterable[Dict[str, Any]]) -> int:
    # NOTE: Placeholder importer. Replace with real import endpoint calls.
    imported = 0
    for _ in runs:
        imported += 1
        # Example: client.post("/api/runs", json=payload)
    return imported

def migrate_all(s: Settings, project: Optional[str], since: Optional[str], until: Optional[str], dry_run: bool, batch: int) -> int:
    print(f"[cyan]Planning migration[/]: project={project} since={since} until={until} batch={batch} dry_run={dry_run}")
    with _client(s.source_api_key, s.source_base_url) as src, _client(s.target_api_key, s.target_base_url) as dst:
        exported = list(_export_runs(src, project, since, until, batch))
        print(f"[yellow]Export plan:[/] {len(exported)} runs")
        if dry_run:
            print("[blue]Dry-run mode[/]: no writes will happen.")
            return 0
        written = _import_runs(dst, exported)
        print(f"[green]Imported[/]: {written} runs")
        return written
