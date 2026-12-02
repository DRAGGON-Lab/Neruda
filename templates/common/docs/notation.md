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

## Standard LaTeX by subject

Use the shared commands for styled vectors, matrices, differentials,
probability moments and quantities. Standard LaTeX supplies the operators,
relations and structures shown here.

| Subject | Example source | Define immediately below a displayed equation |
| --- | --- | --- |
| Linear algebra | `\nerudamatrix{A}\nerudavector{x}=\nerudavector{b}` | The matrix shape, vector dimensions and scalar field. State when a transpose `^{\mathsf{T}}` or inner product `\langle x,y\rangle` is used. |
| Calculus | `\int_a^b f(x)\,\nerudadifferential x` and `\frac{\partial f}{\partial x}` | The integration limits, variable and domain. State which variables are held fixed for a partial derivative and which regularity assumptions are used. |
| Dynamical systems | `\dot{x}(t)=f(x(t),t),\quad x(0)=x_0` | The derivative, state space, time domain, right-hand side and initial condition. Give units for the time and state when applicable. |
| Probability and statistics | `\Pr(X>c)`, `\nerudaexpectation{X}`, `\nerudavariance{X}`, `\nerudacovariance{X}{Y}` | The event, law or conditioning, and any moment assumptions. State whether observations are independent when the calculation relies on independence. |
| Optimization | `x^\star=\operatorname*{arg\,min}_{x\in\mathcal{X}} f(x)` | The optimizer, decision variable, feasible set and objective. State existence or uniqueness conditions, or describe the set of solutions. |
| Dimensional quantities | `\nerudaquantity{4}{\volt}` and `\unit{\metre\per\second}` | The physical meaning, unit and any nondimensionalization. Use `\num{0.206}` for a number without a unit. |

For a multiline display, list new symbols in reading order, from left
to right on each line and then from top to bottom. Define operators
and assumptions where readers need them. In a repeated equation,
keep the local definitions with the display so the passage or slide
can be read on its own.
