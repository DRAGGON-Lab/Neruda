# Build the DRAGGON Lab design previews

Use the [pinned Apple Silicon stack](../../docs/latex-stack.md#daily-command).
Run these commands from the Neruda checkout, with the TeX Live root and pinned
Biber override selected as documented there. The preview profiles use the
bibliography-free mode and the shared sources under this directory.

~~~sh
review=$(mktemp -d '/private/tmp/Neruda design preview.XXXXXX')
mkdir -p "$review/src" "$review/scripts" "$review/tools"
cp examples/design-preview/src/* tex/neruda.sty tex/neruda-palette.sty "$review/src/"
cp scripts/latex.py "$review/scripts/"
cp tools/texlive-lock.json "$review/tools/"
renderer="$PWD/examples/design-preview/render.swift"
cd "$review"

offline() {
  /usr/bin/sandbox-exec -p '(version 1) (allow default) (deny network*)' "$@"
}

offline python3 scripts/latex.py preflight --lock tools/texlive-lock.json
for target in article slides handout; do
  receipt=$(offline python3 scripts/latex.py build --project . \
    --entry "src/$target.tex" --lock tools/texlive-lock.json --bibliography none) || break
  run=$(dirname "${receipt#Build receipt: }")
  offline python3 scripts/latex.py check --project . --entry "src/$target.tex" \
    --lock tools/texlive-lock.json --output "$run" || break
  swift "$renderer" "$run/$target.pdf" "rendered/$target" || break
done
~~~

The [review record](../../docs/evidence/n1-3b-design/README.md) identifies
the expected pages and the renderer environment. To compare two pages in the
same render environment, run
`swift "$renderer" --compare reviewed.png candidate.png`.
The command reports differing pixels or dimensions and returns 1 on any
difference. Review flagged pages at full size in colour and grayscale.
Record intentional changes and obtain PI approval before updating the
reference artifacts.
