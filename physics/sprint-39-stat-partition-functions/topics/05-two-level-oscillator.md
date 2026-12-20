# Topic 5 — Two-Level and Oscillator Partition Functions

Two model systems carry most of statistical mechanics on their backs. The two-level system — a spin in a magnetic field, an impurity that is either occupied or not, a molecule in one of two conformations — shows saturation and the Schottky heat-capacity peak. The harmonic oscillator — a vibrating bond, a lattice mode, a trapped ion — shows freeze-out and the crossover to classical equipartition. Master these two Z calculations and most textbook systems become variations: count the levels, sum the geometric series, differentiate.

## The two-level system

Levels E₀ = 0 and E₁ = ε > 0, each non-degenerate. Then

Z = 1 + e^(−βε),  U = ε/(e^(βε) + 1),  C_V = k(βε)² e^(βε)/(e^(βε) + 1)².

A symmetric choice, levels at −ε/2 and +ε/2 (natural for a spin with magnetic moment in a field), gives Z = 2 cosh(βε/2) and U = −(ε/2) tanh(βε/2). Same physics, shifted zero; probabilities identical. Recognise both forms on sight.

Behaviour: at kT far below ε, U ≈ εe^(−βε), exponentially small — excitation is frozen out. At kT far above ε, populations equalise, U saturates at ε/2, and C_V falls as k(βε)²/4 toward zero: a bounded spectrum cannot keep absorbing energy. Between the regimes C_V peaks at βε ≈ 2.40, i.e. T ≈ 0.42ε/k, with peak height C_V ≈ 0.44k per system. This is the **Schottky anomaly**. Its fingerprint — a bump in C_V(T) that falls on both sides — diagnoses two-level-like degrees of freedom in real materials: tunnelling defects in glasses, nuclear spins, crystal-field-split ions. Fitting the peak position measures ε; fitting its height counts how many such systems are present. That is a complete spectroscopic method from a heat-capacity curve.

For N independent two-level systems, multiply U and C_V by N and Z = (1 + e^(−βε))^N. A mole of them peaks at C_V = 0.44R ≈ 3.7 J/(mol·K) — modest beside lattice heat capacities, which is why Schottky bumps hide unless the lattice background is small, typically at low T.

## The quantum harmonic oscillator

A one-dimensional oscillator of angular frequency ω has levels E_n = (n + 1/2)ħω for n = 0, 1, 2, …, where ħ = h/(2π) = 1.055 × 10⁻³⁴ J·s. The partition function is a geometric series. With x = βħω,

Z = Σ_{n=0}^∞ e^(−x(n+1/2)) = e^(−x/2)/(1 − e^(−x)).

Differentiating, U = ħω[1/2 + 1/(e^(βħω) − 1)] and C_V = k(βħω)² e^(βħω)/(e^(βħω) − 1)². The mean excitation number ⟨n⟩ = 1/(e^(βħω) − 1) is the Planck factor, which returns in quantum statistics (next sprint) for photons and phonons. The 1/2 term is zero-point energy: present in U, absent from C_V because it does not change with T. If the zero is set at the ground state, Z = 1/(1 − e^(−x)) and U loses the ħω/2; C_V and probabilities are unchanged. State your convention when quoting U.

Limits carry the physics. High T (kT far above ħω): ⟨n⟩ ≈ kT/(ħω), U ≈ kT, C_V ≈ k. This is equipartition: (1/2)kT kinetic plus (1/2)kT potential. Low T (kT far below ħω): ⟨n⟩ ≈ e^(−βħω), U → ħω/2, C_V ≈ k(βħω)²e^(−βħω) → 0 exponentially. The oscillator freezes out when thermal energy cannot pay for one quantum. The crossover temperature θ = ħω/k is the characteristic temperature of the mode: molecular vibrations have θ of 1000–5000 K, so at 300 K they are frozen and contribute almost nothing to gas heat capacities — which is why air has C_V = (5/2)R (translation plus rotation) and not more. Lattice vibrations in a solid have a spectrum of θ up to the Debye temperature, a few hundred kelvin for many metals, so solids approach Dulong–Petit C_V = 3R per mole of atoms at room temperature: three oscillators per atom, each contributing k.

