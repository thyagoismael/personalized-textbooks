# 7. Complex Amplitude in Waves and Oscillations

Two loudspeakers play the same tone. Stand in one spot and the sound is loud; move half a wavelength and it nearly vanishes. Nothing about either speaker changed — only the relative phase of the two waves at your ears. Waves add by phase, and complex amplitude is the bookkeeping that makes phase addition arithmetic instead of trigonometry. This topic extends the phasor of Topic 3 from time alone to space and time together: a traveling wave gets a complex amplitude, superposition becomes complex addition, and damping, resonance, and interference all become statements about complex numbers.

## The complex traveling wave

A wave traveling in the +x direction with amplitude A, wavelength λ, and frequency f can be written

y(x, t) = A cos(kx − ωt + φ),

where ω = 2πf is angular frequency and k = 2π/λ is the **wavenumber** (radians per meter). The combination kx − ωt is the phase; points of constant phase satisfy x = (ω/k)t + constant, moving at phase velocity v = ω/k = fλ. Check: f = 10 Hz, λ = 0.5 m gives k = 2π/0.5 ≈ 12.57 rad/m, ω = 20π ≈ 62.83 rad/s, v = 5 m/s = fλ. Consistent.

The complex form is Re[Ã e^(i(kx − ωt))], with complex amplitude Ã = A e^(iφ). Note the sign convention: physics often writes e^(i(kx − ωt)); engineering phasors in Topic 3 used e^(iωt) with spatial dependence e^(−ikx) for a forward wave. Both describe the same real wave; the conventions are conjugates of each other. Pick one per calculation and state it. Here we keep Topic 3's time convention where convenient and flag the wave convention explicitly — mixing them flips phase signs and is a perennial source of errors when reading across fields.

Derivatives become multiplication, as before: ∂/∂t brings down −iω (in e^(i(kx−ωt)) convention) and ∂/∂x brings down ik. The wave equation ∂²y/∂t² = v² ∂²y/∂x² becomes −ω² = −v²k², i.e. ω = vk: the **dispersion relation** for nondispersive waves, derived in one line. For dispersive media — water waves, waveguides, plasmas — ω is a nonlinear function of k, and complex amplitude still works frequency by frequency. Group velocity dω/dk, the speed of energy and information, comes from that relation. The method survives because linearity lets each frequency be treated independently.

## Superposition and interference

Add two waves of the same frequency and wavelength at a point, differing only in phase: complex amplitudes add. This is Topic 3's phasor addition with spatial phase included. Two equal amplitudes A with phase difference Δφ give resultant amplitude 2A|cos(Δφ/2)|. In phase (Δφ = 0): 2A, intensity (proportional to amplitude squared) 4 times single. Opposite phase (Δφ = π): zero. At Δφ = 60°: amplitude 2A cos30° = 1.732A, intensity 3 times single. Energy is not created or destroyed; it is redistributed in space — loud where constructive, quiet where destructive, average unchanged.

Path difference converts to phase difference: Δφ = k Δx = 2π Δx/λ. A path difference of λ/2 gives Δφ = π: cancellation, the quiet spot between speakers. For sound at 343 m/s and f = 686 Hz, λ = 0.5 m, so moving 0.25 m can take you from loud to quiet — which matches experience with pure tones and explains why interference effects are obvious for sound and microwaves (λ in centimeters) but need precision optics for light (λ ≈ 500 nm).

Worked example. Two sources emit amplitude 3 (arbitrary units) at a point where their phases are 0° and 90°. Complex amplitudes: 3 and 3i. Sum 3 + 3i, modulus 3√2 ≈ 4.24, phase 45°. Intensity proportional to 18, versus 9 for one source: doubled, not quadrupled. Check with formula: 2A|cos(Δφ/2)| = 6cos45° = 4.24. Matches.

Standing waves are superposition of counter-propagating waves: A cos(kx − ωt) + A cos(kx + ωt) = 2A cos(kx) cos(ωt). In complex form the spatial part becomes a real standing pattern cos(kx) with nodes where cos(kx) = 0. A guitar string fixed at both ends supports only wavelengths fitting an integer number of half-wavelengths in its length — the boundary conditions select discrete k, hence discrete frequencies, hence musical pitch. Complex amplitude does not change that conclusion; it makes the algebra of combining reflections at boundaries systematic, via reflection coefficients that are generally complex when the boundary absorbs energy.

