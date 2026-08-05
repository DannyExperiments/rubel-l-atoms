#!/usr/bin/env python3
"""Dependency-free public-surface, integrity, and privacy verifier."""

from __future__ import annotations

import hashlib
import io
import re
import sys
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

REQUIRED = {
    "README.md",
    "STATUS.md",
    "CITATION.cff",
    "AI_DISCLOSURE.md",
    "PROVENANCE.md",
    "CLAIMS_EVIDENCE_MATRIX.md",
    "REPRODUCIBILITY.md",
    "MANIFEST.md",
    "SHA256SUMS.txt",
    "proof/PROBLEM_AND_PROOF.md",
    "audits/MATHEMATICAL_AUDIT.md",
    "audits/LITERATURE_PRIORITY_AUDIT.md",
    "audits/FINAL_MANUSCRIPT_AUDIT.md",
    "paper/manuscript.tex",
    "paper/manuscript.pdf",
    "paper/references.bib",
    "formalization/README.md",
    "formalization/lakefile.toml",
    "formalization/lake-manifest.json",
    "formalization/lean-toolchain",
    "formalization/lean/FT2305055LogicalCore.lean",
    "release/RELEASE_NOTES_v1.0.0.md",
    "release/EVIDENCE_BUNDLE.zip",
}

KNOWN_HASHES = {
    "paper/manuscript.tex": "d76a606d85f3de1a34990b13ded7587c2e4f72d393c3d442aad958d29578af87",
    "paper/manuscript.pdf": "a8006bc17aea5c84bb1c1b669270fc28be3a85a0ba214a440ee733aaeb5c6f93",
    "paper/references.bib": "aeed239dc9079e6e3b11b8ef004ae7738d42d0dc7f174557d8173619e093bd1c",
    "formalization/lean/FT2305055LogicalCore.lean": "f2b581a3ef6c38d33a92cfb19aa05ffcb450c4067d456c81426cfadd0cd784ae",
}

TEXT_SUFFIXES = {".md", ".txt", ".tex", ".bib", ".cff", ".lean", ".toml", ".yml", ".yaml", ".py", ".sh"}
IGNORED_PARTS = {".git", ".lake", "__pycache__"}
PRIVATE_MARKERS = (
    "/" + "Users" + "/",
    "/" + "mnt" + "/data",
    "/" + "home" + "/oai",
    "chatgpt.com" + "/c/",
    "codex" + "/attachments",
    "BEGIN " + "PRIVATE KEY",
    "ghp" + "_",
    "github_pat" + "_",
    "sk-proj" + "-",
)


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def fail(message: str) -> None:
    raise AssertionError(message)


def verify_required() -> None:
    missing = sorted(name for name in REQUIRED if not (ROOT / name).is_file())
    if missing:
        fail("missing required files: " + ", ".join(missing))


def verify_known_hashes() -> None:
    for name, expected in KNOWN_HASHES.items():
        actual = sha256((ROOT / name).read_bytes())
        if actual != expected:
            fail(f"canonical hash mismatch for {name}: {actual}")


