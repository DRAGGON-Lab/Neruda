"""Generate the RC discharge plot, table rows and their Neruda figure receipt."""

from decimal import Decimal, localcontext
import hashlib
import json
import os
from pathlib import Path
import platform
import tempfile


GENERATOR = Path(__file__).resolve()
PROJECT = GENERATOR.parents[2]
DATA = GENERATOR.with_name("rc-discharge.json")
OUTPUT = PROJECT / "src/figures/generated/rc-discharge.tex"
RECEIPT = OUTPUT.with_suffix(".receipt.json")


def predictions(values):
    """Return the time constant and paired voltages at each Euler grid node."""
    if type(values["version"]) is not int or values["version"] != 1:
        raise ValueError("expected RC parameters version 1")
    fields = ("resistance_ohm", "capacitance_farad", "initial_voltage_volt",
              "step_seconds", "end_seconds")
    parameters = [Decimal(values[field]) for field in fields]
    if any(not value.is_finite() or value <= 0 for value in parameters):
        raise ValueError("RC parameters must be positive and finite")

    resistance, capacitance, initial, step, end = parameters
    tau = resistance * capacitance
    if step >= tau or end % step != 0 or not step <= end <= 200 * step:
        raise ValueError("require step < RC and an end time of 1 to 200 whole steps")

    numerical = initial
    retention = 1 - step / tau
    grid = []
    for index in range(int(end / step) + 1):
        time = index * step
        exact = initial * (-time / tau).exp()
        grid.append((time, exact, numerical))
        numerical *= retention
    return tau, grid


