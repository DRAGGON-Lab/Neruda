# DRAGGON Lab logo

The [SVG](draggon-logo.svg) is the canonical mark. Use the
[transparent vector PDF](draggon-logo.pdf) for LaTeX. Fresh Neruda article
and slide projects include both files under src/branding for optional use.

From a TeX entry under src/ in a scaffolded project, include the logo with
the graphicx package.

    \includegraphics[width=9mm]{branding/draggon-logo.pdf}

The companion PDF is built ahead of time. The ordinary TeX build needs no
SVG converter or shell escape.

## Provenance

The original SVG came from public/branding/draggon-logo.svg in the
[DRAGGON Lab website source](https://github.com/DRAGGON-Lab/draggon-lab.github.io/blob/a4533410f11d07a8d3cf3e3ba19607060882ba27/public/branding/draggon-logo.svg).
On 5 December 2026 the lab supplied the revised SVG to correct the cut at
the bottom of the mark. The bundled SVG preserves the supplied bytes.
The logo is reserved DRAGGON Lab branding. Its use follows the lab's
approval and remains subject to its branding terms.

| Asset | SHA-256 |
| --- | --- |
| SVG | b3cacceadcf0b58cadf74fa8eb8fed155242406b4055d22caf787c6eed75469d |
| Vector PDF | f0d02da8fe17272ec835bef66a80bb15468cbfc7e77a2a70418fd904e90de106 |

The checked-in PDF was exported with rsvg-convert 2.63.4 and Cairo 1.18.6.
To reproduce it with those tools, run from this directory.

    SOURCE_DATE_EPOCH=1787946017 rsvg-convert --format=pdf1.4 --width=96 --height=96 --output draggon-logo.pdf draggon-logo.svg
