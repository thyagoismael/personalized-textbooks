# Topic 3 — Oscillating Perturbations: Absorption, Stimulated Emission, and Rabi Flopping

Shine a laser on atoms. Tune it across an atomic line and absorption peaks sharply at one frequency. Keep it exactly on resonance and raise the power, and something stranger happens: the excited-state population does not settle at half, it oscillates — up, down, up — as atoms absorb, then are driven to emit, then absorb again. This topic derives both behaviours from one sinusoidal perturbation. It is the physics inside every laser, maser, MRI scanner, and superconducting qubit gate.

## The sinusoidal perturbation and its two terms

Light, to a good approximation for atoms much smaller than the wavelength, acts as an oscillating electric field E(t) = E₀ cos(ωt) at the atom's position. The perturbation is H′(t) = −d·E(t) in the **electric dipole approximation**, where **d** is the atom's electric dipole operator, charge times position. Write the cosine as two exponentials: cos(ωt) = (exp(iωt) + exp(−iωt))/2. Each exponential, inserted into the first-order integral, produces its own sinc-squared peak.

One term peaks when ω ≈ ω_fi with E_f greater than E_i: the atom gains energy hω/(2π) from the field. That is **absorption**. The other peaks when ω ≈ −ω_fi, meaning E_f is lower than E_i by hω/(2π): the field stimulates the atom to drop and add its energy to the field, in phase with it. That is **stimulated emission**, the process Einstein predicted in 1917 and the one lasers amplify. Near either resonance, the non-resonant term oscillates rapidly and contributes negligibly; dropping it is the **rotating-wave approximation**, excellent whenever the coupling is weak compared with ω itself.

The symmetry matters. The same matrix element governs absorption upward and stimulated emission downward, with equal strength per atom. A field cannot preferentially excite atoms without also stimulating excited atoms to emit. Net absorption happens only because usually more atoms sit in the lower state. Reverse the populations — **population inversion** — and net stimulated emission wins: optical gain. Every laser is a machine for maintaining that inversion against this symmetry.

## Detuning and the resonance condition

Define the **detuning** Δ = ω − ω₀, where ω₀ = (E_upper − E_lower)/(h/(2π)) is the transition frequency. At Δ = 0 the drive is resonant. The first-order probability for absorption after time t is:

$$ P = (|H′_fi|²/(4(h/(2π))²)) · [sin²(Δt/2)/(Δ/2)²] $$

with H′_fi the amplitude of the oscillating matrix element. This is Topic 2's peak transplanted to frequency space: height growing as t² on resonance, width of order 2π/t in angular frequency. A long, weak, exactly tuned drive beats a short, strong, mistuned one. Frequency precision is a resource, purchasable with time.

## Beyond first order: Rabi oscillations

First-order theory fails once probability becomes appreciable, exactly the regime a strong resonant drive creates. Solving the two coupled amplitude equations exactly for a two-level system gives **Rabi oscillations**. Define the **Rabi frequency** Ω = |d_fi E₀|/(h/(2π)), where d_fi is the dipole matrix element between the levels. On resonance, starting in the lower state:

$$ P_upper(t) = sin²(Ωt/2) $$

Population flops fully between levels with period 2π/Ω. A pulse of duration t_π = π/Ω inverts the population completely: a **π pulse**. Half that, a **π/2 pulse**, creates an equal superposition — the standard first step of quantum algorithms and of Ramsey spectroscopy. Pulse area, Ω times t, is the control knob; intensity and duration trade against each other through it.

Off resonance, the oscillation speeds up and shrinks. The **generalized Rabi frequency** is Ω′ = √(Ω² + Δ²), and the maximum upper-state probability is Ω²/(Ω² + Δ²), less than 1. Detuning by Δ = Ω caps transfer at one half. Detuning by 3Ω caps it at one tenth. This formula is the design equation for every driven two-level device: choose Ω for speed, keep Δ small compared with Ω for completeness, and remember that larger Ω also couples unwanted neighbouring levels, which is why fast gates need pulse shaping.

Real systems also decay. Spontaneous emission (Topic 5) and dephasing damp the oscillations over a coherence time. Visible Rabi flopping therefore requires Ω large compared with decay rates: many flops before the state leaks away. The ratio Ω divided by decay rate is a figure of merit for qubit quality, atomic clocks, and laser gain media alike.

## Power broadening and saturation

A strong drive widens the resonance it acts on. The line's effective width grows from its natural width toward Ω as power rises: **power broadening**. Simultaneously the absorption saturates, because the drive equalizes populations faster than relaxation can restore the difference. A **saturation intensity** marks where stimulated rates rival decay. These effects set the operating point of laser amplifiers and the resolution limit of ordinary spectroscopy — and clever techniques such as saturated-absorption spectroscopy turn saturation itself into a tool for beating the Doppler width.

> **Misconception:** Stimulated emission is just spontaneous emission happening sooner. No. The emitted photon copies the stimulating field's direction, phase, and polarization. That copying is why laser light is coherent and why an amplifier preserves a signal instead of adding noise photons in random directions.

## Coherence time and the quality factor of a driven system

Rabi flopping is visible only while phase coherence survives. Two times govern this. **T₁** is the population lifetime of the upper state, set by spontaneous emission and other decay. **T₂** is the coherence time, how long a superposition keeps a definite phase; it cannot exceed 2T₁ and is usually shorter because fluctuating fields randomize phase without changing populations. The number of clean Rabi cycles is roughly ΩT₂/(2π). Atomic beams achieve thousands; room-temperature molecules in solution may manage less than one, which is why their spectroscopy is rate-equation physics, not flopping physics.