> **Misconception:** "If two waves cancel at a point, their energy vanished, violating conservation." Wrong. Cancellation is local. The energy appears elsewhere as enhanced amplitude, and in steady state the sources themselves do different amounts of work depending on the interference pattern they sit in. Intensity averages over space to the sum of individual intensities for incoherent or spatially averaged cases. Local zero, global conservation — both true.

## Damped oscillations: complex frequency

A damped oscillator obeys x″ + 2γx′ + ω₀²x = 0, with γ the damping coefficient and ω₀ the natural frequency. Try x = Re[Ã e^(st)] with complex s. Substitution gives s² + 2γs + ω₀² = 0, so s = −γ ± i√(ω₀² − γ²) when γ < ω₀ (underdamped). The real part −γ gives exponential decay e^(−γt); the imaginary part is the oscillation frequency ω_d = √(ω₀² − γ²), slightly below ω₀. One complex number s encodes decay and oscillation together. This is Topic 6's pole language: s values are poles of the system's response, left half-plane means decay.

Numbers: ω₀ = 10 rad/s, γ = 2 /s. Then ω_d = √(100 − 4) = √96 ≈ 9.80 rad/s. Amplitude decays as e^(−2t); after t = 0.5 s, factor e^(−1) ≈ 0.368. After one period T = 2π/9.80 ≈ 0.641 s, factor e^(−2·0.641) = e^(−1.282) ≈ 0.277. The **quality factor** Q = ω₀/(2γ) = 2.5 here; high Q means many oscillations before decay (a tuning fork, Q in the thousands; a car suspension, Q near or below 1, deliberately). If γ > ω₀ the roots s are both real and negative: overdamped, no oscillation, slow return. At γ = ω₀, critical damping: fastest return without overshoot — the design target for door closers, instrument needles, and suspension tuning where overshoot is the enemy.

Worked check of decay arithmetic: x(t) = e^(−0.2t) cos(5t) (γ = 0.2, ω_d = 5). At t = 2 s: e^(−0.4) ≈ 0.670, cos(10 rad) = cos(10 − 2π) = cos(3.717) ≈ −0.839. Product ≈ −0.562. Without damping cos(10) alone would be −0.839; damping shrank the magnitude, sign unchanged. Plausible.

## Driven oscillation and resonance

Drive the oscillator with force F₀ cos ωt. Steady-state response is sinusoidal at drive frequency ω, with complex amplitude obtained by algebra exactly as in circuits: substitute x = Re[X̃ e^(iωt)] (Topic 3 convention), derivatives bring iω, and

(ω₀² − ω² + 2iγω) X̃ = F₀/m.

So X̃ = (F₀/m)/(ω₀² − ω² + 2iγω). The denominator is a complex number whose modulus controls response amplitude and whose angle controls phase lag. At ω = ω₀ the denominator is purely imaginary, 2iγω₀: response lags force by 90°, amplitude (F₀/m)/(2γω₀) = Q × static deflection (F₀/(mω₀²)). With Q = 50, resonant amplitude is 50 times the static sag under the same force — why bridges, machine mounts, and wine glasses fear resonance, and why damping (raising γ, lowering Q) is the standard defense. Well below resonance, response is in phase with force (stiffness-controlled). Well above, response is 180° out of phase (mass-controlled): push right, displacement is left, because inertia dominates. The phase transitions smoothly through 90° at resonance. Every statement in this paragraph has an exact circuit analogue in Topic 8, with voltage, current, inductance, and capacitance playing the roles of force, velocity, mass, and compliance.

## Exercises

