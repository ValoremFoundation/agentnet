"""Validate the roadmap and exercise the offline MCP client and server."""
from pathlib import Path
from collections import Counter
import json
import re
import subprocess
import sys

root = Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("Run without Python optimization")
rows = json.loads((root / "catalog/operations.json").read_text(encoding="utf-8"))["operations"]
assert len({x["id"] for x in rows}) == len(rows) == 298
assert Counter(x["tier"] for x in rows) == {1:70, 2:192, 3:36}
assert Counter(x["status"] for x in rows) == {"Planned":293, "Local tests":2, "Request only":3}
assert all(x["live"] is False and x["payable"] is False for x in rows)
offers = json.loads((root / "pilots/offers.json").read_text(encoding="utf-8"))
assert {x["id"] for x in offers["offers"]} == {x["id"] for x in rows if x["status"] == "Request only"}
for tier in (1,2,3):
    page = (root / f"catalog/tier-{tier}.md").read_text(encoding="utf-8")
    for x in rows:
        if x["tier"] == tier:
            assert page.count(f"`{x['id']}` | {x['status']} | {x['role']}") == 1
for page in root.rglob("*.md"):
    for url in re.findall(r'\]\(([^)]+)\)', page.read_text(encoding="utf-8")):
        if url.startswith("https://"):
            continue
        path, _, anchor = url.partition("#")
        dest = page.parent / path if path else page
        assert dest.is_file(), url
        if anchor:
            assert anchor in [h.lower().replace(" ", "-") for h in re.findall(r"^## (.+)$",dest.read_text(encoding="utf-8"),re.M)], url
for script in ("pilots/check.py", "demo.py"):
    subprocess.run([sys.executable, str(root/script)], check=True, timeout=15)
print("PASS | 298 unique operations | catalog and local links verified")