def parse_checksum_ledger() -> dict[str, str]:
    result: dict[str, str] = {}
    for number, line in enumerate((ROOT / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines(), 1):
        match = re.fullmatch(r"([0-9a-f]{64})  (.+)", line)
        if not match:
            fail(f"malformed checksum line {number}")
        digest, name = match.groups()
        if name in result:
            fail(f"duplicate checksum path: {name}")
        result[name] = digest
    return result


def expected_payload() -> list[str]:
    return sorted(
        path.relative_to(ROOT).as_posix()
        for path in ROOT.rglob("*")
        if path.is_file()
        and path.name not in {"MANIFEST.md", "SHA256SUMS.txt", ".DS_Store"}
        and not (IGNORED_PARTS & set(path.relative_to(ROOT).parts))
    )


def verify_ledger_and_manifest() -> None:
    ledger = parse_checksum_ledger()
    expected = expected_payload()
    if sorted(ledger) != expected:
        fail("checksum ledger paths differ from the public payload")
    for name, expected_hash in ledger.items():
        actual = sha256((ROOT / name).read_bytes())
        if actual != expected_hash:
            fail(f"checksum mismatch for {name}")
    manifest = (ROOT / "MANIFEST.md").read_text(encoding="utf-8")
    for name, digest in ledger.items():
        if f"`{name}`" not in manifest or f"`{digest}`" not in manifest:
            fail(f"manifest omits {name} or its digest")


def verify_bundle() -> None:
    bundle = ROOT / "release" / "EVIDENCE_BUNDLE.zip"
    with zipfile.ZipFile(bundle) as archive:
        names = archive.namelist()
        if names != sorted(names) or len(names) != len(set(names)):
            fail("evidence bundle order or uniqueness failure")
        if "BUNDLE_SHA256SUMS.txt" not in names:
            fail("bundle checksum ledger missing")
        bundled_ledger = archive.read("BUNDLE_SHA256SUMS.txt").decode("utf-8")
        for line in bundled_ledger.splitlines():
            digest, name = line.split("  ", 1)
            if name not in names:
                fail(f"bundle ledger names absent member {name}")
            if sha256(archive.read(name)) != digest:
                fail(f"bundle checksum mismatch for {name}")
        if archive.testzip() is not None:
            fail("evidence bundle CRC failure")


def verify_scope_and_formalization() -> None:
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for marker in (
        "alpha is an L-atom  if and only if  alpha is univalent",
        "negative answer to Hayman--Lingham Problem 2.56",
        "Partial logical core only",
        "Human specialist review | Not obtained",
        "paper/manuscript.pdf",
    ):
        if marker not in readme:
            fail(f"README scope marker missing: {marker}")

    tex = (ROOT / "paper" / "manuscript.tex").read_text(encoding="utf-8")
    if "For an entire scalar function" not in tex:
        fail("V2.1 totalized scalar definition missing")
    if "For a nonconstant entire scalar function" in tex:
        fail("superseded V2 scalar definition remains")

    lean = (ROOT / "formalization" / "lean" / "FT2305055LogicalCore.lean").read_text(encoding="utf-8")
    forbidden = (r"\bsorry\b", r"\badmit\b", r"(?m)^\s*axiom\b", r"(?m)^\s*unsafe\b")
    for pattern in forbidden:
        if re.search(pattern, lean):
            fail(f"forbidden Lean declaration/token: {pattern}")
    if "It is not a formalization of Rubel's theorem" not in lean:
        fail("Lean scope disclaimer missing")


def verify_privacy() -> None:
    violations: list[str] = []
    for path in ROOT.rglob("*"):
        if not path.is_file() or path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        rel = path.relative_to(ROOT)
        if IGNORED_PARTS & set(rel.parts):
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        for marker in PRIVATE_MARKERS:
            if marker in text:
                violations.append(f"{rel.as_posix()}: {marker}")
    if violations:
        fail("private/sensitive markers found:\n" + "\n".join(violations))


def verify_citation() -> None:
    citation = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    if 'name: "DannyExperiments"' not in citation:
        fail("CITATION.cff author mismatch")
    if 'version: 1.0.0' not in citation:
        fail("CITATION.cff version mismatch")


def main() -> int:
    try:
        verify_required()
        verify_known_hashes()
        verify_ledger_and_manifest()
        verify_bundle()
        verify_scope_and_formalization()
        verify_privacy()
        verify_citation()
    except (AssertionError, OSError, UnicodeError, zipfile.BadZipFile, ValueError) as error:
        print(f"VERIFY_PUBLIC_CANDIDATE: FAIL\n{error}", file=sys.stderr)
        return 1
    print("VERIFY_PUBLIC_CANDIDATE: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
