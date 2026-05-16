# CircuitTutor Lightweight Feature Expansion Design

Date: 2026-05-16

## Goal

Add a broad but lightweight set of student-friendly circuit-analysis features without turning CircuitTutor into a full simulator or adding heavy dependencies. The expansion should strengthen the Python API, CLI, plotting helpers, examples, and documentation while preserving the existing ideal RLC phasor conventions.

## Scope

This feature package adds:

- general AC analysis helpers in a new `analysis.py` module,
- additional phasor utility helpers in `phasor.py`,
- ideal parallel RLC quality factor, bandwidth, and half-power helpers in `resonance.py`,
- additional series and parallel RLC plotting helpers in `visualization.py`,
- CLI commands for dividers, AC power, RMS/peak conversion, parallel RLC, and half-power results,
- small examples for power and voltage-divider workflows,
- README and formula-derivation documentation updates.

The package will not add symbolic algebra, unit-string parsing, non-ideal parasitic models, arbitrary circuit netlists, or new runtime dependencies.

## API Design

### `analysis.py`

Add focused functions with explicit phasor inputs:

- `voltage_divider(source_voltage, *impedances) -> tuple[complex, ...]`
- `current_divider(source_current, *impedances) -> tuple[complex, ...]`
- `complex_power(voltage_rms, current_rms) -> complex`
- `power_components(voltage_rms, current_rms) -> dict[str, float | str]`
- `power_factor(voltage_rms, current_rms) -> dict[str, float | str]`
- `rms_to_peak(value_rms) -> float`
- `peak_to_rms(value_peak) -> float`

Conventions:

- Voltage, current, and impedance arguments are complex phasors unless named otherwise.
- RMS values are used for complex-power formulas.
- `complex_power` uses `S = V * conj(I)`.
- Power-factor direction reports `"lagging"`, `"leading"`, or `"unity"` from the sign of reactive power.
- Inputs must be finite. Magnitudes that represent physical RMS or peak amplitudes must be nonnegative.

### `resonance.py`

Extend the current ideal RLC formulas:

- `parallel_quality_factor(R, L, C) -> float`, using `Q = R / (omega0 * L)`.
- `parallel_bandwidth(R, C) -> float`, using `Delta f = 1 / (2*pi*R*C)`.
- `series_half_power_frequencies(R, L, C) -> tuple[float, float]`.
- `parallel_half_power_frequencies(R, L, C) -> tuple[float, float]`.

The half-power helpers use closed-form ideal-model formulas. They must document whether the returned values correspond to series current half-power points or parallel impedance half-power points.

### `phasor.py`

Add small convenience helpers:

- `phasor_sum(*values) -> complex`
- `phase_difference_degrees(reference, target) -> float`
- `format_polar(value, unit="", precision=6) -> str`

The existing `format_phasor` behavior stays compatible.

### `visualization.py`

Add plotting helpers using existing Matplotlib style:

- `plot_parallel_rlc_impedance_response(...)`
- `plot_parallel_rlc_phase_response(...)`
- `plot_series_rlc_voltage_response(..., voltage_rms, ...)`

Series voltage response plots `|V_R|`, `|V_L|`, and `|V_C|` versus frequency. New and existing RLC plots should support an optional `mark_resonance` boolean that draws a vertical line at `f0`.

## CLI Design

Add commands while keeping output plain and student-friendly:

- `circuit-tutor divider voltage --V-real ... --V-imag ... --Z-real ... --Z-imag ...`
- `circuit-tutor divider current --I-real ... --I-imag ... --Z-real ... --Z-imag ...`
- `circuit-tutor power ac --V-real ... --V-imag ... --I-real ... --I-imag ...`
- `circuit-tutor convert rms-peak --rms ...`
- `circuit-tutor convert peak-rms --peak ...`
- `circuit-tutor rlc parallel --R ... --L ... --C ... --f ...`
- `circuit-tutor rlc half-power series --R ... --L ... --C ...`
- `circuit-tutor rlc half-power parallel --R ... --L ... --C ...`

Complex CLI inputs use paired real and imaginary flags, with repeated impedance pairs for divider commands. This avoids fragile string parsing.

## Documentation

Update:

- `README.md` with API and CLI examples.
- `docs/formula_derivation.md` with voltage/current dividers, AC power, parallel RLC Q/bandwidth, and half-power points.
- `docs/roadmap.md` so completed items are no longer listed as future work.
- `docs/chinese_user_guide.md` with short notes for the new concepts, without redesigning the Streamlit app.

## Testing

Use test-first implementation for every new formula and command. Add focused tests for:

- voltage and current divider numerical behavior,
- complex power, power factor, RMS/peak conversion, and validation,
- parallel RLC Q and bandwidth,
- half-power frequency ordering and expected relationships,
- new phasor helpers,
- new plotting functions returning Matplotlib figures with correct labels,
- new CLI commands producing formula, result, and explanation text.

Run `python -m pytest -q` before reporting implementation completion.

## Risks And Constraints

- Parallel RLC Q and bandwidth formulas depend on the ideal model. Documentation must state the model explicitly.
- Half-power formulas are a common source of confusion, so tests and docs must distinguish Hz from rad/s.
- The existing worktree contains unrelated uncommitted changes. The implementation must preserve them and avoid broad refactors.
- The current Chinese text appears mojibake in some files. This task should not attempt a full encoding cleanup unless a touched line requires it.
