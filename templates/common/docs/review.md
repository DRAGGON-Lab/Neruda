# Review a scientific document

Record the exact source revision, scaffold origin, environment, lock,
commands, figure receipt, compiler receipt, logs, PDF hashes and page
counts for the candidate. Use the build driver’s `check` operation against
each run. Generate the figures explicitly before building and recheck after
any input changes.

- **Build and figures** — Verify citations, references, dependency hashes,
  figure receipts and expected artifacts. Read the final TeX and Biber logs.
  Rebuild independently from clean source and compare the rendered pages.
- **Scientific and mathematical** — Trace each claim to evidence. Verify
  symbol order, assumptions, dimensions, initial conditions, numerical
  method and comparison grid. In the capacitor example, check the time
  constant, starting value and largest difference at the sampled times.
- **Visual** — Inspect every page in colour and grayscale. Check typography,
  contrast, wrapping, axes, legend, citations and all overlay steps.
  Confirm that the white handout retains the intended content.
- **Editorial** — Read the abstract and frame titles against the evidence.
  Check names, permissions, limitations, citation accuracy and the target
  journal’s submission requirements.

Record the reviewer, revision and artifact identities alongside each check.
Describe any failed or unrun check and what remains to resolve it. Obtain
approval from the responsible authors and, for infrastructure releases,
acceptance of the exact candidate from the maintainer.
