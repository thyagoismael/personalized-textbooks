# 7. From Discrete Modes to Continuous Media

A guitar string looks continuous, but at atomic scale it is a chain of coupled oscillators — Topic 5 with N around 10²³. Its musical modes, though, are the smooth low-j modes of that chain, and they obey a simpler law than the chain formula: frequencies in exact harmonic ratio 1:2:3:... This topic takes the limit N large, spacing small, and watches discrete modes become standing waves, the chain equation become the wave equation, and a new concept appear that no finite chain quite has: a wave that travels, carrying energy without carrying matter. Everything in the coming wave sprints — sound, light, water waves — is this limit with different restoring physics.

## The chain in the continuum limit

Chain of Topic 5: masses m spaced a apart, springs k, fixed ends, total length L = (N+1)a. Mode j has shape sin(njπ/(N+1)); writing position x = na, shape is sin(jπx/L): a standing wave with j half-wavelengths in L, wavelength λ_j = 2L/j. Define the **wavenumber** q = 2π/λ (radians of phase per metre; note q, not k, to avoid clashing with spring stiffness). For mode j, q_j = jπ/L.

Frequency from Topic 5: ω_j = 2√(k/m) sin(jπ/(2(N+1))) = 2√(k/m) sin(q_j a/2). For low modes, q_j a is small (wavelength long compared with spacing), sin(u) ≈ u, and

$$\omega_j \approx 2\sqrt{k/m}\,(q_j a/2) = a\sqrt{k/m}\ q_j$$

So ω = c q with **wave speed** c = a√(k/m). Frequency proportional to wavenumber, hence to mode index j: harmonics. For a real string, k and m per spacing translate to tension T and mass per unit length μ, giving c = √(T/μ), derived properly in the wave-equation sprint. The chain already contains it: stiffer coupling or lighter masses, faster waves.

The exact relation ω(q) = 2√(k/m) |sin(qa/2)| is the **dispersion relation**: frequency as a function of wavenumber. Definitions: a medium is **dispersive** if wave speed ω/q depends on q (different wavelengths travel at different speeds, so pulses spread out); **non-dispersive** if ω = cq exactly. The chain is dispersive at short wavelengths: as q approaches π/a (wavelength 2a, the zigzag mode), ω saturates at 2√(k/m) and the slope dω/dq, the **group velocity** at which energy and signals travel, falls to zero. Short waves on a chain barely propagate; they are almost local rattling. Real crystals behave exactly this way for lattice vibrations (phonons), with a maximum frequency and zero group velocity at the zone edge. The continuum string is the idealisation where a → 0, the cutoff runs off to infinity, and ω = cq for all q you care about.

## The wave equation as a limit

The chain equation m x_n'' = k(x_{n+1} − 2x_n + x_{n−1}). Divide by m, write displacement as a field y(x, t) sampled at x = na. The bracket divided by a² tends to the second spatial derivative ∂²y/∂x². With c² = ka²/m:

$$\frac{\partial^2 y}{\partial t^2} = c^2 \frac{\partial^2 y}{\partial x^2}$$

This is the **wave equation**, the subject of the next sprint. Its standing-wave solutions sin(qx)cos(ωt) with ω = cq are the continuum normal modes; its travelling solutions f(x − ct) and g(x + ct) are new-looking but are just superpositions of many standing modes with coordinated phases — or, on an infinite chain, modes of a ring taken to large N. A plucked string's initial triangular shape decomposes into harmonic modes with amplitudes falling as 1/j² (pluck position selecting which vanish, Topic 5), and the sum of those modes, each oscillating at its own frequency, reconstructs the travelling kinks you see in slow-motion footage. Modes and waves are two descriptions of one system: modes for finite, bounded systems and resonance; travelling waves for energy transport and signals.

Mode counting also changes character. A finite chain has N modes and a maximum frequency. A continuum string has infinitely many modes, frequencies unbounded — an artefact of the idealisation, harmless because real excitation and damping kill high modes, and because atoms restore the cutoff at q ~ π/a. In three dimensions, counting modes below a frequency becomes counting states, the road to blackbody radiation and Debye's theory of heat capacity. The humble chain is carrying a lot of physics.

## Worked check 1: guitar string numbers

String length L = 0.65 m, fundamental f₁ = 82.4 Hz (low E). Wave speed c = 2L f₁ = 2 × 0.65 × 82.4 ≈ 107 m/s. Harmonics: 165, 247, 330 Hz, and so on, while the string is ideal. Tension: if μ = 0.0060 kg/m (6 g per metre, a wound string), T = μc² = 0.0060 × 107² ≈ 69 N, about 7 kg of pull — realistic. Wavelength of fundamental λ₁ = 1.30 m, twice the string, as the mode shape demands. Compare sound in air, 343 m/s: the string's wave is slower because tension is modest and mass per length is large; the sound you hear is air's wave at the same frequency, longer wavelength, driven by the string and soundboard.

