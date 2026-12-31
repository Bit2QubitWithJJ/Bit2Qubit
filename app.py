"""Keep the original Day 1 deployment URL while all lesson code lives in day01."""
from pathlib import Path
from runpy import run_path

run_path(str(Path(__file__).resolve().parent / "day01" / "app.py"), run_name="__main__")