This gives a practical classification. If ΩT₂ is much greater than 1, treat the system coherently: pulses, phases, interference. If ΩT₂ is much less than 1, treat it with rates: absorption coefficients, saturation intensities, steady states. Most real devices sit somewhere between, and the density-matrix formalism interpolates. Before modelling any driven transition, estimate Ω, T₁, and T₂ and decide which regime you are in. That one decision prevents most qualitative errors in this subject.

## Check yourself

Which exponential term drives absorption, and which stimulated emission? Why are their strengths equal? What do π and π/2 pulses do? How does detuning change oscillation frequency and amplitude? Answer before calculating.

## Worked examples

**Example 1 — Rabi frequency and π pulse.** A transition has dipole matrix element d = 1.0×10⁻²⁹ C·m and the field amplitude is E₀ = 1.0×10³ V/m. Then Ω = dE₀/(h/(2π)) = 1.0×10⁻²⁶/1.055×10⁻³⁴ ≈ 9.5×10⁷ rad/s, about 15 MHz in ordinary frequency. The π-pulse time is π/Ω ≈ 33 ns. Double the field and the pulse halves.

**Example 2 — Detuned transfer.** Same Ω, detuning Δ = 2Ω. Maximum P_upper = Ω²/(Ω² + 4Ω²) = 0.20. Oscillation frequency Ω′ = √5 Ω ≈ 2.24Ω: faster, shallower flopping. No pulse duration fixes the 0.20 cap; only retuning does.

**Example 3 — MRI scale.** Protons in a 3.0 T scanner resonate near 128 MHz. A radio-frequency field B₁ = 10 μT gives Ω = γB₁ with γ = 2.675×10⁸ rad/(s·T), so Ω ≈ 2.68×10³ rad/s and t_π = π/Ω ≈ 1.2 ms. Clinical π/2 pulses near 0.6 ms match this estimate. The same two-level mathematics runs the scanner and the laser.

## Calculation exercises

1. Ω/(2π) = 5.0 MHz on resonance. Find the π-pulse and π/2-pulse durations.
2. A π pulse takes 20 ns. Find Ω and the field amplitude if d = 2.0×10⁻²⁹ C·m.
3. Detuning Δ = Ω. Find maximum P_upper and Ω′/Ω.
4. Starting in the upper state on resonance, write P_upper(t) and find its value at t = π/(2Ω).
5. A drive has Ω/(2π) = 1.0 MHz and the state decays with lifetime 10 μs. Roughly how many full Rabi cycles fit in one lifetime?
6. Intensity quadruples at fixed detuning zero. What happens to Ω and to t_π? (Ω scales with field amplitude, intensity with amplitude squared.)
7. Two levels are split by 2.0 eV; a neighbouring level sits 0.10 eV above the upper level. Why does raising Ω/(2π) toward 10¹³ Hz break the two-level model?
8. A pulse of area Ωt = π/3 acts on resonance from the lower state. Find P_upper.

## Essay prompts

1. Explain why a laser needs population inversion, starting from the equality of absorption and stimulated-emission strengths.
2. Pulse area is the control knob for a qubit gate. Discuss the trade-off between gate speed, detuning sensitivity, and coupling to unwanted levels.
3. Contrast stimulated and spontaneous emission in direction, phase, and usefulness for amplification.

## Solutions

1. Ω = 2π × 5.0×10⁶ ≈ 3.14×10⁷ rad/s. t_π = π/Ω = 0.10 μs; t_π/2 = 0.050 μs.
2. Ω = π/(2.0×10⁻⁸) ≈ 1.57×10⁸ rad/s. E₀ = Ω(h/(2π))/d = 1.57×10⁸ × 1.055×10⁻³⁴/2.0×10⁻²⁹ ≈ 8.3×10² V/m.
3. P_max = 1/2; Ω′ = √2 Ω ≈ 1.41Ω.
4. P_upper = cos²(Ωt/2); at t = π/(2Ω), cos²(π/4) = 0.50.
5. Period 1.0 μs, so about 10 cycles per lifetime.
6. Amplitude doubles, Ω doubles, t_π halves.
7. Ω comparable to the neighbouring level's detuning (0.10 eV corresponds to about 2.4×10¹³ Hz) means the drive couples that level too; two-level truncation fails.
8. P = sin²(π/6) = 0.25.

Essay guidance: (1) Equal per-atom rates mean net direction is set by population difference. (2) Larger Ω: faster gates, more tolerance of Δ, more leakage to neighbours. (3) Stimulated copies the field; spontaneous is random in direction and phase.

## Numbers to remember

Optical dipole Rabi frequencies: megahertz to gigahertz for focused laser beams on allowed transitions. Microwave qubit drives: Ω/(2π) near 10–50 MHz, π pulses of 10–50 ns. MRI: Ω/(2π) near hundreds of hertz to kilohertz, pulses near milliseconds. Detuning equal to Ω halves maximum transfer; detuning of 3Ω cuts it to a tenth. Pulse area π inverts, π/2 superposes, 2π returns. If you remember the pulse-area ladder and the detuning cap formula, you can design or critique any driven two-level protocol at the level of first estimates.

## Summary

A sinusoidal perturbation drives absorption upward and stimulated emission downward with equal strength, resonantly when ω matches the Bohr frequency. Exactly solved, a driven two-level system flops at the Rabi frequency Ω; pulse area controls the final state, detuning caps and quickens the flop, and decay damps it.

**What you can now do:** compute Rabi frequencies, pulse durations, and detuned transfer limits for lasers, MRI, and qubits. Next, Topic 4 asks what happens when final states form a continuum — and finds a constant transition rate.
