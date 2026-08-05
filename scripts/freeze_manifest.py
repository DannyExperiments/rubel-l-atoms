#!/usr/bin/env python3
"""Freeze the root public manifest and checksum ledger."""

from __future__ import annotations

import hashlib
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
EXCLUDED_NAMES = {"MANIFEST.md", "SHA256SUMS.txt", ".DS_Store"}
EXCLUDED_PARTS = {".git", "__pycache__", ".lake"}


def payload_files() -> list[Path]:
    return sorted(
        path
        for path in ROOT.rglob("*")
        if path.is_file()
        and path.name not in EXCLUDED_NAMES
        and not (EXCLUDED_PARTS & set(path.relative_to(ROOT).parts))
    )


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    files = payload_files()
    rows = [(path.relative_to(ROOT).as_posix(), digest(path), path.stat().st_size) for path in files]

    ledger = "".join(f"{sha}  {name}\n" for name, sha, _ in rows)
    (ROOT / "SHA256SUMS.txt").write_text(ledger, encoding="utf-8")

    manifest = [
        "# Public release manifest",
        "",
        "Generated deterministically by `scripts/freeze_manifest.py`.",
        "The manifest and checksum ledger exclude themselves, build caches, and Git metadata.",
        "",
        "| File | Bytes | SHA-256 |",
        "|---|---:|---|",
    ]
    manifest.extend(f"| `{name}` | {size} | `{sha}` |" for name, sha, size in rows)
    manifest.append("")
    (ROOT / "MANIFEST.md").write_text("\n".join(manifest), encoding="utf-8")
    print(f"froze {len(rows)} payload files")


if __name__ == "__main__":
    main()
