# Topic 6 — Transitions, Selection Rules, and Coherent States

Shine infrared light on carbon monoxide gas and scan the frequency. Absorption appears near 6.4 × 10¹³ Hz, one strong band, not at twice or three times that frequency with anything like the same strength. The oscillator ladder has rungs at every multiple of h f, yet light climbs only one rung at a time. This topic explains that restriction, the **selection rule**, and then builds the special superpositions, coherent states, that behave most like classical oscillation and describe laser light.

## How light couples: the dipole interaction

An electromagnetic wave's electric field E_field pushes on charges. For a molecule with dipole moment varying with bond stretch x, interaction energy is approximately −(dipole) × E_field, and the part that changes during vibration is proportional to x × E_field. Transition strength between states m and n is proportional to the squared **matrix element** |⟨m| x |n⟩|². If that matrix element is zero, the transition is **forbidden** in this approximation; if nonzero, **allowed**.

From Topic 4, x = x_zp (a + a†). Acting on |n⟩ gives only |n − 1⟩ and |n + 1⟩ components. Therefore:

$$ ⟨m| x |n⟩ ≠ 0   only if   m = n ± 1 $$

That is the selection rule Δn = ±1 for dipole transitions of the harmonic oscillator. Absorption: n → n + 1, photon energy h f. Emission: n → n − 1, photon energy h f. All allowed transitions share the same photon frequency, so the spectrum is one line, broadened in practice by rotation, collisions, and anharmonicity, Topic 7. The strength grows with n: |⟨n + 1| x |n⟩|² = x_zp² (n + 1). Hotter gas, more population in higher n, stronger absorption per molecule in those states, partly offset by stimulated emission downward.

Operators with different x-dependence give different rules. x², relevant to **Raman scattering**, where light scatters off polarisability rather than dipole moment, expands to a², a†², and number terms: Δn = 0, ±2. Raman spectra therefore show shifts of 2 h f for the oscillator, and in real molecules the fundamental Raman shift h f appears because polarisability is linear in x for the relevant component; the general lesson stands: selection rules are statements about which operator couples, computed by ladder algebra in one line. Parity gives the same answer more slowly: x is odd, so it connects opposite parity, Δn odd; ladder algebra sharpens odd to exactly ±1.

Forbidden does not mean impossible in nature. It means zero within the ideal model: perfect parabola, dipole coupling linear in x. Real molecules show weak overtone bands at 2f and 3f because the potential is anharmonic and the dipole is nonlinear in x. Overtone weakness, typically 10 to 1,000 times weaker, measures how good the harmonic approximation is. Engineering spectroscopy uses overtones deliberately: near-infrared analysers in agriculture and fuel testing measure weak overtone absorption through centimetres of sample where the fundamental would be completely black.

## Lifetimes and linewidths

An excited oscillator coupled to the electromagnetic vacuum decays by spontaneous emission, Topic 4's factor n for emission strength, with n = 1 giving the basic rate. For a molecular vibration with dipole matrix element near 0.1 debye, 3.3 × 10⁻³¹ C·m, at f = 6 × 10¹³ Hz, spontaneous infrared emission lifetime is of order milliseconds to seconds, far slower than visible electronic transitions, nanoseconds, because rate scales as f³. In practice collisions and other relaxation paths usually dominate in gases and liquids. In isolated molecules in space, slow vibrational emission is observable and used as a diagnostic.

Finite lifetime implies finite **linewidth**: energy spread ΔE of order (h/(2π))/τ, frequency spread Δf of order 1/(2π τ). A 1 ms lifetime gives Δf near 160 Hz, utterly sharp against f = 10¹⁴ Hz. Observed infrared lines are broader due to Doppler motion and collisions. Sharpness is why spectroscopy identifies molecules unambiguously: line positions are fingerprints.

## Superpositions oscillate

An energy eigenstate |n⟩ has time dependence exp(−i E_n t/(h/(2π))), a pure phase. Its probability density never changes; ⟨x⟩ = 0 always. That is not oscillation in any observable sense. Oscillation appears in **superposition**. Take (|0⟩ + |1⟩)/√2. Each component gains phase at its own rate; relative phase rotates at (E₁ − E₀)/(h/(2π)) = ω. Computing ⟨x⟩ with ladder algebra:

