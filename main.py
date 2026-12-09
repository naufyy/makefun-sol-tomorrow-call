#!/usr/bin/env python3
"""SOL one-line price call: writes the entry to /output/entry.txt."""
from pathlib import Path

TEXT = "SOL closes tomorrow at $66.40 as ETF buyers absorb the morning dip and keep bidding through the US open."

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(TEXT, encoding="utf-8")
