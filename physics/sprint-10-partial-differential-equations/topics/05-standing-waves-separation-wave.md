# 5. Standing Waves and Separation for the Wave Equation

A guitar string fixed at both ends does not send a pulse off to infinity; the pulse reflects back and forth so fast that what you see is a standing pattern: fixed nodes, swinging antinodes, a definite pitch. Separation of variables, the same machine as Topic 3, extracts those patterns and frequencies. The only change: the time ODE oscillates instead of decaying. That one sign difference — second derivative in t instead of first — is the difference between a hot rod forgetting and a string remembering.

## The problem and separation

String 0 ≤ x ≤ L, fixed ends, initial shape f, initial velocity g:

uₜₜ = c²uₓₓ, u(0, t) = u(L, t) = 0, u(x, 0) = f(x), uₜ(x, 0) = g(x).

Try u = X(x)T(t): X T″ = c²X″T, so T″/(c²T) = X″/X = −λ, giving

X″ + λX = 0, X(0) = X(L) = 0; T″ + c²λT = 0.

The spatial problem is identical to Topic 3: λₙ = (nπ/L)², Xₙ = sin(nπx/L), n = 1, 2, 3, …. The time ODE is a harmonic oscillator: Tₙ″ + (nπc/L)²Tₙ = 0, so

Tₙ(t) = Aₙ cos(ωₙt) + Bₙ sin(ωₙt), with angular frequency ωₙ = nπc/L.

Mode n: uₙ = sin(nπx/L)[Aₙcos(ωₙt) + Bₙsin(ωₙt)]. Verify: ∂ₜₜuₙ = −ωₙ²uₙ; ∂ₓₓuₙ = −(nπ/L)²uₙ; c²∂ₓₓuₙ = −c²(nπ/L)²uₙ = −ωₙ²uₙ. Equal. Ends vanish. Correct.

## Frequencies and superposition

Ordinary frequency (cycles per second) of mode n: νₙ = ωₙ/(2π) = nc/(2L). Fundamental ν₁ = c/(2L): half a wavelength fits the string, λ₁ = 2L. Overtones are exact integer multiples — harmonics — which is why strings sound musical. Superpose all modes:

u(x, t) = Σₙ₌₁^∞ sin(nπx/L)[Aₙcos(ωₙt) + Bₙsin(ωₙt)].

Fit ICs. At t = 0: f(x) = Σ Aₙ sin(nπx/L), so Aₙ = (2/L)∫₀^L f(x) sin(nπx/L)dx. Differentiate in t, set t = 0: g(x) = Σ Bₙωₙ sin(nπx/L), so Bₙ = (2/(Lωₙ))∫₀^L g(x) sin(nπx/L)dx. Two ICs, two sets of coefficients. Compare heat: one IC, one set. The counting rule of Topic 1 in action.

Nodes of mode n: sin(nπx/L) = 0 at x = 0, L/n, 2L/n, …, L. Antinodes midway. A player touching the string lightly at L/2 kills odd modes (they move there) and leaves even modes: the harmonic chime. Touching at L/3 leaves multiples of 3. This is applied eigenvalue theory, done by ear for centuries.

## Worked example 1: plucked string, triangular shape

Pluck at centre: f(x) = h·(2x/L) for x ≤ L/2, h·2(1 − x/L) for x ≥ L/2; g = 0 so all Bₙ = 0. Fourier sine coefficients (standard integral): Aₙ = (8h/(n²π²)) sin(nπ/2). So A₁ = 8h/π² ≈ 0.81h, A₂ = 0, A₃ = −8h/(9π²) ≈ −0.09h, A₅ = 8h/(25π²) ≈ 0.032h. Only odd harmonics, amplitudes falling as 1/n². Sound: strong fundamental, mellow. Pluck near the bridge instead and high harmonics strengthen: brighter, thinner tone. The mathematics of tone colour is coefficient decay. Check t = 0, x = L/2: Σ Aₙ sin(nπ/2) = (8h/π²)(1 + 1/9 + 1/25 + …) = (8h/π²)(π²/8) = h. Correct. Energy: each mode's energy is constant in time (no damping); total energy is conserved, unlike heat where the analogue decays. Limiting check: as t varies, u(L/2, t) oscillates, returning to h at t = 2L/c (one period of fundamental, all odd harmonics back in phase). The string exactly repeats with period 2L/c.

