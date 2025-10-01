
import subprocess, sys, os

def test_cli_help():
    out = subprocess.run([sys.executable, "-m", "langporter.cli", "--version"], capture_output=True, text=True)
    assert out.returncode == 0
