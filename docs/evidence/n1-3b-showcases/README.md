# N1.3b Apple Silicon implementation evidence

The shared package revision is `384d6e3633b36257ba089501e9ad234895b1b562`.
The showcase builds used clean revision
`070304a5eed0c1597d879387d45cd486c56b9c01` from the approved offline
base `09e636b0ee17f9572dfb1d5bac0a85618bec2b52`.
The maintainer’s approved plan records PI approval of the four-page preview
at `0285be965e24bb89b6edac661d22ab5d64bf157f`. The preview files and
native dependency lock retain their original bytes.
[Approved design and options](../../n1-3b-design.md) · [Preview evidence](../n1-3b-design/README.md)

The [manifest](manifest.json) identifies the source, lock, figure inputs,
both scaffold origins, exact artifacts and build times. Raw receipts, logs,
PDFs and page renders are retained in the offline Epic #3 evidence directory
at `.tools/epic-3/review/` under the original checkout. It also contains
the verification commands and both test suite logs. The raw receipts include
local paths.

## Checks on 2 December 2026

All native builds ran on macOS 27.2.1 (26B131), Apple Silicon, Python 3.9.6
and the accepted MacTeX 2026 distribution. LuaHBTeX 1.24.0, latexmk 4.88,
Biber 2.21 and biblatex 3.21 matched the locked installation. The macOS
execution sandbox refused an outbound TCP connection with `EPERM`. The
repository’s preflight and both standalone preflights passed in that same
sandbox. The compiler received `-no-shell-escape`.
[Native stack and documented fixture commands](../../latex-stack.md#daily-command)

| Check | Status | Result |
| --- | --- | --- |
| Behavioral suites | pass | `python3 -m unittest discover -s tests -p 'test_*.py' -v` passed 52 tests. `python3 -m unittest discover -s experiments/n1_2 -p 'test_*.py' -v` passed 45. Includes scaffold inventory, traversal, existing target, symlink, interruption and concurrent creation coverage. The initial revision retained a PNG assertion. The replay records that failure and the final suite checks the vector output. |
| Small compatibility fixtures | pass | Article, presentation and handout built and passed the documented driver checks. |
| Shared packages | pass | The preceding article, presentation and handout starters built with the promoted styles and passed output checks. Two extra Beamer builds exercised the 11 mm override, long title and subtitle, explicit author, affiliation and date, omitted metadata, scoped block list colour, notation and unnumbered frames. Text extraction showed `1 / 2` and `2 / 2` on the two content frames. |
| Deterministic figure | pass | Explicit generation ran twice in each fresh project. All four vector sources and v1 figure receipts matched byte for byte. Each build receipt verified consumption of that shared figure against the locked compiler profile. |
| Standalone builds | pass | Fresh scaffolds in an external path with spaces built twice per entry. Every build and `check` exited 0. All three second PDFs matched the first by SHA-256. |
| Final logs | pass | No unresolved reference, citation, missing glyph or box warnings in the final showcase logs. The expected EPS conversion warning records disabled shell escape. The drawing is native vector TikZ. |
| Refusals | pass | Missing and corrupted Biber each exited 2 at preflight. Changed figure input with the original receipt exited 2. An unknown citation key exited 1 with LaTeX and Biber diagnostics. Checking a copied run with one appended PDF byte exited 1 with a PDF hash mismatch. |
| Visual inspection | pass | The implementation review inspected all 15 pages in colour and grayscale, including headings, ordered symbol lists, plot styles and labels, footer numbering, citations and white handout backgrounds. Both rendering rounds matched for all 30 page/mode pairs. The approved-preview comparisons record intentional differences from the expanded article and talk. Physical print and projection were outside this inspection. |
| Overlay collapse | pass | The first plot overlay omits the numerical gap. The second reveals it and retains frame number `2 / 3`. Each of the six handout pages matches the text of its corresponding final presentation overlay. |
| Mathematical and editorial implementation review | pass | The ideal model starts at 4 V, has a time constant of 2 s and gives 1.472 V after one time constant. With a 0.5 s step, Euler multiplies voltage by 0.75 each step. Comparison at the 13 common grid nodes gives the largest absolute gap of 0.206 V at 2 s. The article and slides describe the comparison as synthetic and identify the experimental evidence needed to extend it. [OpenStax RC circuits](https://openstax.org/books/university-physics-volume-2/pages/10-5-rc-circuits) |
| Independent build, visual, mathematical and editorial reviews | not_run | Review the exact revision and artifacts in the manifest. The implementation review is complete. |
| Implementation acceptance and N1.5 | not_run | N1.3b acceptance is pending. The native candidate, its upgrade and rollback validation, and exact G0/G4 acceptance follow that gate. |

| Output | Pages | PDF SHA-256 for both runs |
| --- | ---: | --- |
| Article | 2 | `0df940d0c2e8b60351a928d43b8d9826ec958a71677768b6588bb762b71c1107` |
| Presentation | 7 | `8a03ca215a5067e362861738f16b9feb1ae12c87f464f656ff14e388f5f6e82f` |
| Handout | 6 | `3385dbe4d08170212f5a696302a3f222025805e111bbd25437e74bf37f3f6aef` |

## Reproduce the showcase checks

Use the provisioned dependency paths in the stack guide. Run the commands
under OS-enforced network denial on a provisioned Apple Silicon host.
Outside an existing sandbox, the macOS example policy is
`sandbox-exec -p '(version 1) (allow default) (deny network*)'`.
The managed execution environment used for these builds applies its own
sandbox policy and refuses creation of a nested sandbox.

From the clean showcase checkout:

```sh
work=$(mktemp -d '/private/tmp/Neruda review.XXXXXX')
mkdir "$work/fresh projects"
python3 scripts/latex.py preflight --lock tools/texlive-lock.json
python3 scripts/scaffold.py article article --parent "$work/fresh projects"
python3 scripts/scaffold.py slides slides --parent "$work/fresh projects"
```

In each new project, follow its README for preflight, figure generation,
build and output checking. Render each PDF with
`swift examples/design-preview/render.swift PDF OUTPUT_DIRECTORY` from the
Neruda checkout. Use `--compare` on corresponding rendered pages.

## Deferred platforms and publication

Read-only checks matched the archived March 22 installer, compressed and
uncompressed database, and TeX Live public key to the existing digest pins.
No OpenPGP verifier was available on this host, so detached signature
verification remains open. The authenticated package tree, Linux x86_64 and
Intel macOS runs, platform locks and rollback evidence are also open. The
full cross-platform candidate and publication of the stack follow the native
and portable acceptance gates. [N1.2b provisioning history](../../texlive-linux-provisioning.md)
