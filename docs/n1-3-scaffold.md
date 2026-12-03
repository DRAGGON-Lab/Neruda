# N1.3 standalone scaffolding and templates

The [N1.3 contract](https://github.com/DRAGGON-Lab/Neruda/issues/5) follows
[N1.2a acceptance](https://github.com/DRAGGON-Lab/Neruda/issues/2). The two
implementation slices branch from
`8c5b223274f119f493e48b7bc88b9786a3a2c9ac`, the merge of PR #13.
The native verification used a clean checkout at
`732c0a7239be1740d56f2f2b74533cc92022a80d`. The evidence commit adds this
record and the artifacts alongside those sources.

## Provenance

DRAGGON Lab's Neruda project authored the scaffolder, starter documents,
synthetic example and styles for N1.3. These original assets carry the
[repository's MIT license](../LICENSE). The styles use the DRAGGON Lab name
as text. The [LaTexProjects inventory](../upstream/LaTexProjects.md) informed
the project layout, semantic notation and 16:9 presentation and handout.
The implementation uses original source and copies only the existing Neruda
license, driver and native lock plus the explicit starter assets. The [LaTeX
Project documentation](https://www.latex-project.org/help/documentation/)
is cited with its URL and bibliographic metadata.

The [manifest](evidence/n1-3/manifest.json) records per-file SHA-256 hashes
for both bundles, the copied infrastructure and the exported evidence. It
also records the environment, lock and selected Biber identities, and exact
PDF and rendered-page hashes. The target directories are private on creation
and are populated from an allowlist. A failed copy removes its own entries
and reports any path that still needs attention.

## Verification on 28 November 2026

Environment was macOS 27.2.1 (26B131) on arm64 with Python 3.9.6 and the
provisioned MacTeX 2026 tree. LuaHBTeX 1.24.0, latexmk 4.88, Biber 2.21 and
biblatex 3.21 came from the accepted configuration. The two new projects
were created in a fresh parent directory with spaces outside the checkout.

| Check | Status | Evidence |
|---|---|---|
| Behavioral suites | pass | `python3 -m unittest discover -s tests -p 'test_*.py' -v` ran 29 tests. `python3 -m unittest discover -s experiments/n1_2 -p 'test_*.py' -v` ran 45 tests. Scaffold tests cover exact inventories, existing targets, symlinks, traversal, concurrent creation and interrupted copies. |
| Network boundary | pass | HTTPS control and sandbox startup exited 0. The same HTTPS request under `sandbox-exec` exited 6. [Probe results](evidence/n1-3/network-status.txt) |
| Preflight, build and output check | pass | Both copied drivers passed preflight. Fresh runs used empty writable caches. All three builds and output checks exited 0 and all recorded distribution resources and PDF-embedded fonts matched the lock. The LuaLaTeX command used `-no-shell-escape`. |
| References and bibliography | pass | Equation 1 and numeric citation [1] resolve in the PDFs. Biber processed the real documentation entry and wrote its bibliography. Final slide and handout logs record the expected `epstopdf` warning that shell escape is disabled. The examples use no EPS conversions. |
| Page inspection | pass | PDFKit rasterized all ten pages at 1500 px width. The implementation review checked heading alignment, clipping, legibility, the ordered definitions of **y**, **A**, **x**, units, numeric citations and URL rendering. Presentation pages 3 and 4 show the two overlay steps. Handout page 3 retains the complete content, with a white background on all four handout pages. |
| Independent build and visual review | not_run | The PR contains the exact source identity and artifacts for the independent reviewer. Maintainer acceptance follows that review. |

| Output | Pages | Logs and receipt |
|---|---:|---|
| [Article PDF](evidence/n1-3/article/main.pdf) | 1 | [TeX](evidence/n1-3/article/tex.log) · [Biber](evidence/n1-3/article/biber.log) · [Receipt](evidence/n1-3/article/receipt.json) |
| [Presentation PDF](evidence/n1-3/presentation/main.pdf) | 5 | [TeX](evidence/n1-3/presentation/tex.log) · [Biber](evidence/n1-3/presentation/biber.log) · [Receipt](evidence/n1-3/presentation/receipt.json) |
| [Handout PDF](evidence/n1-3/handout/handout.pdf) | 4 | [TeX](evidence/n1-3/handout/tex.log) · [Biber](evidence/n1-3/handout/biber.log) · [Receipt](evidence/n1-3/handout/receipt.json) |

The copied projects sit outside Git, so their driver receipts carry no Git
revision. The manifest ties their source hashes to the clean Neruda revision
used for scaffolding. Exported receipts and logs replace local paths with
tokens and trim trailing whitespace. PDFs retain their original bytes.

## Git provenance review follow-up

The driver now checks that the document directory is the Git worktree root
before recording its revision or dirty state. The regression suites passed
78 tests, including standalone directories, independent repositories with
clean and dirty state, nested projects, and inherited Git overrides.

On the same Apple Silicon host, preflight, all three network-denied builds,
and output checks passed using clean revision
`437caddfac9ea647cb74a1e6ff141815de965bc3`. Both scaffolded projects were
inside a temporary parent Git repository. All three receipts show null
project-level Git fields. The new PDF bytes have different hashes, and all
ten rendered-page hashes match the visually inspected originals. The
[recheck record](evidence/n1-3-git-provenance-recheck.json) contains the
driver, receipt fields and artifact identities.

## Reproduce the native review

From Neruda on the provisioned lab Mac, use the exact build commands below.
The parent should be an existing direct path. The macOS `/tmp` path resolves
through a symlink, so the example uses `/private/tmp`.

```sh
work=$(mktemp -d '/private/tmp/neruda-review.XXXXXX')
mkdir "$work/projects with spaces"
python3 scripts/scaffold.py article model-article --parent "$work/projects with spaces"
python3 scripts/scaffold.py slides model-slides --parent "$work/projects with spaces"

export NERUDA_TEX_ROOT=/usr/local/texlive/2026
export NERUDA_BIBER="$PWD/../Neruda_artifacts/texlive-2026-native-20261127/biber-arm64"
offline() {
  /usr/bin/sandbox-exec -p '(version 1) (allow default) (deny network*)' "$@"
}
probe() {
  "$@" /usr/bin/curl --silent --show-error --max-time 10 --output /dev/null \
    https://www.latex-project.org/help/documentation/
}
probe
offline /usr/bin/true
probe offline
```

The observed exits, in order, were 0, 0, and 6. Continue with both preflights
and all three entry points under that policy.

```sh
verify() (
  cd "$work/projects with spaces/$1" || exit 1
  entry=$2
  offline /usr/bin/python3 scripts/latex.py preflight --lock tools/texlive-lock.json &&
  receipt=$(offline /usr/bin/python3 scripts/latex.py build --project . --entry "$entry" --lock tools/texlive-lock.json) &&
  offline /usr/bin/python3 scripts/latex.py check --project . --entry "$entry" --lock tools/texlive-lock.json \
    --output "$(dirname "${receipt#Build receipt: }")"
)
verify model-article src/main.tex
verify model-slides src/main.tex
verify model-slides src/handout.tex
```

## Research manuscript workflow verification

On 3 December 2026, the Apple Silicon preflight passed on macOS 27.2.1
(26B131) with Python 3.9.6 and the pinned MacTeX 2026 stack. The baseline
used the clean revision `2e6c37eec6de6b9c2e8629a7168ef73d5348ef1c`. The checks
for the updated starter used that revision plus the implementation patch
with SHA-256 `c3f7cb807bd2cae21af54165cf9845cab33a5dedd4cd12ae69e9256f96c82e2a`.
The updated scaffolds recorded the initial bundle digest
`6d2b885baad65629d2402a31d9c043e15d48942d106ddb5f07c15dec5abb7639`.

Both behavioral suites passed (53 repository tests and 45 compatibility
tests). The exact inventory test checks the declarations file and its
initial hash in articles and verifies their absence in slides.

The smoke builds used fresh projects with paths containing spaces. The
updated example used the README's figure generation and build commands.
The synthetic drafts followed the conversion steps and kept their original
`scaffold-origin.json` bytes. The uncited draft used `--bibliography none`
with `NERUDA_BIBER` unset. The cited draft resolved a verified reference to
the installed LaTeX author guide and printed one completed declaration.
Changing only the citation key caused both `build` and `check` to exit 1.

| PDF | Build and check | Pages | SHA-256 |
| --- | --- | ---: | --- |
| Baseline capacitor | Pass | 3 | `7c34a5ea5a88aa562384773e8ad50485d6f694fb70d0be17e8192ee5afc93013` |
| Updated capacitor | Pass | 3 | `6dd44cfcf916d91767d2b415d04625fe9a9cb6a1f7595876eecd1eaa9c61736d` |
| Uncited draft | Pass | 1 | `18d443f51594740a972396dd0bd3bcf2b39b05b2ab6638dc9edecf4418f1fc7a` |
| Cited draft | Pass | 1 | `8dd4b0ab42651efdec51bf1adaa7d7f3e29d09ba1b0bc6ab4b8e9b2c3d22d449` |
| Broken citation diagnostic PDF | Expected failure | 1 | `8a95ea28402c148b9e73c8aaa757943420dc1a9e6afe6c11fc2677c044150676` |

The final TeX logs and applicable Biber logs were inspected. Both capacitor
runs reported the expected `epstopdf` warning with shell escape disabled.
All runs emitted the same latexmk startup warning about an uninitialized
value. The successful runs had resolved references and no overfull boxes.
PDFKit rendered every page at 1500 pixels wide for color and grayscale
inspection. Each of the three capacitor pages matched pixel for pixel in
both modes. The visual pass checked the title and optional date, affiliations,
equation definitions, plot and table legibility, references and declarations.

The local review manifest records the exact commands, input hashes, raw
receipts, logs, PDFs and rendered page hashes. The review directory is
`.tools/paper-starter/review` in the original workspace. Independent review
and maintainer acceptance are pending.

### Article branding follow-up

On 3 December 2026, a fresh `capacitor-branded` scaffold passed the pinned
preflight, figure generation, build and output check using the article README
commands. All 53 repository tests passed. The article uses the lab's existing
[vector mark](../tex/branding/README.md) above the lab name
and the slide theme's 8 mm green accent at the right end of the title rule.
The final TeX and Biber logs show resolved references and the expected
shell-escape warning from `epstopdf`. PDFKit inspection confirmed the new
header on page 1 and zero changed color pixels on pages 2 and 3 compared
with the pre-branding article.

The three-page PDF has SHA-256
`7b7abf2ee75f33cc9c2a9511bbf421301e5fc69ace45786388fc0ce58fa4129a`.
The raw build receipt has SHA-256
`612a2c6ac3ded405edd03dd16715d9e36ab02397e7dd681e1502c81920bd000e`.
The local review directory contains the logs, rendered pages, preflight and
run path under `article-branding`.

The centered logo revision aligns the mark over the lab name in the top-left
header. A fresh `capacitor-centered` scaffold passed native preflight, build
and output checks, and all 53 repository tests passed. Page 1 was visually
checked and pages 2 and 3 matched the preceding branded PDF pixel for pixel.
The updated PDF SHA-256 is
`8b2267083ed2f82df902ce3ee3215e55f5e955e1dd68915098b92664ca4bae6b`.
The local `article-centered` review directory records the run path and checks.

The header revision puts the logo and lab name in the first-page top margin.
The `capacitor-header` project selects Futura Medium for the lab name via its
metadata and declares the local macOS font with `--external-inputs`. The
standalone scaffold defaults to the pinned Latin Modern fonts. Native
preflight, build, output checks and all 53 repository tests passed. Page 1
was visually checked and pages 2 and 3 matched the preceding PDF pixel for
pixel. The delivered PDF SHA-256 is
`a5ef2f974291e2d3e2ff46db7f548af2173e3dca7e8503cae13672bef1981569`.
The local `article-header` review directory records the run path and checks.