The Einstein model of a solid makes this concrete: N atoms, 3N independent oscillators all at one frequency ω_E. Then C_V = 3Nk (θ_E/T)² e^(θ_E/T)/(e^(θ_E/T) − 1)². It captures freeze-out and the high-T plateau, but falls exponentially at low T where real solids fall as T³, because real lattices have low-frequency modes the single-frequency model lacks. Knowing where a model fails, and why, is part of using it: Einstein for estimates above ~θ_E/3, Debye when low-T accuracy matters.

> **Misconception:** "Equipartition always gives (1/2)kT per quadratic term." Equipartition is the high-temperature limit kT far above the level spacing. At 300 K it fails completely for molecular vibration (spacing ~0.1–0.5 eV against kT = 0.026 eV) and for electronic excitation. Check ħω against kT before counting degrees of freedom.

> **Misconception:** "Zero-point energy can be extracted by cooling." Cooling removes thermal excitation ⟨n⟩ → 0 but leaves ħω/2 untouched; it is the ground-state energy, not a store of available work. C_V correctly ignores it.

## Worked checks

**Check 1 — oscillator at βħω = 1.** ⟨n⟩ = 1/(e − 1) = 0.582. U = ħω(0.5 + 0.582) = 1.082ħω, against classical kT = ħω (since βħω = 1 means kT = ħω) plus zero-point 0.5ħω would naively give 1.5ħω; quantum U is lower because the first quantum is only partly populated. C_V = k × e/(e − 1)² = k × 2.718/2.952 = 0.921k, already 92% of classical. Heat capacity converges faster than U; remember which quantity an experiment measures.

**Check 2 — vibration freeze-out.** A bond with ħω = 0.20 eV at 300 K: βħω = 7.72, ⟨n⟩ ≈ e^(−7.72) = 4.4 × 10⁻⁴, C_V/k ≈ (7.72)² × 4.4 × 10⁻⁴ = 0.026. Negligible, as claimed for air. At 2000 K, kT = 0.172 eV, βħω = 1.16, C_V/k = (1.16)²e^1.16/(e^1.16 − 1)² = 1.35 × 3.19/4.79 = 0.90. In a flame or engine cylinder the vibration is nearly classical and gas heat capacities rise — combustion calculations that use room-temperature C_p underpredict temperatures reached... precisely, they overpredict flame temperature by ignoring this extra energy sink. Numbers, not adjectives.

**Check 3 — Schottky peak location.** ε = 0.010 eV two-level systems: peak at T = 0.42 × 0.010 eV/k. Since kT = 0.0259 eV at 300 K, ε/k = 116 K, peak T ≈ 49 K, height 0.44k per system. If a material shows a C_V bump of 0.44 J/(mol·K) near 49 K, roughly 0.44/3.7 ≈ 12% of a mole of such systems per mole of material is present. Position gives ε, height gives count: the promised spectroscopy.

## Calculation exercises

1. Two-level system, βε = 2.4. Compute U/ε and C_V/k, and confirm C_V is near its maximum 0.44k.
2. Spin levels at −ε/2, +ε/2 with βε = 2. Compute Z = 2 cosh(1), U/ε, and the probability of the lower level. Compare with levels 0, ε at the same βε.
3. Oscillator with βħω = 2. Compute ⟨n⟩, U/(ħω), and C_V/k.
4. Oscillator with θ = ħω/k = 1000 K. Compute C_V/k at T = 300 K and at T = 1000 K.
5. Einstein solid, θ_E = 300 K, one mole of atoms. Compute C_V at 300 K and at 100 K, in J/(mol·K). Compare with Dulong–Petit 3R = 24.9.
6. A gas molecule has one vibrational mode, θ = 3000 K. Estimate its vibrational C_V contribution per mole at 300 K and at 1500 K.
7. N = 10²⁰ two-level systems, ε = 0.050 eV. At the Schottky peak temperature, compute total C_V in J/K and U in joules.
8. Show that for βħω far below 1, oscillator C_V approaches k, by expanding or by evaluating at βħω = 0.1 numerically.