$$ ⟨x⟩(t) = x_zp cos(ω t) $$

The expectation value oscillates at the classical frequency with amplitude x_zp. Superpose many adjacent levels with suitable weights and ⟨x⟩ follows a classical trajectory with larger amplitude, while σ_x stays near its minimum. That construction is the coherent state.

## Coherent states

A **coherent state** |α⟩ is defined by a |α⟩ = α |α⟩: eigenstate of the lowering operator, with complex eigenvalue α. Expanded in number states, probabilities follow a **Poisson distribution**:

$$ P(n) = exp(−|α|²) |α|^(2n)/n! $$

Mean occupation ⟨n⟩ = |α|², spread σ_n = |α|. Position expectation oscillates sinusoidally, σ_x = x_zp constant in time, minimum uncertainty at all times. The state is the closest quantum analogue of a classical oscillator with definite amplitude and phase, which is why laser light, a field mode in a coherent state, has stable amplitude and Poisson photon-counting statistics. Thermal light, by contrast, has broader fluctuations.

Numbers: α = 10 gives ⟨n⟩ = 100 photons, σ_n = 10, relative fluctuation 10%. α = 10⁶, a modest laser pulse mode, relative fluctuation 10⁻⁶, classical for amplitude purposes. Yet σ_x never drops below x_zp. Coherent does not mean noiseless; it means minimum, constant quantum noise, the floor that precision interferometry works against. **Squeezed states**, used in gravitational-wave detectors, redistribute that noise between quadratures, below x_zp in one at the expense of the other, respecting uncertainty overall.

For a molecular vibration, a short laser pulse can prepare a superposition of levels, a **vibrational wavepacket**, whose ⟨x⟩ oscillates and which chemists watch in real time with femtosecond spectroscopy, period near 10⁻¹⁴ s from Topic 1. The mathematics is identical to the laser mode. Oscillator algebra does not care what is oscillating.

> **Misconception:** "Selection rules are arbitrary prohibitions memorised for exams." Wrong. Δn = ±1 is one line of algebra: x contains only a and a†, each changing n by one. Change the coupling operator and the rule changes predictably, as Raman scattering shows. Forbidden lines appearing weakly in real spectra then diagnose anharmonicity, quantitative information, not rule-breaking.

## Worked examples

**Example 1 — overtone estimate.** A molecule absorbs strongly at 2,140 cm⁻¹ in wavenumber units, f = c × 214,000 m⁻¹ ≈ 6.42 × 10¹³ Hz, carbon monoxide. Harmonic model predicts no absorption at 4,280 cm⁻¹. Observed overtone there is roughly 100 times weaker. Conclusion: anharmonic and nonlinear-dipole corrections contribute at about the 1% level in intensity, 10% in matrix element. The parabola is good to that accuracy for low n.

**Example 2 — superposition amplitude.** State (|2⟩ + |3⟩)/√2. ⟨x⟩(t) = x_zp √3 cos(ω t), since ⟨2| x |3⟩ = x_zp √3 from Topic 4. Amplitude exceeds x_zp, frequency still ω. Adjacent-level superpositions always oscillate at ω regardless of which pair, because spacing is constant. In a square well, spacing depends on n and wavepackets disperse; in the oscillator they do not. Equal spacing makes oscillator wavepackets shape-preserving.

**Example 3 — coherent state counting.** Laser mode α = 100, ⟨n⟩ = 10,000 photons, σ_n = 100. Photon counter measuring repeated identical pulses sees counts 10,000 ± 100. Relative noise 1%. Doubling α quadruples ⟨n⟩ and halves relative noise. This square-root scaling is **shot noise**, the fundamental counting limit in optical measurement, from Poisson statistics of the coherent state.

## Calculation exercises

