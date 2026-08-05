#!/usr/bin/env python3
"""Build the deterministic, public-safe evidence bundle."""

from __future__ import annotations

import hashlib
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "release" / "EVIDENCE_BUNDLE.zip"
FIXED_TIME = (2026, 8, 5, 0, 0, 0)

MEMBERS = (
    "README.md",
    "STATUS.md",
    "CITATION.cff",
    "AI_DISCLOSURE.md",
    "PROVENANCE.md",
    "CLAIMS_EVIDENCE_MATRIX.md",
    "REPRODUCIBILITY.md",
    "LICENSE_STATUS.md",
    "proof/PROBLEM_AND_PROOF.md",
    "audits/MATHEMATICAL_AUDIT.md",
    "audits/LITERATURE_PRIORITY_AUDIT.md",
    "audits/FINAL_MANUSCRIPT_AUDIT.md",
    "paper/manuscript.tex",
    "paper/manuscript.pdf",
    "paper/references.bib",
    "paper/BUILD.md",
    "paper/BUILD_LOG.txt",
    "paper/PDF_PREFLIGHT.txt",
    "paper/SOURCE_TO_V2_COMPARISON.md",
    "paper/CHANGELOG_FROM_V1.md",
    "formalization/README.md",
    "formalization/FORMALIZATION_FEASIBILITY_REPORT.md",
    "formalization/BUILD_LOG.txt",
    "formalization/lean-toolchain",
    "formalization/lakefile.toml",
    "formalization/lake-manifest.json",
    "formalization/lean/FT2305055LogicalCore.lean",
    "release/RELEASE_NOTES_v1.0.0.md",
)


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def build() -> None:
    missing = [name for name in MEMBERS if not (ROOT / name).is_file()]
    if missing:
        raise SystemExit("missing bundle members: " + ", ".join(missing))

    payloads = {name: (ROOT / name).read_bytes() for name in MEMBERS}
    ledger = "\n".join(
        f"{sha256(payloads[name])}  {name}" for name in sorted(MEMBERS)
    ) + "\n"
    payloads["BUNDLE_SHA256SUMS.txt"] = ledger.encode("utf-8")

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(OUTPUT, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for name in sorted(payloads):
            data = payloads[name]
            info = zipfile.ZipInfo(name, FIXED_TIME)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, data)

    print(f"built {OUTPUT.relative_to(ROOT)}")
    print(f"sha256 {sha256(OUTPUT.read_bytes())}")


if __name__ == "__main__":
    build()
