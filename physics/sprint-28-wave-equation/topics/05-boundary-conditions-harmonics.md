# 5. Boundary Conditions and Harmonics

A piano string 1.2 m long does not sound at just any pitch. It sounds at one fundamental pitch plus overtones at exact multiples, and nothing in between rings. The restriction comes entirely from the ends: they cannot move. Boundary conditions turn the continuous wave equation into a discrete set of allowed patterns — eigenvalues, in the language of the linear algebra and PDE sprints. This topic derives the harmonic series for strings and pipes, because the same logic later quantizes atoms, selects laser modes, and sizes organ pipes and antenna elements.

## Fixed–fixed string

String from x = 0 to x = L, both ends fixed: y(0, t) = 0 and y(L, t) = 0 for all t. These are **Dirichlet boundary conditions**: value prescribed. Seek standing solutions y = X(x)cos(ωt) (separation of variables from the PDE sprint). Wave equation gives X′′ + k²X = 0 with k = ω/v, so X = C sin(kx) + D cos(kx). Condition at x = 0 forces D = 0. Condition at x = L forces sin(kL) = 0, so

$$kL = nπ, \quad n = 1, 2, 3, …$$

Hence allowed wave numbers k_n = nπ/L, wavelengths λ_n = 2L/n, frequencies

$$f_n = n v/(2L) = n f_1, \quad f_1 = v/(2L)$$

**Fundamental** n = 1: half a wavelength fits, one antinode at centre. **Harmonics** (overtones) n = 2, 3, …: n half-wavelengths fit, n segments, n − 1 interior nodes. n = 0 gives y = 0 everywhere, trivial, discarded. Negative n duplicates positive. Discreteness is not imposed by hand; it falls out of sin(kL) = 0. Only patterns that vanish at both ends survive; all others would require the ends to move.

Mode shapes: X_n(x) = sin(nπx/L). General motion is a sum over modes, coefficients set by initial shape — Fourier sine series, exactly the earlier sprint. Pluck position controls coefficients: pluck at centre excites odd harmonics strongly, even weakly, giving hollow tone; pluck near bridge excites many high harmonics, bright tone. Timbre is Fourier coefficients you can hear.

Worked example 1. Violin A string L = 0.328 m, f₁ = 440 Hz. v = 2Lf₁ = 289 m/s. Harmonics: 880, 1320, 1760 Hz, … Finger shortening string to 0.246 m (three-quarter length) raises f₁ to 440 × 0.328/0.246 = 587 Hz, D5. Pitch is inverse length: halve length, double frequency, one octave. Fret spacing on a guitar follows this: each semitone multiplies frequency by 2^(1/12) ≈ 1.059, so each fret shortens string by that factor — frets crowd toward the bridge geometrically.

