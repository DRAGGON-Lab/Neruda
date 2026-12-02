# DRAGGON Lab design v0.1 provenance

Source revision [LaTexProjects 906a18074080635271b87cb29a063498ea75b3b0](https://github.com/Gonza10V/LaTexProjects/tree/906a18074080635271b87cb29a063498ea75b3b0).
The source bytes reproduced the Git blob IDs in the
[extraction inventory](../upstream/LaTexProjects.md). SHA-256 values were
computed over those bytes. The [upstream MIT notice](../tex/LICENSE.LaTexProjects)
is preserved verbatim for the palette and theme adaptation.

| Upstream path and SHA-256 | Notice and clearance | Neruda adaptation |
| --- | --- | --- |
| [tex/draggonlab.sty](https://github.com/Gonza10V/LaTexProjects/blob/906a18074080635271b87cb29a063498ea75b3b0/tex/draggonlab.sty) · `1150f1eaa63ddc77f0eab2e7f2cbf6018475c42389cd3280bbe345eda9318481` | MIT, copyright 2026 DRAGGON Lab contributors. The issue #16 design scope authorizes the eight palette values and the lab name in plain text for the preview. | Extracted only the eight token declarations into the shared package. The existing Neruda style still selects the pinned fonts and semantic macros for the preview. The legacy alias `DRAGGONCyan` has no Neruda consumer and is omitted. |
| [tex/beamerthemeDRAGGON.sty](https://github.com/Gonza10V/LaTexProjects/blob/906a18074080635271b87cb29a063498ea75b3b0/tex/beamerthemeDRAGGON.sty) · `095ede03946104fadc1137a875c8ac4c31ff6b30c3e2c5e2300dcfdd66c4dc59` | Same MIT notice. The issue #16 design scope authorizes the theme treatment for preview and PI review. | Adapted the 8 mm margin, deep-violet identity, two-colour rule, block roles and footer. The approved preview used deep violet for its normal headers. The approved preview used ink on orange for example headers. The light handout has white page and block-body backgrounds. |
| [LICENSE](https://github.com/Gonza10V/LaTexProjects/blob/906a18074080635271b87cb29a063498ea75b3b0/LICENSE) · `b72b7a03551e378bc3e45a1e4801ab8baa8ea2d8c715789307451af5fa04f0b8` | MIT, copyright 2026 DRAGGON Lab contributors. Applies to the upstream-owned style material used here. | Preserved alongside the shared palette separately from the Neruda license. |

The preview article text, plot, and Beamer frame content are original Neruda
material. The circuit equation follows the cited OpenStax explanation.
Lab identity uses the existing Neruda plain-text name. Logos, publisher
material, research and teaching sources, and the legacy placeholder links are
outside this clearance. The maintainer’s approved Epic #3 plan records PI approval of the exact
four-page preview at `0285be965e24bb89b6edac661d22ab5d64bf157f` and its
palette, theme and lab-name use. The integration promotes those treatments
to the shared article and Beamer packages. Both standalone bundles include
the palette and the verbatim `LICENSE.LaTexProjects` notice.

The N1.3b acceptance work adds an original [TikZ discharge loop](../templates/common/src/figures/rc-schematic.tex)
and [notation fixture](../examples/notation/README.md). The plot and table
rows share the existing synthetic model and are recorded together by the
figure receipt. The [writing guide](../templates/common/docs/writing-guide.md)
uses an original abstract based on that example and links the publisher
guidance used as editorial references.

The authoring refinements use the LaTexProjects cover as a visual reference
for the violet and green left accents and the narrow orange right accent.
The screen cover draws them with native TeX rules. The 16:9 white handout
keeps its short horizontal rule. The same `beamerthemeDRAGGON.sty`
digest shown above was verified at the supplied local checkout
`2170ec3fd83026934ea9be414040567e71fdabee`.

The capacitor article's mental model and explicit prediction check follow
the structure described in the [LaTexProjects authoring guide](https://github.com/Gonza10V/LaTexProjects/blob/906a18074080635271b87cb29a063498ea75b3b0/docs/authoring-guide.md),
SHA-256 `a827a1b2716b6c5f653f1662df5863341271d3777416f08aecc48c6a13c3cf06`.
The wording, equations and worked RC comparison in the article are Neruda
material.
