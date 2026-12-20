# Topic 2 — The Constant Perturbation and the Resonance Peak

Switch on a steady electric field across a gas discharge tube at t = 0 and leave it on. Intuition says transitions should accumulate steadily. The mathematics says something sharper: probability flows mainly into final states whose energy is very close to the initial energy, within a window that narrows as time passes. That narrowing window is the seed of energy conservation in transitions, and of Fermi's golden rule in Topic 4.

## Setting up the switched-on perturbation

Take H′ constant in time for t greater than 0, zero before. "Constant" means the operator does not oscillate; a static field, a sudden change in a potential, a fixed coupling to another system. The matrix element H′_fi is then a constant number, and the first-order integral from Topic 1 can be done exactly:

$$ c_f(t) = H′_fi (1 − exp(iω_fi t))/((h/(2π)) ω_fi) $$

Squaring gives the **transition probability**:

$$ P(i → f) = |H′_fi|² · [4 sin²(ω_fi t/2)] / [(h/(2π))² ω_fi²] $$

Rewrite with the energy mismatch ΔE = E_f − E_i = (h/(2π)) ω_fi. Then P = |H′_fi|² · 4 sin²(ΔE t/(2(h/(2π))))/(ΔE)². Every feature of the physics is visible in this one expression: strength through |H′_fi|², resonance through the denominator, time through the sine.

## Reading the sinc-squared peak

Plot P against ΔE at fixed t. The function is a central peak at ΔE = 0 with smaller side lobes, the **sinc-squared** shape familiar from single-slit diffraction. The central maximum has height |H′_fi|² t²/(h/(2π))², growing as t². Its first zeros sit at ΔE = ±2π(h/(2π))/t = ±h/t, so the **width** of the peak is of order h/t. Height grows as t², width shrinks as 1/t, so the area under the peak grows as t. Hold that sentence; Topic 4 turns area growth into a constant rate.

At exact resonance, ΔE = 0, probability grows quadratically, P = (|H′_fi| t/(h/(2π)))². Off resonance, P oscillates between zero and a maximum 4|H′_fi|²/(ΔE)² and never grows. The system sloshes a little probability back and forth and keeps it. Only near-resonant final states collect probability permanently. This is the quantum version of pushing a swing: pushes timed with the natural period accumulate; mistimed pushes cancel.

Numbers make the width concrete. After t = 1.0 ns, h/t ≈ 4.14×10⁻⁶ eV. Only final states within a few micro-electronvolts of the initial energy receive appreciable probability. After 1.0 μs the window is a thousand times narrower. Long interaction, sharp energy selection. Short interaction, broad acceptance. This is the **energy-time uncertainty** relation in action: ΔE · t is of order h, not as a measurement disturbance, but as the width of states a finite-duration perturbation can reach.

## Sudden versus adiabatic switching

Real perturbations do not switch instantly. How the switch happens changes the answer. A **sudden** switch, fast compared with h/|ΔE| for the levels involved, projects the old state onto the new eigenstates: the system finds itself in a superposition and then oscillates. An **adiabatic** switch, slow on that timescale, lets the state follow the changing eigenstate continuously and end in the corresponding new eigenstate with no transitions, provided no levels cross. The **adiabatic theorem** formalizes this: slow enough change, no jumps.

Engineering uses both limits daily. A qubit gate pulse is shaped to be fast enough to rotate the state but slow enough not to excite higher levels — it lives deliberately between sudden and adiabatic. A power supply ramped slowly avoids exciting resonances in a filter. A lightning strike is sudden for almost everything it couples to, which is why it excites such a broad spectrum of responses.

> **Misconception:** Energy conservation forbids transitions unless ΔE is exactly zero, so the peak should be infinitely narrow immediately. No. At finite time the peak has width h/t; exact conservation emerges only as t grows. Short pulses genuinely populate a band of final energies.

## When the final state is one discrete level

If f is a single discrete level exactly degenerate with i, first-order P grows as t² without bound, which must fail once P approaches 1. The exact solution for two coupled degenerate levels is oscillation: probability swings fully between the levels at frequency 2|H′_fi|/(h/(2π)). This is the same mathematics as a classical coupled pendulum pair and as neutrino oscillation. First-order theory is the small-time tangent to that oscillation. Recognizing when you have left its domain is a core skill: if your computed P exceeds roughly 0.1, switch methods.

## Worked scale: how sharp is sharp?

Put numbers on the narrowing peak for a laboratory case. A perturbation acts for 1.0 ms, a long time for an atom. The peak width h/t is about 4.1×10⁻¹² eV, a frequency width near 1.0 kHz. That is the scale of atomic-clock interrogation: millisecond-to-second coherent interaction buys kilohertz-to-hertz spectral resolution. Shorten the interaction to 1.0 ns, typical of a fast electronic switch, and the width balloons to about 4.1×10⁻⁶ eV, near 1.0 GHz. The same coupling that is surgically selective in a clock is a blunt instrument in a gigahertz circuit, exciting a band of states whether the designer wants it or not. Choosing interaction time is choosing spectral resolution; there is no way around the trade, only engineering to live inside it.

The side lobes deserve a glance too. They hold a small fraction of total probability at detunings several times h/t, falling as 1/(ΔE)². In precision work they cause off-resonant excitation of neighbouring lines and must be suppressed by shaping the switch-on smoothly instead of abruptly. A Gaussian-shaped pulse has no side lobes at all, which is why qubit control and NMR use shaped pulses. Abrupt switching is mathematically convenient and experimentally crude; the sinc-squared tails are the price.