## Essay prompts

1. Explain to a shopkeeper why heating a gas does not excite molecular vibrations at room temperature but does in a flame, using the idea of paying for one quantum with thermal energy.
2. A C_V(T) curve shows a bump that falls at high T. Argue why this diagnoses a bounded spectrum, and what you would measure to count the systems responsible.
3. Einstein's solid model is wrong at low T yet was a triumph. What did it get right that classical physics missed, and what microscopic ingredient fixes the low-T failure?

## Solutions

1. U/ε = 1/(e^2.4 + 1) = 1/12.02 = 0.0832. C_V/k = (2.4)²e^2.4/(e^2.4 + 1)² = 5.76 × 11.02/144.5 = 0.439. Yes, essentially the 0.44k maximum.
2. Z = 2 cosh(1) = 3.086. U = −(ε/2) tanh(1) = −0.381ε. Lower probability = e¹/3.086 = 0.881. Levels 0, ε at βε = 2: p₀ = 0.881, U = 0.119ε. Probabilities match; U differs by the ε/2 zero shift, as it must.
3. ⟨n⟩ = 1/(e² − 1) = 1/6.389 = 0.157. U = ħω(0.5 + 0.157) = 0.657ħω. C_V/k = 4e²/(e² − 1)² = 4 × 7.389/40.8 = 0.724.
4. T = 300 K: βħω = θ/T = 3.33, C_V/k = (3.33)²e^3.33/(e^3.33 − 1)² = 11.1 × 28.0/729 = 0.426. T = 1000 K: βħω = 1, C_V/k = 0.921 (Check 1).
5. At 300 K, θ_E/T = 1: C_V = 3R × 0.921 = 23.0 J/(mol·K). At 100 K, θ_E/T = 3: factor = 9e³/(e³ − 1)² = 9 × 20.1/364 = 0.497, C_V = 12.4 J/(mol·K). Half the Dulong–Petit value already at θ_E/3; real solids fall more slowly (T³ tail).
6. At 300 K: βħω = 10, C_V/k ≈ 100e^(−10) = 0.0045, per mole 0.038 J/(mol·K), negligible. At 1500 K: βħω = 2, C_V/k = 0.724, per mole 6.0 J/(mol·K). Vibration matters in combustion, not at the bench.
7. Peak T = 0.42ε/k; ε/k = 0.050/0.0259 × 300 = 579 K, so T ≈ 243 K. C_V = 0.44Nk = 0.44 × 10²⁰ × 1.381 × 10⁻²³ = 6.1 × 10⁻⁴ J/K. U = 0.0832Nε = 0.0832 × 10²⁰ × 0.050 × 1.602 × 10⁻¹⁹ = 6.7 × 10⁻² J.
8. At x = 0.1: C_V/k = x²e^x/(e^x − 1)² = 0.01 × 1.105/(0.1052)² = 0.01105/0.01107 = 0.998. Essentially k, confirming equipartition as the small-x limit.

## Summary

Two-level: Z = 1 + e^(−βε), U saturates at ε/2, C_V peaks at 0.44k near T = 0.42ε/k (Schottky anomaly) and falls on both sides because the spectrum is bounded. Oscillator: Z = e^(−βħω/2)/(1 − e^(−βħω)), ⟨n⟩ = 1/(e^(βħω) − 1), C_V rises from exponential freeze-out to the classical k when kT exceeds ħω; three oscillators per atom give Dulong–Petit 3R. You can now compute U and C_V for both models, locate freeze-out and Schottky features, and judge when equipartition applies. Forward: Topic 6 builds the ideal gas from its partition function and recovers pressure, energy, entropy, and chemical potential in one pass.