## Worked check 2: when discreteness shows

Chain with a = 0.010 m, √(k/m) = 100 rad/s, so c = a√(k/m) = 1.0 m/s and ω_max = 200 rad/s. A mode with wavelength λ = 0.040 m (four spacings) has q = 2π/0.040 = 157 rad/m, qa/2 = 0.785 rad. Exact ω = 200 sin(0.785) = 200 × 0.707 = 141 rad/s. Continuum prediction ω = cq = 157 rad/s, 11% high. Phase speed ω/q = 0.90 m/s instead of 1.0; group velocity c cos(qa/2) = 0.71 m/s. At λ = 0.20 m (twenty spacings), qa/2 = 0.157, sin ≈ 0.156, error under 0.5%. Rule: continuum theory is trustworthy when wavelength exceeds roughly ten spacings; below that, discreteness — dispersion — is measurable. For sound in air, spacing is molecular, so continuum holds to ultrasonic frequencies; for lattice vibrations, it fails exactly where the interesting physics is.

> **Misconception:** "Standing waves and travelling waves are different phenomena, so a string's vibration is not really modes once it looks like travelling kinks." Same system, same equation, two bases. Any motion is exactly a sum of modes and also exactly a sum of left- and right-travelling waves. Choose modes for resonance and spectra, travelling waves for pulses, reflection, and energy flow. Refusing one description is like refusing Cartesian coordinates because polar exist.

## Exercises

Calculation (solutions at the end):

1. String L = 0.50 m, c = 100 m/s. Find f₁, f₂, f₃ and λ₁, λ₂, λ₃.
2. Chain a = 0.020 m, k = 200 N/m, m = 0.020 kg. Find c and ω_max.
3. For Exercise 2, exact ω at λ = 0.080 m versus continuum cq. Percentage error?
4. Violin string f₁ = 440 Hz, L = 0.33 m. Find c. If μ = 0.00060 kg/m, find tension.
5. Mode j = 4 of a string L = 1.0 m: wavelength, wavenumber, number of interior nodes, node positions.
6. Chain dispersion: at what q is group velocity zero, and what wavelength is that in units of a?
7. Estimate the highest lattice vibration frequency for a crystal with a = 3×10⁻¹⁰ m and sound speed c = 5000 m/s, using ω_max = 2c/a. Convert to f.
8. A pluck at L/3 suppresses which harmonics? (Mode shape sin(jπx/L) at x = L/3.)

Essay:

1. Explain dispersion to a musician: why do the high harmonics of a real piano string run slightly sharp (inharmonicity), and why does that matter for tuning octaves? Connect to stiffness adding a q-dependent term.
2. Why does a pulse on a dispersive chain spread out, while a pulse on an ideal string keeps its shape? Use group velocity depending on q.
3. Counting modes: argue qualitatively why a 3D solid's heat capacity falls at low temperature (fewer modes thermally excited), using mode frequencies and a cutoff. No formulas beyond this topic needed.

### Solutions

1. f_j = j c/(2L) = 100, 200, 300 Hz. λ_j = 2L/j = 1.0, 0.50, 0.33 m.
2. √(k/m) = √10000 = 100 rad/s. c = 0.020 × 100 = 2.0 m/s. ω_max = 200 rad/s.
3. q = 2π/0.080 = 78.5 rad/m. qa/2 = 0.785. Exact ω = 200 sin(0.785) = 141 rad/s. Continuum cq = 157 rad/s. Error about 11% high.
4. c = 2Lf₁ = 2 × 0.33 × 440 = 290 m/s. T = μc² = 0.00060 × 84100 ≈ 50 N.
5. λ = 2L/4 = 0.50 m. q = 2π/0.50 = 12.6 rad/m. Interior nodes: 3, at x = 0.25, 0.50, 0.75 m.
6. Group velocity dω/dq = c cos(qa/2) = 0 at qa/2 = π/2, q = π/a, λ = 2a: the zigzag mode, energy does not propagate.
7. ω_max = 2 × 5000/(3×10⁻¹⁰) = 3.3×10¹³ rad/s. f = ω/(2π) ≈ 5.3×10¹² Hz, far infrared. Real lattice frequencies are indeed around 10¹³ Hz.
8. sin(jπ/3) = 0 when j is a multiple of 3: harmonics 3, 6, 9, ... suppressed.

## Summary

A long chain's low modes become standing waves sin(jπx/L) with ω = cq, c = a√(k/m); the exact dispersion ω = 2√(k/m)|sin(qa/2)| shows discreteness at short wavelengths, a maximum frequency, and group velocity falling to zero at λ = 2a. The chain equation limits to the wave equation. You can now move between mode and wave descriptions and judge when continuum theory is safe. Forward: Topic 8 applies modes to molecules and engineering structures; the next sprint derives the wave equation and travelling waves properly.