Worked example 2. String L = 0.65 m, μ = 0.0027 kg/m, tension 55 N (Topic 2's A string). v = √(55/0.0027) = 143 m/s, f₁ = 143/1.30 = 110 Hz. Correct. To tune up to 123.5 Hz (B), tension must rise by (123.5/110)² = 1.26, to about 69 N. Tuning pegs work on tension, frequency follows square root: small turns, noticeable pitch.

## Free end and mixed boundaries

A **free end** cannot exert transverse force, so slope vanishes: ∂y/∂x = 0 there. This is a **Neumann boundary condition**: derivative prescribed. A string fixed at x = 0, free at x = L (ring sliding on a rod): X = C sin(kx), condition X′(L) = Ck cos(kL) = 0 gives kL = π/2, 3π/2, 5π/2, …, so

$$f_n = (2n − 1) v/(4L), \quad n = 1, 2, 3, …$$

Only odd multiples of fundamental v/(4L): quarter wavelength fits in L for the fundamental, node at fixed end, antinode at free end. Free–free string (both ends slope zero): X = C cos(kx), kL = nπ, f_n = nv/(2L) including n = 0 rigid translation. Same frequencies as fixed–fixed, shapes shifted by quarter wavelength. Boundary type sets the series; length and v set the scale.

> **Misconception:** "Harmonics are a property of the string material." No: they are a property of confinement. Same string, different end conditions, different series — odd-only for fixed–free, all integers for fixed–fixed. Material enters only through v = √(F_T/μ). An unconfined infinite string has continuous frequencies; confinement quantizes. Remember this when quantum mechanics quantizes energy: same logical move, different equation.

## Pipes: pressure versus displacement

Sound in a pipe: track pressure variation p or air displacement ξ. At a **closed end**, air cannot move: displacement node, pressure antinode (pressure swings max as air piles up). At an **open end**, pressure stays near atmospheric: pressure node, displacement antinode. Confusing p and ξ swaps nodes and antinodes; state which variable you mean.

Open–open pipe (flute, organ flue pipe): pressure nodes both ends, like fixed–fixed for p: f_n = nv/(2L), all harmonics, v = 343 m/s. Closed–open pipe (clarinet, stopped organ pipe): f_n = (2n − 1)v/(4L), odd harmonics only — clarinet's hollow timbre is this series, and it overblows a twelfth (×3) instead of an octave (×2). End correction: open end antinode sits slightly outside pipe, effective length L + 0.6r per open end, r pipe radius. Precision organ building lives on such corrections.

Worked example 3. Open pipe L = 0.50 m: f₁ = 343/1.00 = 343 Hz. Closed pipe same L: f₁ = 343/2.00 = 172 Hz, next 515 Hz (×3), then 858 Hz (×5). Same tube, cap one end, pitch drops an octave and even harmonics vanish. Check with a bottle: blow across top (closed–open, short L) gives low-ish tone; longer bottle, lower tone, f ∝ 1/L.

Worked example 4. Organ pipe for 32 Hz (low C region): open pipe L = v/(2f) = 343/64 = 5.36 m. Closed pipe needs half that, 2.68 m, which is why stopped pipes save space and timber. Cathedral organ pipes are architecture because λ at low frequency is metres.

## Mode orthogonality and energy

Modes sin(nπx/L) are orthogonal: integral of product of different modes over [0, L] is zero. Therefore total energy is sum of mode energies, no cross terms, and coefficients extract by projection — Fourier again. Practically: exciting one harmonic does not drain into another in the ideal linear model. Real strings couple modes weakly through bridge and nonlinearity, which is part of why piano tone evolves after the hammer strike.

Damping differs per mode: high harmonics usually decay faster (air loss, internal friction), so tone mellows with time. A spectrum taken at strike versus one second later shows high n shrinking. Synthesis of realistic instrument tones is largely: correct f_n, correct initial coefficients, correct per-mode decay.

A practical check ties the series together. Measure f₁, then predict where nodes must lie for each harmonic and verify by touching the string there: the harmonic whose node you touch survives, others die. That experiment, doable on any guitar in a minute, tests boundary conditions, mode shapes, and superposition at once. It also shows why bridge and nut must be hard, well-defined endpoints: a soft, fuzzy boundary shifts effective L, detunes harmonics unevenly, and dulls tone by absorbing high modes first. Instrument making is boundary engineering as much as woodwork.

## Exercises

1. String L = 0.80 m, v = 240 m/s, fixed–fixed. f₁, f₂, f₃, λ₁, λ₃?
2. Same string fixed–free. First three frequencies?
3. Guitar string f₁ = 82.4 Hz (low E), L = 0.65 m. v? μ if tension 70 N?
4. Open pipe f₁ = 256 Hz. Length? Closed pipe same f₁: length?
5. Clarinet-like pipe L = 0.60 m, v = 343 m/s. First three resonances.
6. Finger stops string at 2/3 length. Frequency ratio and musical interval name if you know it.
7. String fixed–fixed, mode n = 5, L = 1.2 m. Interior nodes count and positions; antinode count.
8. Pipe radius 0.030 m, open–open, physical L = 0.40 m. Effective length with 0.6r each end, and f₁. Compare ignoring correction.

## Solutions

1. f₁ = 240/1.60 = 150 Hz, f₂ = 300 Hz, f₃ = 450 Hz. λ₁ = 1.60 m, λ₃ = 0.533 m.
2. f = (2n − 1)v/(4L) = (2n − 1) × 75 Hz: 75, 225, 375 Hz.
3. v = 2Lf₁ = 107 m/s. μ = 70/107² ≈ 0.0061 kg/m.
4. Open: L = 343/(2 × 256) = 0.670 m. Closed: L = 343/(4 × 256) = 0.335 m.
5. f₁ = 343/(4 × 0.60) = 143 Hz, then 429 Hz, 715 Hz (odd multiples).
6. f ∝ 1/L, ratio 3/2 = 1.5, a perfect fifth.
7. Interior nodes n − 1 = 4, at x = 0.24, 0.48, 0.72, 0.96 m. Antinodes 5.
8. L_eff = 0.40 + 2 × 0.018 = 0.436 m. f₁ = 343/(0.872) = 393 Hz. Ignoring correction: 429 Hz, about 9% sharp — more than a semitone, so correction matters.

## Essay prompts

1. Derive the fixed–fixed series from boundary conditions, explaining why n = 0 and non-integer n are excluded. Where does discreteness come from physically?
2. Clarinet versus flute: explain timbre and overblowing difference from boundary conditions alone.
3. "Confinement quantizes." Give two non-musical examples and state what is confined and what becomes discrete in each.

## Summary

Boundary conditions select discrete modes: fixed–fixed f_n = nv/(2L), fixed–free odd series (2n − 1)v/(4L), pipes analogous with pressure/displacement care. Mode shapes are sines/cosines; general motion is their Fourier sum; timbre is coefficients plus decay.

What you can now do: compute harmonic series for strings and pipes, size a pipe or string for a target pitch, predict node positions, and explain odd-only series.

Forward link: Topic 6 asks what happens at a boundary that is neither fixed nor free — reflection and transmission coefficients (wave-equation).