1. List all m with ⟨m| x |3⟩ nonzero, and give each matrix element in units of x_zp.
2. List Δn values allowed for an operator proportional to x³. Hint: expand (a + a†)³ and count net rung change.
3. Absorption strength from n = 5 versus n = 0: factor? Emission strength from n = 5 versus n = 1: factor?
4. A vibrational state lifetime is 10 ms. Estimate natural linewidth Δf. Compare with Doppler width at f = 6 × 10¹³ Hz, molecular speed 500 m/s, Δf/f ≈ v/c.
5. Superposition (|0⟩ + |2⟩)/√2: does ⟨x⟩ oscillate? Use selection rule reasoning. What quantity does oscillate, and at what frequency?
6. Coherent state with ⟨n⟩ = 400. Find |α|, σ_n, relative fluctuation. What |α| gives relative fluctuation 0.1%?
7. Raman operator proportional to x² acts on |2⟩. Which states appear? Give coefficients in units of x_zp².
8. A wavepacket superposes n = 0 to 5. Why does ⟨x⟩ contain only frequency ω, not multiples? Contrast with infinite well.

## Essay prompts

1. Derive Δn = ±1 from ladder algebra and from parity separately. What does each argument give that the other does not? Why do real overtone bands not refute the rule?
2. Eigenstates do not oscillate observably, superpositions do. Explain how classical oscillation emerges, and why equal spacing makes oscillator wavepackets special compared with other potentials.
3. Laser light is a coherent state, thermal light is not. Compare photon statistics, phase stability, and σ_x behaviour, and connect shot noise to a measurement limit in an instrument you might build.

## Solutions

1. m = 2 and m = 4. ⟨2| x |3⟩ = x_zp √3; ⟨4| x |3⟩ = x_zp √4 = 2 x_zp.
2. Each factor changes n by ±1; three factors give net Δn = ±1, ±3. So Δn = −3, −1, +1, +3, where final n stays nonnegative.
3. Absorption proportional to n + 1: factor 6. Emission proportional to n: from 5 versus 1, factor 5.
4. Δf ≈ 1/(2π τ) = 1/(2π × 0.010) ≈ 16 Hz. Doppler: Δf ≈ f v/c = 6 × 10¹³ × 500/(3 × 10⁸) = 1.0 × 10⁸ Hz. Doppler dominates by seven orders of magnitude. Cooling and collimation narrow lines in precision spectroscopy for this reason.
5. ⟨0| x |2⟩ = 0, so ⟨x⟩ = 0 at all times; no position oscillation. ⟨x²⟩ oscillates because x² connects Δn = 2, at frequency (E₂ − E₀)/(h/(2π)) = 2ω. The probability distribution breathes at 2ω without its centre moving.
6. |α| = √400 = 20. σ_n = 20, relative 5%. Relative fluctuation 1/|α| = 0.001 requires |α| = 1,000, ⟨n⟩ = 10⁶.
7. x² = x_zp² (a + a†)². (a + a†)² |2⟩ = a²|2⟩ + (a a† + a† a)|2⟩ + (a†)²|2⟩ = √2 |0⟩ + 5 |2⟩ + √12 |4⟩ = √2 |0⟩ + 5 |2⟩ + 2√3 |4⟩. States 0, 2, 4: Δn = −2, 0, +2.
8. ⟨x⟩ involves matrix elements between levels differing by 1; each adjacent pair has energy difference h f, phase rotation ω. No other frequencies enter. In a square well E_n proportional to n², adjacent spacings differ, wavepacket components dephase and shape disperses, reviving only at special times.

## Summary

Dipole coupling through x gives selection rule Δn = ±1, one spectral line at f, strength growing as n + 1 for absorption. Other operators give other rules; weak overtones measure anharmonicity. Eigenstates are stationary; superpositions of adjacent levels oscillate at ω. Coherent states, eigenstates of a, have Poisson statistics, minimum constant σ_x, and classical-like sinusoidal ⟨x⟩; they describe laser light and vibrational wavepackets alike.

**What you can now do:** predict allowed transitions for any polynomial coupling, estimate linewidths, and compute coherent-state photon statistics and shot noise.

Forward link: Topic 7 applies all of this to real molecules, where the parabola is only the bottom of a deeper, asymmetric well, and spectra show it.
