# Hypergraph Two-Coloring: Improved Lower Bounds for Property B (MathRSI Report Format)

Ported from `PropertyB_LaTeX_NeurIPS.zip` into the **MathRSI Technical Report Template v2.0** (`mathrsi_report.sty`), with a bespoke Page-1 vector hero figure (`figures/fig1_hero_overview.pdf`), numeric IEEEtran bibliography (`references.bib`), and full compatibility with **Overleaf default (`pdfLaTeX`)** and `XeLaTeX`.

## Compile

- **Overleaf**: Upload `PropertyB_MathRSI_Report.zip` via *New Project -> Upload Project*. Default compiler (`pdfLaTeX`) and `main.tex` work out of the box (`XeLaTeX` is also supported).
- **Local**:
  ```bash
  bash build.sh
  ```
  Output: `paper-propertyb-mathrsi.pdf` (42 pages under `pdfLaTeX`).

## Regenerating the Hero Figure

```bash
python3 tools/make_hero_figure.py
```

Writes `figures/fig1_hero_overview.pdf` (vector PDF, `pdf.fonttype=42`) and a preview PNG.

## Notes

- Author byline in `main.tex` uses `Dimitris Tsaras` (matching the MathRSI ECC report) and `Shuai Li` as corresponding author (`shuaili@hku.hk`, HKU & SII), with equal-contribution asterisks on `Jiaxuan Sun` and `Ruofeng Yang`. Update individual affiliations/emails before posting if needed.
- Local `mathrsi_report.sty` adds opt-in `[globaleq]` and `[cleveref]` options (with `\crefalias` hooks for modern LaTeX kernels) and loads `amssymb` in the non-pdfTeX branch; the original template under `aris4math_v2/` is untouched.
- Mathematical statements, numbers, and verification scopes are preserved verbatim from the source manuscript. The separate computational proof & Lean 4 archive is distributed independently.
