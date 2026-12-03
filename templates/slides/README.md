# Neruda presentation starter

The talk and white handout share a synthetic capacitor-discharge example.
Edit `src/metadata.tex`, the files in `src/frames/` and
`src/bib/references.bib`. The handout combines the overlay steps. Set both
slide margins with `\usetheme[margin=10mm]{Neruda}` in `src/presentation.tex`.

See the [writing guide](docs/writing-guide.md), [notation catalogue](docs/notation.md)
and [review instructions](docs/review.md).

Use the [DRAGGON Lab branding assets](src/branding/README.md) when the document needs the lab logo.

## Text box colors

- Use `block` (purple) for the main point, definition, or result.
- Use `exampleblock` (green) for an example or supporting detail.
- Reserve `alertblock` (orange) for a key highlight or an important caveat.

The shared theme supplies the exact approved header colors from [the project palette](src/neruda-palette.sty). Use the block environments directly. Palette changes and local overrides require maintainer approval.

Give every block a descriptive heading so its purpose is clear in a grayscale
handout.

## Section dividers

Start each main section with `\section{Section title}` in `src/presentation.tex`.
The starter adds an unnumbered divider with that title, the theme’s violet
and green rule, and a green stripe at the right edge. Handout dividers use a
white background.

To enable the same dividers in an existing deck that uses the Neruda theme,
add this line to its preamble.

    \AtBeginSection[]{\nerudasectionframe}

## Optional logo on opening, divider, and closing slides

Set the identity logo template in the preamble to place the supplied mark
on frames made by `\nerudatitleframe` and `\nerudasectionframe`.

    \setbeamertemplate{neruda identity logo}{%
      \includegraphics[width=9mm]{branding/draggon-logo.pdf}%
    }

The theme insets the logo 5 mm from the bottom and the inside edge of the
right stripe. The same inset applies from the page edges in handouts.

## Build on the provisioned Apple Silicon Mac

Use Python 3.9 or later. From this project's root, set both dependency paths
to the provisioned locations on your machine. The second example path is the
lab's durable copy of the pinned native Biber executable.

```sh
uname -m
python3 --version
export NERUDA_TEX_ROOT=/usr/local/texlive/2026
export NERUDA_BIBER="/absolute/path/to/Neruda_artifacts/texlive-2026-native-20261127/biber-arm64"
python3 scripts/latex.py preflight --lock tools/texlive-lock.json
```

If preflight reports a missing TeX Live tree, set `NERUDA_TEX_ROOT` to the
provisioned release root. If it reports a missing or mismatched Biber, set
`NERUDA_BIBER` to the approved executable for this lock and architecture.
For a hash mismatch, compare the selected paths with your lab's provisioning
record and ask the maintainer to verify the installation before rebuilding.

Continue after preflight reports `integrity_verified`. Generate the
vector plot and sample table from the versioned circuit parameters. The command returns the
project-relative path of its figure receipt.

```sh
figure=$(python3 figures/source/build.py)
```

```sh
slides=$(python3 scripts/latex.py build --project . --entry src/main.tex --lock tools/texlive-lock.json \
  --figure-receipt "$figure") &&
python3 scripts/latex.py check --project . --entry src/main.tex --lock tools/texlive-lock.json \
  --output "$(dirname "${slides#Build receipt: }")"

handout=$(python3 scripts/latex.py build --project . --entry src/handout.tex --lock tools/texlive-lock.json \
  --figure-receipt "$figure") &&
python3 scripts/latex.py check --project . --entry src/handout.tex --lock tools/texlive-lock.json \
  --output "$(dirname "${handout#Build receipt: }")"
```

Regenerate the figure after changing the generator or its parameters in
`figures/source/`. To remove the example, replace the example sections or
frames, remove the example figure inputs and omit the figure receipt
argument.

Each run directory under `build/` contains its PDF, TeX and Biber logs,
and `receipt.json`. The output check verifies the retained artifacts
against the receipt. Read the logs and inspect every PDF page. The driver
uses isolated build caches and disables shell escape.

Original material uses the [Neruda MIT license](LICENSE). The adopted
palette and theme treatments carry the [LaTexProjects MIT notice](LICENSE.LaTexProjects).

`scaffold-origin.json` records the initial template and infrastructure bytes.
Keep it as a record of the initial scaffold when editing sources.

To build an entry without a bibliography, remove its `biblatex` setup,
bibliography commands and citations. Pass `--bibliography none` to preflight
and build. The check command reads the mode from the run receipt.