## Worked example 2: struck string and numbers

Guitar: L = 0.65 m, c = 265 m/s (Topic 4). ν₁ = 265/1.3 ≈ 204 Hz, near G♯3 (208 Hz). To tune down to E2 = 82.4 Hz at same L, need c = 2Lν = 107 m/s, so T/μ = c² ≈ 11,450; with T = 70 N, μ ≈ 0.0061 kg/m — a wound bass string, heavier, exactly as built. Alternatively keep the string and lengthen: bass guitars and pianos do both. Check scaling: ν ∝ (1/L)√(T/μ). Halve L (fret at octave): double frequency. Quadruple T: double frequency, which is why tuning pegs need fine control and strings break before reaching an octave up by tension alone.

> **Misconception:** "Higher modes die out like in the heat equation, leaving the fundamental." In the ideal wave equation nothing dies: mode amplitudes are constant forever. Real strings do lose high harmonics faster, but that is damping and air radiation — physics added to the model, not in uₜₜ = c²uₓₓ. If your solution decays, you solved the wrong equation or added damping deliberately.

## Other end conditions

Free ends uₓ(0, t) = uₓ(L, t) = 0: eigenfunctions cos(nπx/L), n = 0, 1, 2, …, including rigid translation n = 0 (ω₀ = 0, T₀ = A₀ + B₀t: the whole string drifting, Newton's first law). One fixed, one free: sin((n − 1/2)πx/L)-type modes, frequencies (2n − 1)c/(4L): odd harmonics only, like a clarinet (closed-open air column) versus a flute (open-open, all harmonics). Boundary conditions choose the instrument's voice. Same PDE, different spectra.

Resonance warning: drive the string (or a bridge, or a building) periodically near some νₙ and amplitude grows until damping or nonlinearity stops it. Eigenfrequencies are where structures are vulnerable; engineers compute them first and keep excitation away, or add damping. Topic 8 returns to this.


## Energy and amplitude checks

A useful habit: after writing a modal solution, ask where the energy is. For a single mode released from rest, at t = 0 the string is maximally displaced and momentarily still: all energy is potential, stored in stretching against tension, proportional to ∫(uₓ)²dx. A quarter period later the string passes through flat with maximum speed: all kinetic, proportional to ∫(uₜ)²dx. Exercise 4 shows the sum is constant. For many modes, total energy is the sum of modal energies — orthogonality kills cross terms — so you can audit a solution mode by mode. If a numerical simulation of an undamped string loses energy, the numerics added damping; if it gains, instability. The same audit applies to heat in reverse: there, a quadratic quantity decays monotonically, and a simulation that gains it is wrong. Knowing which quantity your PDE conserves or dissipates is the cheapest correctness check available, cheaper than refining a mesh. It also explains mode amplitudes in plucking: the pluck does work against tension, and the energy lands mostly in the fundamental because Aₙ falls as 1/n² while modal energy scales as ωₙ²Aₙ², giving 1/n² energy decay — check: ωₙ ∝ n, so ωₙ²Aₙ² ∝ n²/n⁴ = 1/n². Most energy in mode 1, most sound at the fundamental. Consistent.

## Exercises

1. L = 1 m, c = 100 m/s. Fundamental and third harmonic frequencies? Period of fundamental?
2. f(x) = sin(πx/L) + (1/2)sin(3πx/L), g = 0. Write u(x, t). At what t does the shape first repeat exactly?
3. g(x) = sin(2πx/L), f = 0, L = π, c = 1. Find u. (ω₂ = 2.)
4. Show mode energy is constant: for uₙ = sin(nπx/L)cos(ωₙt), compute ∫₀^L [(uₜ)² + c²(uₓ)²]dx up to constants and show t-independence. Use ∫₀^L sin² = ∫₀^L cos² = L/2.
5. A string's fundamental is 110 Hz (A2). Touching at L/4, which harmonics survive and what pitch dominates?
6. Fixed-free string L = 0.5 m, c = 340 m/s (air column model). First three frequencies.
7. Verify u = sin(3πx/L)sin(3πct/L) satisfies PDE and BCs, and give its ICs.
8. Estimate c for a steel piano wire: T = 800 N, μ = 0.01 kg/m. With L = 0.4 m, fundamental?

## Solutions

1. ν₁ = c/(2L) = 50 Hz; ν₃ = 150 Hz; period 0.02 s.
2. u = sin(πx/L)cos(πct/L) + (1/2)sin(3πx/L)cos(3πct/L). Both cosines return to 1 when πct/L = 2π, t = 2L/c. (At t = L/c both are −1: shape inverted, not repeated.)
3. Aₙ = 0. B₂ = (2/(πω₂))∫₀^π sin²(2x)dx = (2/(2π))(π/2) = 1/2. u = (1/2)sin(2x)sin(2t). Check uₜ(x,0) = (1/2)sin(2x)·2 = sin(2x) = g. Correct.
4. uₜ = −ωₙ sin(nπx/L)sin(ωₙt); uₓ = (nπ/L)cos(nπx/L)cos(ωₙt). Integral = ωₙ²(L/2)sin²(ωₙt) + c²(nπ/L)²(L/2)cos²(ωₙt). Since ωₙ = nπc/L, both coefficients equal ωₙ²L/2, sum = ωₙ²L/2, constant. Kinetic and potential energy trade places; total fixed.
5. Modes with a node at L/4: sin(nπ/4) = 0 requires n multiple of 4. Surviving: 4, 8, 12, … Dominant pitch 4 × 110 = 440 Hz (A4), two octaves up.
6. Frequencies (2n − 1)c/(4L) = (2n − 1)×170: 170, 510, 850 Hz. Odd harmonics of 170.
7. ∂ₜₜu = −(3πc/L)²u; ∂ₓₓu = −(3π/L)²u; c²∂ₓₓu = ∂ₜₜu. Ends: sin 0 = sin 3π = 0. ICs: u(x, 0) = 0; uₜ(x, 0) = (3πc/L)sin(3πx/L).
8. c = √(800/0.01) = √80,000 ≈ 283 m/s. ν₁ = 283/0.8 ≈ 354 Hz. Real pianos: bass strings are wound (raise μ) and long; treble strings short. Scaling ν ∝ √(T/μ)/L governs the whole instrument layout.

## Essay prompts

1. Heat modes decay, wave modes persist. Trace this to the order in t and to reversibility. What physical ingredient, added to the wave equation, makes it irreversible, and what does it do to mode amplitudes?
2. Explain harmonics and tone colour to a musician using pluck position. Why does plucking at the centre remove even harmonics?
3. A bridge designer fears resonance. Explain in plain terms what an eigenfrequency is, why driving near it is dangerous, and two design responses.

## Summary

Separation for the wave equation gives the same spatial eigenfunctions sin(nπx/L) as heat, but time factors cos(ωₙt), sin(ωₙt) with ωₙ = nπc/L. Frequencies νₙ = nc/(2L) are harmonics. Two ICs fix two coefficient sets via Fourier integrals. Energy per mode is conserved; BCs select which harmonics exist.

What you can now do: solve the fixed-string problem for given f and g, compute frequencies from T, μ, L, and predict nodes, harmonics, and resonance risks.

Forward link: Topic 6 drops time entirely — Laplace's equation, the steady state both heat and wave problems revolve around.
