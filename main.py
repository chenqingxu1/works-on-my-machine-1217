"""Emit the one-line excuse for the Works on My Machine bounty."""

import json
import os
from pathlib import Path

CONFESSION_FINAL = (
    "I wrote 'works on my machine' and stopped, assuming your computer "
    "would hallucinate the missing setup as confidently as I had."
)
ENTRY_TITLE = "Confidently Hallucinated Setup"


def destination_folders():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    primary = Path(configured) if configured else Path("/output")
    return primary, primary / "output"


def place_files(text):
    for folder in destination_folders():
        folder.mkdir(parents=True, exist_ok=True)
        entry_path = folder / "entry.txt"
        entry_path.write_text(text + "\n", encoding="utf-8")
        entry_path.chmod(0o644)
        dossier = {"title": ENTRY_TITLE, "characters": len(text)}
        dossier_path = folder / "dossier.json"
        dossier_path.write_text(json.dumps(dossier) + "\n", encoding="utf-8")
        dossier_path.chmod(0o644)


def main():
    place_files(CONFESSION_FINAL)
    print("DONE")


if __name__ == "__main__":
    main()
