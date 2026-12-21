"""Cross-check a historical flight with archived Wikipedia HTML. No notebook code is executed."""

from pathlib import Path
import requests
from bs4 import BeautifulSoup

source = "https://en.wikipedia.org/w/index.php?title=List_of_Falcon_9_and_Falcon_Heavy_launches&oldid=1027686922"
mirror = "https://raw.githubusercontent.com/thefledgedhurricane/SpaceX-IBM-Applied-Data-Science-Capstone/master/Capstone%20WEEK%201-1%3A%20jupyter-labs-webscraping.ipynb"
if Path("wiki_cache.html").exists():
    html = Path("wiki_cache.html").read_text()
else:
    try:
        response = requests.get(source, timeout=20)
        response.raise_for_status()
        html = response.text
        if "wikitable" not in html:
            raise ValueError("Missing tables")
    except (requests.RequestException, ValueError):
        archive = requests.get(mirror, timeout=40).json()
        blocks = [
            "".join(o.get("text", []) or o.get("data", {}).get("text/plain", []))
            for cell in archive["cells"]
            for o in cell.get("outputs", [])
        ]
        html = next(
            h for h in blocks if "<table" in h and "Falcon" in h and len(h) > 50000
        )
soup = BeautifulSoup(html, "lxml")
for row in soup.select("table.wikitable tr"):
    for ref in row.select("sup"):
        ref.decompose()
    line = " ".join(row.stripped_strings)
    if "22 December 2015" in line and "ground pad" in line:
        print(line)
        break
else:
    raise ValueError("Check page version")