def plot(values):
    """Render the shared samples and the plot with labelled SI axes."""
    with localcontext() as context:
        context.prec = 40
        tau, grid = predictions(values)
        end, initial = grid[-1][0], grid[0][1]
        samples = [Decimal(index) / 96 for index in range(97)]
        exact_coordinates = " ".join(
            f"({6 * fraction:.5f},{4 * (-end * fraction / tau).exp():.5f})"
            for fraction in samples
        )
        numerical_coordinates = " ".join(
            f"({6 * time / end:.5f},{4 * numerical / initial:.5f})"
            for time, _, numerical in grid
        )
        t_ticks = ",".join(
            f"{2 * index}/{(end * index / 3).normalize():.5g}" for index in range(4)
        )
        v_ticks = ",".join(
            f"{index}/{(initial * index / 4).normalize():.5g}" for index in range(5)
        )
        # Grid order breaks ties in favor of the earliest sample.
        largest_gap = max(grid, key=lambda row: abs(row[1] - row[2]))
        error_time, error_exact, error_numerical = largest_gap
        gap_x = 6 * error_time / end
        gap_low = 4 * min(error_exact, error_numerical) / initial
        gap_high = 4 * max(error_exact, error_numerical) / initial
        selected_rows = (("Initial", grid[0]), ("Largest gap", largest_gap), ("Final", grid[-1]))
        rows = [
            rf"{label} & {time.normalize():f} & {exact:.3f} & {euler:.3f} & {abs(exact - euler):.3f} \\"
            for label, (time, exact, euler) in selected_rows
        ]
        commands = {
            "Resistance": Decimal(values["resistance_ohm"]) / 1000,
            "Capacitance": Decimal(values["capacitance_farad"]) * 1000,
            "Initial": initial,
            "Tau": tau,
            "Step": Decimal(values["step_seconds"]),
            "End": end,
            "OneTau": initial * Decimal(-1).exp(),
            "ErrorTime": error_time,
            "MaxError": abs(error_exact - error_numerical),
        }
        precision = {"OneTau": ".3f", "MaxError": ".3f"}
        definitions = [
            rf"\newcommand{{\nerudaRC{name}}}{{{format(value.normalize(), precision.get(name, 'f'))}}}"
            for name, value in commands.items()
        ]

    table = [r"\newcommand{\nerudaRCsampleRows}{%", *rows, "}"]
    marker = [
        r"\newcommand{\nerudaRCgap}{%",
        rf"  \draw[DRAGGONMuted,densely dotted] ({gap_x:.5f},0) -- ({gap_x:.5f},{gap_low:.5f});",
        rf"  \draw[DRAGGONInk,line width=.65pt] ({gap_x:.5f},{gap_low:.5f}) -- ({gap_x:.5f},{gap_high:.5f})",
        rf"    ({gap_x - Decimal('.10'):.5f},{gap_low:.5f}) -- ({gap_x + Decimal('.10'):.5f},{gap_low:.5f})",
        rf"    ({gap_x - Decimal('.10'):.5f},{gap_high:.5f}) -- ({gap_x + Decimal('.10'):.5f},{gap_high:.5f});",
        r"}",
    ]
    drawing = [
        r"\newcommand{\nerudaRCplot}[1][]{%",
        r"\begin{tikzpicture}[x=12mm,y=6mm,font=\small]",
        r"  \draw[DRAGGONInk] (0,4.25) -- (0,0) -- (6.2,0);",
        rf"  \foreach \x/\labeltext in {{{t_ticks}}}",
        r"    \draw[DRAGGONInk] (\x,0) -- ++(0,-.10) node[below] {\labeltext};",
        rf"  \foreach \y/\labeltext in {{{v_ticks}}}",
        r"    \draw[DRAGGONInk] (0,\y) -- ++(-.06,0) node[left] {\labeltext};",
        r"  \node[below] at (3,-.55) {Time (s)};",
        r"  \node[rotate=90,above] at (-.52,2) {Voltage (V)};",
        rf"  \draw[DRAGGONDeepViolet,line width=1.1pt] plot coordinates {{{exact_coordinates}}};",
        rf"  \draw[DRAGGONInk,dashed,line width=.75pt] plot coordinates {{{numerical_coordinates}}};",
        rf"  \foreach \point in {{{numerical_coordinates.replace(' ', ',')}}}",
        r"    \draw[DRAGGONInk,fill=white,line width=.65pt] \point circle[radius=1pt];",
        r"  \draw[DRAGGONDeepViolet,line width=1.1pt] (3,3.75) -- (3.7,3.75);",
        r"  \node[right] at (3.7,3.75) {Analytic};",
        r"  \draw[DRAGGONInk,dashed,line width=.75pt] (3,3.05) -- (3.7,3.05);",
        r"  \draw[DRAGGONInk,fill=white,line width=.65pt] (3.35,3.05) circle[radius=1pt];",
        r"  \node[right] at (3.7,3.05) {Euler};",
        r"  #1%",
        r"\end{tikzpicture}%",
        r"}",
    ]
    return ("\n".join(["% Synthetic predictions. Generated by figures/source/build.py.",
                        *definitions, *table, *marker, *drawing]) + "\n").encode("ascii")


def identity(path, contents):
    return {"path": path.relative_to(PROJECT).as_posix(),
            "sha256": hashlib.sha256(contents).hexdigest()}


def main():
    generator = GENERATOR.read_bytes()
    data = DATA.read_bytes()
    figure = plot(json.loads(data))
    receipt = {
        "version": 1,
        "generator": identity(GENERATOR, generator),
        "data": identity(DATA, data),
        "runtime": f"{platform.python_implementation()} {platform.python_version()}",
        "output": identity(OUTPUT, figure),
    }

    if OUTPUT.parent.resolve() != OUTPUT.parent:
        raise ValueError("generated figure directory must not use symlinks")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=OUTPUT.parent) as scratch:
        staging = Path(scratch)
        (staging / OUTPUT.name).write_bytes(figure)
        (staging / RECEIPT.name).write_text(json.dumps(receipt, indent=2) + "\n")
        os.replace(staging / OUTPUT.name, OUTPUT)
        os.replace(staging / RECEIPT.name, RECEIPT)
    print(RECEIPT.relative_to(PROJECT))


if __name__ == "__main__":
    main()