1. A wave has f = 440 Hz in air (v = 343 m/s). Find λ, k, ω, and the phase difference between points 0.195 m apart.
2. Two waves of amplitude 4 arrive with phase difference 120°. Find resultant amplitude and intensity relative to one wave.
3. Write the complex amplitude (e^(i(kx−ωt)) convention) for y = 2 cos(kx − ωt − 30°), and the real wave at x = 0 as a function of t.
4. An oscillator has ω₀ = 20 rad/s, γ = 1 /s. Find ω_d, Q, decay factor after 1 s, and number of periods for amplitude to fall to 1/e.
5. Critical damping: ω₀ = 5 rad/s. What γ gives critical damping, and what Q does that correspond to? Describe the motion.
6. Driven oscillator, Q = 20, static deflection under F₀ is 1 mm. Estimate resonant amplitude. At what phase lag? What happens to amplitude if damping doubles?
7. Standing wave: string length 0.65 m, wave speed 260 m/s. Find fundamental frequency and wavelength. (Half-wavelength fits the length.)
8. Path difference between two 100 MHz radio signals (v = 3×10⁸ m/s) is 0.75 m. Find λ and phase difference; constructive or destructive?

## Solutions

1. λ = 343/440 ≈ 0.780 m. k = 2π/0.780 ≈ 8.06 rad/m. ω = 2π·440 ≈ 2765 rad/s. Δφ = kΔx = 8.06 · 0.195 ≈ 1.57 rad = 90°. Quarter wavelength apart, as 0.195 ≈ λ/4.
2. Resultant = 2·4·|cos60°| = 4. Intensity proportional to 16, same as one wave (16). Two sources, no net gain at that point — energy went elsewhere.
3. Ã = 2e^(−iπ/6) = √3 − i ≈ 1.732 − i. At x = 0: y = 2 cos(−ωt − 30°) = 2 cos(ωt + 30°), using cos evenness. Note the sign flip in phase when converting conventions — exactly the trap flagged in the text.
4. ω_d = √(400 − 1) ≈ 19.97 rad/s. Q = 20/2 = 10. Decay after 1 s: e^(−1) ≈ 0.368. Period T ≈ 2π/19.97 ≈ 0.315 s. Time to 1/e is 1/γ = 1 s, which is about 3.18 periods. (Q/π ≈ 3.18 periods to 1/e amplitude — a useful relation.)
5. γ = ω₀ = 5 /s. Q = ω₀/(2γ) = 0.5. Fastest return to equilibrium without oscillation or overshoot.
6. Resonant amplitude ≈ Q × 1 mm = 20 mm. Phase lag 90°. Doubling damping halves Q to 10, resonant amplitude ≈ 10 mm. Damping is the lever; stiffness and mass set where resonance is, damping sets how bad it is.
7. λ₁ = 2L = 1.30 m. f₁ = v/λ = 260/1.30 = 200 Hz.
8. λ = 3×10⁸/10⁸ = 3 m. Δφ = 2π · 0.75/3 = π/2 = 90°. Neither fully constructive nor destructive; resultant amplitude √2 times single (for equal amplitudes). Quarter-wave path difference is the quadrature condition used in antenna arrays.

## Essay prompts

1. Interference redistributes energy rather than destroying it. Explain where the energy goes in the two-speaker quiet spot, and why the sources' power draw can depend on the interference pattern.
2. One complex number s = −γ + iω_d encodes decay and oscillation. Why is this more than notation — what calculations become algebra instead of differential equations because of it?
3. Resonance is both a tool (radio tuning, musical instruments, MRI) and a hazard (bridges, machinery). Explain, using Q and phase, what distinguishes the two cases and what design choices move a system from one to the other.

## Summary

Waves y = Re[Ã e^(i(kx−ωt))] superpose by adding complex amplitudes; phase difference Δφ = kΔx decides interference, resultant 2A|cos(Δφ/2)| for equal waves. Damped oscillation has complex s = −γ ± iω_d; Q = ω₀/(2γ). Driven response is one complex division; at resonance amplitude is Q times static, phase lag 90°.

**What you can now do:** compute k, ω, λ, phase differences; add waves by complex amplitude; analyze damped and driven oscillators including Q and resonance; recognize pole language for stability.

**Forward link:** Topic 8 applies the identical machinery to AC circuits and signals, where impedance is the complex denominator and filters are resonance by design.
