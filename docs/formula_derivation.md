# Formula Derivation Notes

This document explains the formulas currently used by CircuitTutor. It is written for students learning introductory phasor-domain circuit analysis.

CircuitTutor assumes ideal lumped components unless stated otherwise.

## 1. Complex Impedance Basics

In sinusoidal steady state, voltage and current can be represented as phasors. Impedance is the phasor-domain ratio:

$$
Z = \frac{V}{I}
$$

Impedance is generally complex:

$$
Z = R + jX
$$

where:

- $R$ is resistance in ohms,
- $X$ is reactance in ohms,
- $j = \sqrt{-1}$,
- positive $X$ is inductive,
- negative $X$ is capacitive.

Frequency in hertz is converted to angular frequency in radians per second:

$$
\omega = 2\pi f
$$

This distinction matters. Many mistakes come from using $f$ where $\omega$ is required.

## 2. Resistor, Inductor, and Capacitor Impedance

### Resistor

For an ideal resistor, voltage and current are in phase:

$$
v(t) = R i(t)
$$

In phasor form:

$$
V = R I
$$

Therefore:

$$
Z_R = \frac{V}{I} = R
$$

The impedance is purely real, so the phase angle is $0^\circ$.

### Inductor

For an ideal inductor:

$$
v(t) = L \frac{di(t)}{dt}
$$

In phasor analysis, differentiation corresponds to multiplying by $j\omega$:

$$
V = j\omega L I
$$

Therefore:

$$
Z_L = \frac{V}{I} = j\omega L
$$

The impedance is positive imaginary. Inductive reactance increases as frequency increases.

### Capacitor

For an ideal capacitor:

$$
i(t) = C \frac{dv(t)}{dt}
$$

In phasor form:

$$
I = j\omega C V
$$

Solving for $V/I$ gives:

$$
Z_C = \frac{V}{I} = \frac{1}{j\omega C}
$$

Because $1/j = -j$:

$$
Z_C = -\frac{j}{\omega C}
$$

The impedance is negative imaginary. Capacitive reactance decreases as frequency increases.

## 3. Series Impedance Rule

In a series connection, the same current flows through every component. The voltage drops add:

$$
V_{total} = V_1 + V_2 + \cdots + V_n
$$

Using $V_k = I Z_k$:

$$
V_{total} = I Z_1 + I Z_2 + \cdots + I Z_n
$$

Factor out the current:

$$
V_{total} = I(Z_1 + Z_2 + \cdots + Z_n)
$$

Therefore:

$$
Z_{total} = Z_1 + Z_2 + \cdots + Z_n
$$

## 4. Parallel Impedance Rule

In a parallel connection, every branch has the same voltage. The branch currents add:

$$
I_{total} = I_1 + I_2 + \cdots + I_n
$$

Using $I_k = V/Z_k$:

$$
I_{total} = \frac{V}{Z_1} + \frac{V}{Z_2} + \cdots + \frac{V}{Z_n}
$$

Factor out the voltage:

$$
I_{total} = V\left(\frac{1}{Z_1} + \frac{1}{Z_2} + \cdots + \frac{1}{Z_n}\right)
$$

Since $I_{total} = V/Z_{total}$:

$$
\frac{1}{Z_{total}} =
\frac{1}{Z_1} + \frac{1}{Z_2} + \cdots + \frac{1}{Z_n}
$$

This is why parallel impedances are usually combined by adding admittances.

## 5. Series RLC Resonance Derivation

For a series RLC circuit:

$$
Z = R + j\omega L + \frac{1}{j\omega C}
$$

Because:

$$
\frac{1}{j\omega C} = -\frac{j}{\omega C}
$$

the impedance can be written as:

$$
Z = R + j\left(\omega L - \frac{1}{\omega C}\right)
$$

At resonance, the imaginary part is zero:

$$
\omega_0 L - \frac{1}{\omega_0 C} = 0
$$

Move the capacitive term to the other side:

$$
\omega_0 L = \frac{1}{\omega_0 C}
$$

Multiply both sides by $\omega_0 C$:

$$
\omega_0^2 LC = 1
$$

Solve for $\omega_0$:

$$
\omega_0 = \frac{1}{\sqrt{LC}}
$$

Convert angular frequency to hertz:

$$
f_0 = \frac{\omega_0}{2\pi}
$$

Therefore:

$$
f_0 = \frac{1}{2\pi\sqrt{LC}}
$$

At this frequency, inductive and capacitive reactances cancel. The total series impedance is ideally:

$$
Z = R
$$

## 6. Quality Factor Q

For an ideal series RLC circuit, CircuitTutor uses:

$$
Q = \frac{\omega_0 L}{R}
$$

An equivalent form is:

$$
Q = \frac{1}{\omega_0 C R}
$$

The quality factor is dimensionless. In introductory terms, a larger $Q$ means a sharper resonance peak and a narrower bandwidth. A smaller $Q$ means a broader response.

For series RLC circuits:

- increasing $R$ lowers $Q$,
- increasing the ratio of stored energy to dissipated energy raises $Q$,
- high $Q$ circuits are more frequency-selective.

## 7. Bandwidth

For the ideal series RLC formula used in CircuitTutor, angular bandwidth is:

$$
\Delta \omega = \frac{R}{L}
$$

Converting to hertz:

$$
\Delta f = \frac{\Delta \omega}{2\pi}
$$

Therefore:

$$
\Delta f = \frac{R}{2\pi L}
$$

This bandwidth formula is tied to the ideal series RLC model. Real circuits can deviate because of component tolerances, parasitic resistance, and non-ideal sources or loads.

## 8. Common Student Mistakes

- Using $f$ directly in impedance formulas instead of $\omega = 2\pi f$.
- Forgetting that capacitor impedance is negative imaginary.
- Treating series and parallel impedances the same way.
- Adding parallel impedances directly instead of adding admittances.
- Reporting $\omega_0$ in rad/s as if it were $f_0$ in Hz.
- Dropping units when switching between ohms, hertz, and radians per second.
- Assuming resonance means impedance is always zero. In a series RLC circuit, the ideal impedance at resonance is $R$, not zero.
- Forgetting that these formulas describe ideal components. Real inductors and capacitors have losses and parasitic effects.
