# DRAGGON Lab scientific authoring design v0.1

Candidate for PI approval under [N1.3b](https://github.com/DRAGGON-Lab/Neruda/issues/16).
The accepted implementation base is N1.4 merge
`7757475fffab4fcbb83c773c8f74d7c589704008`. The preview sources live under
[examples/design-preview](../examples/design-preview/), with the canonical
[TeX palette](../tex/neruda-palette.sty) and
[component provenance](n1-3b-design-provenance.md).

## Tokens and roles

| Token | sRGB hex | Role |
| --- | --- | --- |
| `DRAGGONPaper` | `#F8FAFC` | Article and slide canvas |
| `DRAGGONInk` | `#201D30` | Body text, mathematics, axes and labels |
| `DRAGGONMuted` | `#554987` | Secondary text, article lab name and slide footer |
| `DRAGGONViolet` | `#995CD0` | Structural rules and light block-body tint |
| `DRAGGONDeepViolet` | `#554987` | Dark title and divider canvas, normal block header, article links and primary plot stroke |
| `DRAGGONBullet` | `#5549B7` | Ordinary list markers |
| `DRAGGONGreen` | `#8EDF5F` | Rule ending and alert header fill |
| `DRAGGONOrange` | `#EC7744` | Example header fill |

`DRAGGONMuted` and `DRAGGONDeepViolet` share a value and carry distinct roles.
White is the handout canvas and the foreground on dark titles and normal
block headers. Use ink on green or orange fills. Reserve base violet for
structural marks and tints. Its contrast on paper is 4.18:1.

The design targets 4.5:1 for normal text and 3:1 for large text using
sRGB relative luminance and unrounded ratios. The tested title and header
pairing clears both thresholds.
[W3C contrast criterion](https://www.w3.org/WAI/WCAG21/Understanding/contrast-minimum.html)

| Pair | Ratio |
| --- | ---: |
| Ink on paper | 15.68:1 |
| Ink on white | 16.41:1 |
| Muted or deep violet on paper | 7.46:1 |
| Muted on white or white on deep violet | 7.81:1 |
| Bullet on paper | 6.64:1 |
| Bullet on white | 6.95:1 |
| Ink on green | 10.06:1 |
| Ink on orange | 5.70:1 |

Block bodies use ink over light tints on screen and white in print. The
handout retains the header labels and fills. Reserve the dark full-page
treatment for title and divider pages on screen. Give plot series labels
and distinguish them by line patterns and markers for grayscale and
projection. The article's sample axes include units, and its caption
explains the dashed guides and the filled marker.

## Typography and layout

Use the Latin Modern files pinned and selected by
[`neruda.sty`](../tex/neruda.sty). Roman carries article prose, Sans carries
headings and slides, Mono carries code and literal identifiers, and Math
carries notation. Use bold for hierarchy and italic within prose for
emphasis. Keep mathematical variables and upright units visually distinct.

- The A4 article uses an 11 pt body and 28 mm margins. A small lab name and a
  large sans-serif heading lead into the abstract. A thin violet rule
  separates that heading from the abstract. Body paragraphs use a shallow
  gap, and equations are followed immediately by ordered symbol definitions.
- The 16:9 screen title uses white on deep violet and a short violet-to-green
  rule. Its title and subtitle share the left content edge with the slides.
  The plain-text lab name precedes the title.
- Content titles wrap within the text margins. Both margins use 8 mm. The
  frame title and footer share those margins. The violet frame rule spans
  from the left edge to the right content boundary, with green across the
  remaining right margin.
- The footer places the short title, lab name and current/total content-frame
  count along the bottom. A title page uses no content-frame number.
- Normal, alert and example blocks use labels and a consistent hierarchy.
  Give each frame one main claim and leave sufficient space for its heading
  and content. The white handout uses the same 16:9 content source.

## Review and change control

PI approval applies to the exact PDF and rendered-page identities in the
[four-page review record](evidence/n1-3b-design/README.md). The integration
PR carries the approved treatment into new scaffolds, adds the full title
and divider options, and validates the worked example and notation
catalogue. Existing project snapshots own their bundled sources.
