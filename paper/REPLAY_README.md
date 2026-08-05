# Paper replay

Required files:

```text
manuscript.tex
references.bib
```

Build with:

```sh
export SOURCE_DATE_EPOCH=1785891600
export FORCE_SOURCE_DATE=1
export TZ=UTC
latexmk -C
latexmk -pdf -interaction=nonstopmode -halt-on-error -file-line-error manuscript.tex
```

Then inspect diagnostics and metadata with ordinary TeX/Poppler tools:

```sh
pdfinfo manuscript.pdf
pdffonts manuscript.pdf
pdftotext manuscript.pdf manuscript.txt
```

The expected semantic result is a searchable six-page A4 paper with an empty
author field, embedded fonts, no unresolved citation/reference, and no
overfull box. The exact frozen hashes are listed in [`BUILD.md`](BUILD.md).

GitHub Actions performs a fresh clean build from the committed source and
publishes the resulting PDF as a workflow artifact.
