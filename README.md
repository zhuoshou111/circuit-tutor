# CircuitTutor

**Student-friendly circuit analysis tools for impedance, phasors, and RLC resonance.**

CircuitTutor is an early-stage open-source Python project for undergraduate circuit analysis. It provides small, readable functions for common AC circuit formulas and pairs those calculations with beginner-friendly explanations where practical.

## What Problem It Solves

Students often know the formulas for complex impedance and resonance, but still struggle with:

- converting from frequency $f$ to angular frequency $\omega$,
- understanding why capacitor impedance is negative imaginary,
- combining impedances in series and parallel,
- interpreting magnitude and phase,
- seeing why series RLC resonance occurs when reactances cancel.

CircuitTutor gives students and instructors a lightweight toolkit for checking numerical answers, building examples, and generating plots for simple frequency-response behavior.

This is not a full circuit simulator. The current version focuses on ideal R, L, C, and RLC formulas used in introductory courses.

## Target Users

- Undergraduate electrical and computer engineering students.
- Students learning phasors, impedance, and RLC resonance.
- Teaching assistants who need quick examples for homework support.
- Instructors who want simple, inspectable Python examples for class material.

## Installation

Use Python 3.10 or newer.

For normal local use:

```bash
python -m pip install -e .
```

For development and testing:

```bash
python -m pip install -e ".[dev]"
```

Runtime dependencies are declared in `pyproject.toml`:

- `numpy`
- `matplotlib`

Development dependencies:

- `pytest`

## Quick Start

Run the test suite:

```bash
python -m pytest -q
```

Run the example scripts:

```bash
python examples/series_rlc_demo.py
python examples/parallel_rlc_demo.py
```

The series RLC demo saves impedance magnitude, impedance phase, and current response plots in `examples/`.

## CLI Examples

After installation, the `circuit-tutor` command is available.

Calculate ideal component impedance:

```bash
circuit-tutor impedance resistor --R 100
circuit-tutor impedance inductor --L 0.01 --f 1000
circuit-tutor impedance capacitor --C 1e-6 --f 1000
```

Analyze a series RLC circuit:

```bash
circuit-tutor rlc series --R 10 --L 0.01 --C 1e-6 --f 1000
```

Calculate series RLC resonance:

```bash
circuit-tutor rlc resonance --R 10 --L 0.01 --C 1e-6
```

CLI output includes rectangular form, magnitude, phase in degrees, the relevant formula, and a short explanation.

## Python API Examples

Basic impedance:

```python
from circuit_tutor.impedance import (
    capacitor_impedance,
    impedance_polar,
    inductor_impedance,
    resistor_impedance,
    series_impedance,
)

z_r = resistor_impedance(100)
z_l = inductor_impedance(0.01, 1000)
z_c = capacitor_impedance(1e-6, 1000)
z_total = series_impedance(z_r, z_l, z_c)

print(z_total)
print(impedance_polar(z_total))
```

Series RLC resonance:

```python
from circuit_tutor.resonance import (
    explain_series_resonance,
    series_quality_factor,
    series_resonance_frequency,
    series_rlc_impedance,
)

R = 10
L = 0.01
C = 1e-6

f0 = series_resonance_frequency(L, C)
z_at_f0 = series_rlc_impedance(R, L, C, f0)
q = series_quality_factor(R, L, C)

print(f0)
print(z_at_f0)
print(q)
print(explain_series_resonance(R, L, C))
```

## Plot Examples

Use the plotting helpers to generate response curves:

```python
from circuit_tutor.visualization import (
    plot_series_rlc_current_response,
    plot_series_rlc_impedance_response,
    plot_series_rlc_phase_response,
)

R = 10
L = 0.01
C = 1e-6

plot_series_rlc_impedance_response(R, L, C, 100, 10_000, save_path="impedance.png")
plot_series_rlc_phase_response(R, L, C, 100, 10_000, save_path="phase.png")
plot_series_rlc_current_response(R, L, C, 5, 100, 10_000, save_path="current.png")
```

Each plotting function returns a Matplotlib `Figure` object, so callers can further customize or display the plot.

## Educational Features

Currently implemented:

- formulas for ideal resistor, inductor, and capacitor impedance,
- series and parallel impedance combinations,
- rectangular and polar impedance reporting,
- series RLC impedance and resonance formulas,
- quality factor and bandwidth calculations for ideal series RLC circuits,
- simple Markdown explanations for component impedance and series resonance,
- CLI output designed for students rather than only raw numbers,
- basic plots for series RLC magnitude, phase, and current response.

## Roadmap

Planned future work, not completed features:

- richer step-by-step derivation objects for every major calculation,
- Thevenin and Norton equivalents for simple circuits,
- voltage divider and current divider helpers,
- more worked examples based on course-style problems,
- more edge-case tests and input-validation coverage,
- optional notebook examples for teaching.

## Contributing

Contributions are welcome. Keep the project small, readable, and mathematically careful.

Suggested workflow:

1. Install locally with `python -m pip install -e ".[dev]"`.
2. Add or update tests for formula changes.
3. Run `python -m pytest -q`.
4. Update documentation when behavior or public APIs change.

Guidelines:

- Do not silently change formulas.
- Avoid unnecessary heavy dependencies.
- Keep code beginner-friendly and inspectable.
- Mark future ideas as roadmap items instead of describing them as implemented.
- Keep CLI output clear enough for students who are still learning phasors.

## License

CircuitTutor is released under the MIT License. See [LICENSE](LICENSE).
