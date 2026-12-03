# Neruda article starter

The starter uses the DRAGGON Lab article layout. Its worked example compares
analytic and numerical predictions for an idealised capacitor discharge.
Create a new paper from a Neruda checkout with
`python3 scripts/scaffold.py article my-paper --parent /path/to/existing/directory`.
Run the commands below from the scaffolded project's root.

The title header uses the supplied [DRAGGON Lab logo](src/branding/README.md).

## Build the worked example

On the provisioned Apple Silicon Mac, use Python 3.9 or later and set both
paths to your pinned dependencies. The example Biber path points to the
lab's durable copy.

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

Continue after preflight reports `integrity_verified`. Generate the vector
plot and sample table from the versioned circuit parameters, then pass the
printed figure receipt path to the build.

```sh
figure=$(python3 figures/source/build.py) &&
receipt=$(python3 scripts/latex.py build --project . --entry src/main.tex --lock tools/texlive-lock.json \
  --figure-receipt "$figure") &&
python3 scripts/latex.py check --project . --entry src/main.tex --lock tools/texlive-lock.json \
  --output "$(dirname "${receipt#Build receipt: }")"
```

Regenerate the plot and its receipt after changing the generator or its
parameters in `figures/source/`.

## Start your paper

Follow these steps in a fresh scaffold or apply them manually to an existing
capacitor-based paper. Keep `scaffold-origin.json` as generated so it records
the initial template and infrastructure bytes.

1. Edit `src/metadata.tex`. Replace the title and fill in the approved author
   names and affiliations. Use the commented format in new scaffolds for
   multiple affiliations. Keep `\date{}` for an undated draft.
2. Remove the capacitor setup from `src/main.tex`. Delete the marked block
   containing the `tikz,booktabs` package line and the inputs for
   `figures/rc-schematic` and `figures/generated/rc-discharge`. In older
   scaffolds, remove `tikz,booktabs` from the package list and delete those
   two inputs. Keep the `neruda-article` package and metadata input.
3. Replace the contents of the abstract, introduction, mathematical model,
   results, reproducibility methods and discussion files in `src/sections/`.
   Remove any unused section's `\input` from `src/main.tex`. Replace sample
   labels, references, citations, equations, tables and figure commands with
   your own as you edit. Define the symbols immediately below each displayed
   equation in a vertical list, in first-appearance order from left to right
   and then top to bottom. Include units, domains and assumptions where
   relevant. [Writing guide](docs/writing-guide.md) · [Notation catalogue](docs/notation.md)
4. Remove the unused capacitor figure sources `src/figures/rc-schematic.tex`,
   `figures/source/build.py` and `figures/source/rc-discharge.json`. If you ran
   the example, also remove its `rc-discharge.tex` and
   `rc-discharge.receipt.json` from `src/figures/generated/`. Add your own
   figure inputs and required packages when ready. Generate outputs explicitly
   before building. Each consumed file under `src/figures/generated/` requires
   its own `--figure-receipt PATH` on the build command. Use the example
   receipt format for your generator, data, runtime and output, with
   project-relative paths and SHA-256 hashes for the files. Regenerate the
   receipt when those inputs or the output change. A draft that uses no
   generated files needs no figure flag.
5. For a cited draft, replace the sample entry in `src/bib/references.bib`
   with verified sources. Match every citation key to its record. Keep the
   `biblatex` package, `\addbibresource` and `\printbibliography` in
   `src/main.tex`. For a draft without citations, clear the sample entry and
   remove those three commands and all citation commands, including `\nocite`.
6. Add applicable, author-approved statements to
   `src/sections/declarations.tex`. Activate a heading when its statement
   is ready. In existing projects, create the file and add
   `\input{sections/declarations}` after the discussion and before any
   bibliography.

## Prepare a draft for review

Use the dependency paths from the worked example. For a cited draft, use
Biber. Append each applicable `--figure-receipt PATH` to the build command.

```sh
python3 scripts/latex.py preflight --lock tools/texlive-lock.json &&
receipt=$(python3 scripts/latex.py build --project . --entry src/main.tex --lock tools/texlive-lock.json) &&
python3 scripts/latex.py check --project . --entry src/main.tex --lock tools/texlive-lock.json \
  --output "$(dirname "${receipt#Build receipt: }")"
```

For an early draft without citations, use `--bibliography none` for preflight
and build. The check reads the bibliography mode from the receipt. Include
figure receipt flags on build if this draft uses generated figures.

```sh
python3 scripts/latex.py preflight --lock tools/texlive-lock.json --bibliography none &&
receipt=$(python3 scripts/latex.py build --project . --entry src/main.tex --lock tools/texlive-lock.json \
  --bibliography none) &&
python3 scripts/latex.py check --project . --entry src/main.tex --lock tools/texlive-lock.json \
  --output "$(dirname "${receipt#Build receipt: }")"
```

In `src/sections/reproducibility.tex`, record the data or source identifiers
and versions, analysis code and parameters supporting central claims. Link
each result to the relevant method and evidence, including any table or
figure. Mark hypotheses, predictions and untested claims explicitly. Report
uncertainty alongside the relevant result and explain what it measures.
State assumptions, limitations and the scope of the conclusions in the
discussion. [Writing guide](docs/writing-guide.md)

Each run under `build/` contains `main.pdf`, the TeX log and `receipt.json`.
Cited runs also include the Biber log. Read the applicable logs, inspect
every PDF page and record the revision, inputs, receipts, page count and
PDF checksum for the reviewer. Get the responsible authors' approval of
the manuscript and declarations. [Review instructions](docs/review.md)

The project builds standalone with its copied driver and pinned dependencies.
The driver uses isolated build caches and disables shell escape. Original
material uses the [Neruda MIT license](LICENSE). The adopted palette and
theme treatments carry the [LaTexProjects MIT notice](LICENSE.LaTexProjects).

### Use Futura for the lab name on macOS

If your Mac provides Futura, uncomment the two Futura commands in
`src/metadata.tex`. They select Futura Medium for “DRAGGON Lab”. Compute
the installed file's SHA-256 with
`shasum -a 256 /System/Library/Fonts/Supplemental/Futura.ttc`. Create
`external-inputs.json` with the array below, replacing `SHA256` with the
reported checksum, and append `--external-inputs external-inputs.json` to
the build command.

```json
[
  {
    "id": "macos-futura",
    "path": "/System/Library/Fonts/Supplemental/Futura.ttc",
    "sha256": "SHA256"
  }
]
```
