# Neruda notation

Load `neruda` directly or through the supplied article package or Beamer
theme. The example calls below are for math mode. In the prose, define the
meaning and units of each symbol for the calculation at hand.

| Command | Example | Meaning |
| --- | --- | --- |
| `\nerudavector{v}` | `\(\nerudavector{v}\)` | Bold vector symbol |
| `\nerudamatrix{A}` | `\(\nerudamatrix{A}\)` | Bold matrix symbol |
| `\nerudaquantity{2}{\second}` | `\(\nerudaquantity{2}{\second}\)` | Quantity and upright SI unit through siunitx |
| `\nerudadifferential` | `\(\int f(x)\nerudadifferential x\)` | Upright differential |
| `\nerudaexpectation{X}` | `\(\nerudaexpectation{X}\)` | Expectation |
| `\nerudavariance{X}` | `\(\nerudavariance{X}\)` | Variance |
| `\nerudacovariance{X}{Y}` | `\(\nerudacovariance{X}{Y}\)` | Covariance |

Give variable types, shapes or domains where they matter. For probability
operators, specify the law or conditioning and any required moments.
Use distinct symbols for a quantity, its estimator and its units.
