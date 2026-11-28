# N1.3b design v0.1 review set

**Status:** candidate for PI approval. Review the exact PDFs and PNGs
identified in [manifest.json](manifest.json). The candidate source is
`087617d63633890584bcb1f81fa8b4107f575914`, based on the accepted N1.4
merge `7757475fffab4fcbb83c773c8f74d7c589704008`. The staged compiler
inputs match the clean source revision byte for byte.

| Page | PDF and rendered pages | Implementation review |
| --- | --- | --- |
| A4 article | [PDF](article/article.pdf) · [Colour](article/page-1-color.png) · [Grayscale](article/page-1-gray.png) | The title, abstract, equation and immediately adjacent definitions fit on one page. Equation and figure references resolve. The curve, dashed guides, marker, axis units and caption remain distinguishable in grayscale. |
| 16:9 title | [PDF, page 1](slides/slides.pdf#page=1) · [Colour](slides/page-1-color.png) · [Grayscale](slides/page-1-gray.png) | White lab name, title and subtitle align with the content margin. Blank author, affiliation and date produce no visible blank fields. The title has no footer or frame number. |
| 16:9 content | [PDF, page 2](slides/slides.pdf#page=2) · [Colour](slides/page-2-color.png) · [Grayscale](slides/page-2-gray.png) | The title wraps to two lines, the violet-to-green transition aligns with the right content edge, all three block headings are legible, and the footer reads 1 / 1. Text labels identify the block roles in grayscale. |
| White handout | [PDF](handout/handout.pdf) · [Colour](handout/page-1-color.png) · [Grayscale](handout/page-1-gray.png) | The page and block bodies are white. The header fills and the hierarchy remain legible. The extracted content and footer match page 2 of the slide PDF. |

## Checks

| Check | Status | Result |
| --- | --- | --- |
| Existing suites, palette and contrast | pass | Ran `python3 -m unittest discover -s tests -p 'test_*.py' -v` and `python3 -m unittest discover -s experiments/n1_2 -p 'test_*.py' -v` at the candidate source revision. All 49 and 45 tests passed. |
| Native dependency preflight and network denial | pass | macOS 27.2.1 build 26B131 on arm64, Python 3.9.6, MacTeX 2026. Both integrity checks passed. The HTTPS control and sandbox startup returned 0. The sandboxed HTTPS probe returned 6. [Preflight 1](run-1.preflight.json) · [Preflight 2](run-2.preflight.json) · [Network status](network-status.txt) · [Denied probe](denied.log) |
| Fresh preview builds and output checks | pass | Ran two builds and checks for each entry in an external path with spaces using the [preview commands](../../../examples/design-preview/README.md). All six builds used LuaHBTeX 1.24.0, latexmk 4.88, bibliography-free mode and disabled shell escape. The driver verified the unchanged lock and audited consumed resources. |
| Final log inspection | pass | No unresolved reference, missing glyph or overfull-box diagnostics in final TeX logs. The EPS conversion package warns that shell escape is disabled. The previews use native PDF drawing through TikZ and require no EPS conversion. |
| Repeat PDF and page comparison | pass | The three repeated PDFs were byte-identical. PDFKit 1537.1.4 and CoreGraphics 2050.1.6 rendered colour in sRGB and grayscale in generic gray gamma 2.2. The A4 raster is 1500 × 2122 px. The slide and handout rasters are 1500 × 844 px. Eight same-environment comparisons found zero changed pixels. [Pixel comparison](pixel-comparison.txt) |
| Scientific spot check by implementer | pass | The resistance-capacitance product is 2 s. The ideal trajectory gives 4 V at time zero and 4/e V ≈ 1.47 V after one time constant. The plot marks that model prediction. [OpenStax RC discharge](https://openstax.org/books/university-physics-volume-2/pages/10-5-rc-circuits) |
| Independent visual/build and scientific/editorial review | not_run | These reviews remain open. The inspection above used all four pages at full raster size in both colour modes. Physical projection and print review were outside this inspection. |
| PI approval | not_run | Approval of the exact render set gates integration into scaffold defaults. |

The initial audit rejected the optional
`texmf-dist/tex/latex/beamer/beamerfontthemeprofessionalfonts.sty`
(SHA-256 `d35cf12f6bd729ed5362262166cc156d7e8e258d6d4b659d8198b38c8c6961bf`).
Beamer's locked core already preserves the font selections when it sees
`unicode-math`, so the candidate uses that behavior. No lock revision or
installation was required. The initial visual pass also caught a title
foreground override, a frame-title spacing token appearing in the text,
a clipped rule and clipped white-handout block headings. Those were
corrected and the resulting pages were rebuilt and inspected again.

The [article](article/), [slides](slides/) and [handout](handout/) directories
retain both receipts, check results, TeX logs and console logs. Exports
replace local paths with tokens and remove trailing log whitespace.
Output hashes in the receipts describe the original run files. The
manifest hashes identify the exported copies. The preview PDFs preserve
the original compiler output bytes.
