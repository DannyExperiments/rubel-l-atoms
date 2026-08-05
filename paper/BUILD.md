# Build and validation

The canonical Version 2.1 source uses `amsart`, A4 paper, one-inch margins,
`biblatex`, and the `biber` backend. It requires no shell escape, external
graphics, downloaded fonts, or network access.

## Clean build

Run from this directory with TeX Live, `latexmk`, and `biber` installed:

```sh
export SOURCE_DATE_EPOCH=1785891600
export FORCE_SOURCE_DATE=1
export TZ=UTC
latexmk -C
latexmk -pdf -interaction=nonstopmode -halt-on-error -file-line-error manuscript.tex
```

The frozen originator build used Latexmk 4.86, pdfTeX 1.40.26, and Biber
2.20. It produced the six-page PDF in this directory and reproduced it
byte-for-byte from a fresh extraction.

The repository's `PDF build` workflow deletes the committed PDF before
compilation, rebuilds from the committed TeX and bibliography, and uploads
the fresh PDF as a workflow artifact.

## Canonical hashes

```text
manuscript.tex  d76a606d85f3de1a34990b13ded7587c2e4f72d393c3d442aad958d29578af87
references.bib  aeed239dc9079e6e3b11b8ef004ae7738d42d0dc7f174557d8173619e093bd1c
manuscript.pdf  a8006bc17aea5c84bb1c1b669270fc28be3a85a0ba214a440ee733aaeb5c6f93
```

Different TeX Live, font, `biblatex`, or Biber versions can produce a
semantically identical PDF with a different binary hash.
