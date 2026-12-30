"""Search the local roadmap by family, ID, role or status."""
from pathlib import Path
import json
import sys

rows = json.loads((Path(__file__).parent / "catalog/operations.json").read_text(encoding="utf-8"))["operations"]
query = " ".join(sys.argv[1:]).casefold()
for row in rows:
    if query in " ".join(str(v) for v in row.values()).casefold():
        print(f"{row['tier']}  {row['id']:<32} {row['status']:<14} {row['family']}")
