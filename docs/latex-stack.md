# Candidate daily LaTeX stack

MacTeX / TeX Live → LuaLaTeX + latexmk → matched Biber/biblatex → PDF and logs.
Native candidate: LuaHBTeX 1.24.0, latexmk 4.88, Biber 2.21, biblatex 3.21.
See [ADR-003](decisions/ADR-003.md) and [provisioning](mactex-provisioning.md).
The [N1.2a acceptance](https://github.com/DRAGGON-Lab/Neruda/issues/2) covers
this provisioned Apple Silicon configuration.

## Daily command

On the provisioned lab Mac, start from the Neruda repository root. Check for
`arm64` and Python 3.9 or later, then run the integrity preflight:

```sh
uname -m
python3 --version
export NERUDA_TEX_ROOT=/usr/local/texlive/2026
export NERUDA_BIBER="$PWD/.tools/texlive-provisioning-20261127/arm64/biber"
python3 scripts/latex.py preflight --lock tools/texlive-lock.json
```

For a fresh checkout beside the lab's `Neruda_artifacts` directory, the verified
copy is at `../Neruda_artifacts/texlive-2026-native-20261127/biber-arm64`. Export
its absolute path as follows, then run the same preflight:

```sh
export NERUDA_BIBER="$PWD/../Neruda_artifacts/texlive-2026-native-20261127/biber-arm64"
```

The preflight exits 0 with `integrity_verified` after checking architecture,
locked file bytes and executable permissions. It exits 2 with a diagnostic on
missing or mismatched dependencies. If the dependency is absent, consult the
[approved provisioning record](mactex-provisioning.md) with the maintainer.

After preflight succeeds, run the fixture build you need:

```sh
python3 scripts/latex.py build --project experiments/n1_2/article --entry src/main.tex --lock tools/texlive-lock.json
python3 scripts/latex.py build --project experiments/n1_2/slides --entry src/main.tex --lock tools/texlive-lock.json
python3 scripts/latex.py build --project experiments/n1_2/slides --entry src/handout.tex --lock tools/texlive-lock.json
```

The commands print the build receipt path. Explicit `--tex-root` and `--biber`
override the respective environment selections. All selected binaries
must match the lock; there is no installation, repair or alternative-engine fallback.
The separate native Biber slice is required on this host; the installed universal
loader fails on its unsupported lipo operation. The MacTeX installer has verified
publisher provenance. The locally derived slice has an invalid code signature
and is selected by its separately pinned SHA-256. See the provisioning record
for the source and derived identities.

## Figures and output checks

The article and slides generate their synthetic RC discharge plot and sample
rows before compilation. From a newly scaffolded project:

```sh
python3 figures/source/build.py
python3 scripts/latex.py build --project . --lock tools/texlive-lock.json \
  --figure-receipt src/figures/generated/rc-discharge.receipt.json
```

Pass one `--figure-receipt PATH` per generated figure the entry uses. The
receipt's generator, data and output paths are project-relative. The build
verifies their hashes and checks the TeX recorder for the corresponding
file. Every consumed input in `src/figures/generated/` requires a receipt.
Projects without generated figures use the existing build command.

Every build creates a fresh project-local `build/<unique-id>`. Its version 2
receipt binds the retained artifacts and dependency records from every TeX
and Biber pass. It includes pinned tool identities, verified figures, PDF
metadata, and the scaffold origin manifest's hash when present. Each reported
input is identified as a project file, a pinned distribution resource, a
run-local intermediate, or a declared external file. The driver compares
consumed source hashes and file identities with a pre-build snapshot.
The audit covers compiler records. Custom Lua file I/O and executable runtime
reads require separate OS-level controls. Font discovery uses the pinned
TeX Live tree.

For local inputs outside the project or distribution, pass
`build --external-inputs PATH`. The UTF-8 JSON file contains an array of
`{"id": "...", "path": "...", "sha256": "..."}` objects. Use a unique ID, an
absolute local file path, and the expected SHA-256. A consumed external path
without a matching declaration fails the build. Biber accepts local
bibliography files. Keep external declarations and raw dependency logs in
authorized storage and sanitize them before sharing.

For an intentionally bibliography-free entry, remove its bibliography setup
and citations. Pass `--bibliography none` to `preflight` and `build`.
The driver disables bibliography execution and Biber-specific dependency
checks. The default `biber` mode still requires Biber and its artifacts.
The shipped article and slides use the default.

Run `check --project . --entry src/main.tex --lock tools/texlive-lock.json
--output PATH` against an original run directory. It verifies the artifact
hashes, PDF metadata and logs using the receipt's bibliography mode.
Version 1 and unversioned successful receipts retain their original checks.
Compare input identities, page counts and rendered pages across repeats.
Timestamps and paths describe individual runs, and PDF bytes can vary.

A new scaffold includes `scaffold-origin.json` with its profile, template Git
revision and dirty flag when available, and hashes of the initial bundle
bytes. The bundle digest identifies source exports without Git. Keep the
manifest as an origin record after editing the project.

Exit 0 means mechanical checks passed. Exit 1 means compilation, output or
receipt verification failed. Exit 2 means invalid inputs, unavailable pinned
dependencies or a refused cache. On a compilation failure the driver retains
available logs and includes the matching diagnostics in its output and
receipt. Visual review and independent acceptance follow mechanical checks.

## Cache and offline experiments

```sh
python3 scripts/latex.py seal-cache --output PATH_TO_SUCCESSFUL_RUN --lock tools/texlive-lock.json
python3 scripts/latex.py build --project experiments/n1_2/article --entry src/main.tex --lock tools/texlive-lock.json --cache-from PATH_TO_SEALED_RUN
python3 experiments/n1_2/texlive_matrix.py --root NEW_EXPERIMENT_DIRECTORY --tex-root "$NERUDA_TEX_ROOT" --biber "$NERUDA_BIBER" --lock tools/texlive-lock.json
```

A seal is an explicit, non-overwriting snapshot of a successful run's cache and raw
receipt. Reuse verifies the lock, receipt digest, source identity and current cache
inventory before copying only compiler/font caches into the new run. It never
repairs the baseline. Warm runs have fresh auxiliary/output directories, so actual
compilation is exercised. Cache seals are integrity checks, not cryptographic trust
or human compatibility approval. They authorize only reuse of a chosen known run.

Cold means empty writable caches with the distribution already installed. The
matrix tests cold, warm, OS-network-denied warm, and OS-network-denied
empty caches for each fixture. It validates a successful HTTPS control and denied
probe first, using `sandbox-exec` with `(deny network*)`. Missing installed resources
are a separate exit-2 negative case. The matrix does not use `--only-cached`.
The Linux adapter creates a new network namespace and restores the unprivileged
runner identity. A successful boundary-ready command is required before accepting
only curl DNS/connect/timeout failure codes as network-denial evidence. Linux
compilation and matching-source signature authentication are blocked at provisioning:
the first Ubuntu run received an HTML access challenge at the signature endpoint.

`TEXMFOUTPUT` is the run directory, permitting private font-cache writes under
TeX Live's existing `openout_any=p`; shell escape remains disabled. Environment
isolation is not a filesystem sandbox. Recorded consumed resources must match
pinned hashes; Lua-generated cache contents are recorded separately.

## Lock and project portability

`tools/texlive-lock.json` is the explicitly provisioned native arm64 candidate,
not a universal cross-platform lock. Its `texlive-local-v1` policy records release,
architecture, versions, media, verification reference, tool paths and resource
SHA-256 hashes. The separately approved Biber override has its own hash and source
identity. The initial inventory includes resources observed while populating fresh
font caches, not just final-pass dependencies. Ordinary builds never regenerate it.
Publisher verification is described in the provisioning record; a reference string
or a version probe alone is not proof of trustworthy bytes.

A standalone project can carry `src/`, this driver under `scripts/`, and its lock
under `tools/`, selecting its installed distribution explicitly. On this Mac the
native Biber slice can be kept locally with its recorded hash. An article snapshot
outside the checkout compiled under OS network denial using that layout. No separate
Neruda checkout, editor or AI runtime was needed. Do not commit dependency binaries.
The [standalone starters](../README.md#start-here) copy this driver and lock
into each new project and document the explicit dependency paths.

## Editors and remaining gates

LaTeX Workshop is recommended in repository-local settings. Supply `NERUDA_TEX_ROOT`
and `NERUDA_BIBER` to the VS Code process; its recipe invokes the same driver and lock.
The extension is recommended, not automatically installed. Automatic builds are off.
No editor preferences outside this workspace are modified.

Texmaker is optional: its [ARM64 release](https://www.xm1math.net/texmaker/download.html)
and [custom-command support](https://www.xm1math.net/texmaker/doc.html) can invoke the
same Python command, using quoted explicit project/entry/root/lock/Biber paths.
Its default pdfLaTeX recipe is inappropriate for these Unicode fixtures. Neither
editor integration has been manually exercised in its GUI yet.

Native build verification runs on a Mac with the pinned installation. CI runs both behavioral
suites on each PR without a provisioned TeX installation. Linux and historical
Tectonic compatibility workflows run on explicit dispatch for deferred N1.2b.
See the [Ubuntu evidence and blockers](texlive-linux-provisioning.md).