## Check yourself

State the peak height, width, and area scaling with t. Explain why off-resonant probability does not accumulate. Distinguish sudden from adiabatic switching with the timescale h/|ΔE|. These three answers carry into every later topic.

## Worked examples

**Example 1 — Resonant growth.** |H′_fi| = 1.0×10⁻⁶ eV, ΔE = 0, t = 0.10 μs. P = (|H′|t/(h/(2π)))². With h/(2π) = 6.582×10⁻¹⁶ eV·s, |H′|t/(h/(2π)) = (1.0×10⁻⁶ × 1.0×10⁻⁷)/6.582×10⁻¹⁶ ≈ 0.152. P ≈ 0.023. First order is still acceptable.

**Example 2 — Off-resonance ceiling.** Same coupling, but ΔE = 1.0×10⁻⁴ eV. Maximum P = 4|H′|²/(ΔE)² = 4×10⁻¹²/10⁻⁸ = 4×10⁻⁴. However long you wait, probability never exceeds 0.04 percent. Detuning by 100 times the coupling suppresses transfer by about 10⁴.

**Example 3 — Pulse bandwidth.** A laser pulse lasts 100 fs. Its energy width is of order h/t = 4.136×10⁻¹⁵ eV·s / 1.0×10⁻¹³ s ≈ 0.041 eV. Such a pulse cannot selectively excite two levels separated by 0.010 eV; it covers both. Selectivity requires longer pulses. This trade-off governs spectroscopy and qubit control alike.

## Calculation exercises

1. |H′_fi| = 3.0×10⁻⁷ eV, ΔE = 0. Find P after 0.50 μs. Is first order trustworthy?
2. Find the first zero of P as a function of ΔE for t = 2.0 ns, in eV.
3. A perturbation acts for 10 ps. Estimate the energy width h/t in eV and the corresponding frequency width in Hz.
4. Off resonance, ΔE = 5|H′_fi|. Find the maximum transition probability.
5. Two degenerate levels are coupled by |H′| = 2.0×10⁻⁶ eV. Find the full oscillation period of probability transfer.
6. A pulse of duration 1.0 ps must resolve levels 0.020 eV apart. Is it short or long enough? Justify with h/t.
7. At resonance P = 0.010 after time t. How much longer until first-order theory predicts P = 0.10? Comment on validity.
8. A switch takes 1.0 ns; relevant level spacing is 1.0×10⁻⁹ eV. Sudden or adiabatic? Compare with h/|ΔE|.

## Essay prompts

1. Explain how energy conservation in transitions emerges from the sinc-squared peak as time grows, rather than being imposed.
2. Compare sudden and adiabatic switching in one engineered system of your choice, with timescales.
3. Why does a short laser pulse necessarily have a broad spectrum? Connect pulse duration, the peak width h/t, and selective excitation.

## Solutions

1. |H′|t/(h/(2π)) = (3.0×10⁻⁷ × 5.0×10⁻⁷)/6.582×10⁻¹⁶ ≈ 0.228; P ≈ 0.052. Acceptable, borderline.
2. ΔE = h/t = 4.136×10⁻¹⁵/2.0×10⁻⁹ ≈ 2.07×10⁻⁶ eV.
3. h/t ≈ 4.14×10⁻⁴ eV; frequency width 1/t = 1.0×10¹¹ Hz.
4. P_max = 4/(5²) = 0.16.
5. Angular frequency 2|H′|/(h/(2π)) = 2×2.0×10⁻⁶/6.582×10⁻¹⁶ ≈ 6.08×10⁹ rad/s; period = 2π/ω ≈ 1.03 ns.
6. h/t ≈ 4.14×10⁻³ eV, smaller than 0.020 eV, so the pulse is long enough to resolve them.
7. P grows as t², so time must grow by factor √10 ≈ 3.16. At P = 0.10 first order is already straining; treat as estimate only.
8. h/|ΔE| = 4.136×10⁻¹⁵/1.0×10⁻⁹ ≈ 4.1 μs. The 1.0 ns switch is far faster: sudden.

Essay guidance: (1) Peak width shrinks as 1/t while height grows as t²; only ΔE near 0 keeps accumulating. (2) Any system with a stated switching time versus h/ΔE. (3) Finite duration means the perturbation contains a spread of frequencies of order 1/t.

## Numbers to remember

Width h/t: 1 ns of interaction selects energies to about 4×10⁻⁶ eV; 1 μs to about 4×10⁻⁹ eV; 1 s to about 4×10⁻¹⁵ eV, near 1 Hz. Peak probability at resonance grows as (|H′|t/(h/(2π)))² until it approaches unity, where oscillation replaces growth. Off-resonance ceiling is 4|H′|²/(ΔE)². These three scalings answer most estimation questions in this topic without any integral: given a coupling, a detuning, and a duration, you can state the regime and the size of the effect in one line each. Practise until the reflex is automatic, because later topics assume it.

## Summary

A constant perturbation switched on at t = 0 gives a sinc-squared transition probability peaked at ΔE = 0, height growing as t², width shrinking as h/t, area growing as t. Off-resonant transfer oscillates and stays small. Sudden and adiabatic switching are the fast and slow limits set by h/|ΔE|.

**What you can now do:** compute resonant and off-resonant probabilities, estimate pulse bandwidths, and classify switching regimes. Next, Topic 3 makes the perturbation oscillate — light itself — and finds absorption, stimulated emission, and Rabi flopping.
