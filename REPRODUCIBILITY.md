# Reproducibility

The symbolic proofs are in the paper; no computation is load-bearing.

## Repository integrity

```bash
python3 scripts/verify_repository.py
```

This checks the required public layout, manuscript hashes, checksum ledger,
deterministic evidence bundle, statement/scope markers, Lean source hygiene,
and absence of common private-path and secret markers.

## Logical-core Lean artifact

With Lean 4.30.0 selected by `formalization/lean-toolchain`:

```bash
cd formalization
lake build
```

This checks only the abstract factorization/fiber-separation layer described in
`formalization/README.md`.

## Paper

From `paper/`, follow `BUILD.md` or run:

```bash
export SOURCE_DATE_EPOCH=1785891600
export FORCE_SOURCE_DATE=1
export TZ=UTC
latexmk -pdf -interaction=nonstopmode -halt-on-error -file-line-error manuscript.tex
```

The validated toolchain produced PDF SHA-256
`a8006bc17aea5c84bb1c1b669270fc28be3a85a0ba214a440ee733aaeb5c6f93`.
Different TeX distributions may produce a byte-different but visually
equivalent PDF; GitHub Actions is the release-candidate clean-build gate.

## Deterministic evidence bundle

```bash
python3 scripts/build_evidence_bundle.py
python3 scripts/freeze_manifest.py
python3 scripts/verify_repository.py
```

No command installs dependencies.
