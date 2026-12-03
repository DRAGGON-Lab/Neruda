# DRAGGON Lab logo

The original [SVG](draggon-logo.svg) is the canonical mark. Use the
[transparent vector PDF](draggon-logo.pdf) for LaTeX. Fresh Neruda article
and slide projects include both files under src/branding for optional use.

From a TeX entry under src/ in a scaffolded project, include the logo with
the graphicx package.

    \includegraphics[width=9mm]{branding/draggon-logo.pdf}

The companion PDF is built ahead of time. The ordinary TeX build needs no
SVG converter or shell escape.

## Provenance

The lab supplied the SVG from public/branding/draggon-logo.svg in the
[DRAGGON Lab website source](https://github.com/DRAGGON-Lab/draggon-lab.github.io/blob/a4533410f11d07a8d3cf3e3ba19607060882ba27/public/branding/draggon-logo.svg).
The logo is reserved DRAGGON Lab branding. Its use follows the lab's
approval and remains subject to its branding terms.

| Asset | SHA-256 |
| --- | --- |
| SVG | 51e7e98ff71ae8bfd193f8efa7b1bfffdff664660e4ce0021a3e4335e0710dae |
| Vector PDF | befc6b242844fa19c0765fdbc5e6f83acdf3e03136c00155d4f7350efd7771e5 |

The checked-in PDF was exported with rsvg-convert 2.63.4 and Cairo 1.18.6.
To reproduce it with those tools, run from this directory.

    SOURCE_DATE_EPOCH=1787946017 rsvg-convert --format=pdf1.4 --width=96 --height=96 --output draggon-logo.pdf draggon-logo.svg
