# Native notation fixture

This bibliography-free article exercises the shared notation and the
standard LuaLaTeX/AMS environments used by the standalone templates.
It uses illustrative calculations. See the
[notation catalogue](../../templates/common/docs/notation.md).

Run from the Neruda checkout on the
[pinned Apple Silicon stack](../../docs/latex-stack.md#daily-command).
Stage the fixture and shared styles in a new directory.

    fixture=$(mktemp -d '/private/tmp/Neruda notation.XXXXXX')
    mkdir -p "$fixture/src"
    cp examples/notation/src/main.tex tex/neruda.sty \
      tex/neruda-article.sty tex/neruda-palette.sty "$fixture/src/"
    receipt=$(python3 scripts/latex.py build --project "$fixture" \
      --entry src/main.tex --lock tools/texlive-lock.json --bibliography none) &&
    python3 scripts/latex.py check --project "$fixture" --entry src/main.tex \
      --lock tools/texlive-lock.json --output "$(dirname "${receipt#Build receipt: }")"

Inspect both pages and the final log. Check type and shape on the first
page, bounded moments and the feasible set on the second, and ordered
definitions and distinct variable and unit typography on both.
