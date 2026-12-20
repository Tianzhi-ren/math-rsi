# Explicit Constructions and Augmentations for the Degree–Diameter Problem

**SII Math RSI team** · Manuscript revised 15 December 2026 · MathRSI report edition, 20 December 2026

[Read the paper](main.pdf) · [LaTeX source](main.tex) · [Later constructions](../followup/README.md)

The cover illustrates three ways of building large graphs under degree and distance constraints. The paper uses finite-field maps to control paths, redirects edges when copying neighborhoods in generalized quadrangles, and repairs paths after vertex insertions. Page 2 gives representative graph orders and the dated comparisons for the twelve later constructions described in Appendix F. Appendix D reports the 44 parameter pairs in the 17 November catalog.

For the earlier constructions see the [graph sources](../reproduce/README.md) and [diameter-five archive](../../../plugins/degree-diameter/archive/dd-latest-two-parameters-20261116/README.txt). The original catalog, verification notes and later results refer to different snapshots. A dated gain records a historical comparison.

## Build

The paper uses the MathRSI v2.0 report template. With TeX Live (including the New TX fonts), BibTeX and latexmk, run the following from this directory.

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
```

The cover diagram is included as a vector PDF. After editing its [TikZ source](figures/construction_map.tex), regenerate it before rebuilding the paper.

```sh
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=figures figures/construction_map.tex
```
