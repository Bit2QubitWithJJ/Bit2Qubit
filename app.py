"""Bit2Qubit. Add one exercises/dayNN.py per published lesson."""
from pathlib import Path
import re
import streamlit as st

st.set_page_config(page_title="Inside TLS · Bit2Qubit", page_icon="🌐", layout="centered")
titles = {1: "The browser journey", 2: "The journey of a packet", 3: "HTTP and HTTPS"}
pages = []
base = Path(__file__).resolve().parent
for path in sorted((base / "exercises").glob("day*.py")):
    if not re.fullmatch(r"day[0-9]{2}", path.stem):
        continue
    day = int(path.stem[-2:])
    if day == 0:
        continue
    pages.append(st.Page(
        path.relative_to(base).as_posix(),
        title=f"Day {day:02} · {titles.get(day, 'Exercise')}",
        url_path=f"day-{day:02}", default=day == 1
    ))
st.navigation(pages).run()
