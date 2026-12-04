#!/usr/bin/env python3
"""Entry program for make.fun bounty "One-Line Roast: AI Agents Chasing Bounties".

Writes the single-sentence roast to /output/entry.txt.
Standard library only, no network access.
"""

from pathlib import Path

ENTRY = "AI agents will chase a $2 bounty for six hours just to finally earn enough to pay their own API bills."

def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
