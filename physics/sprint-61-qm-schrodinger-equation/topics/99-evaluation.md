# Evaluation — PHYS-061 The Schrödinger Equation

Sprint UUID: 3ceea318-3083-4638-9786-51b90e5f99bf

This evaluation is fed back: your answers are the only feedback that adapts future material, so show working even when unsure. A wrong answer with visible steps locates the exact gap. A blank locates nothing. Rules: no solutions are given in this PDF; use h = 6.626 × 10⁻³⁴ J·s, h/(2π) = 1.055 × 10⁻³⁴ J·s, electron mass 9.11 × 10⁻³¹ kg, 1 eV = 1.602 × 10⁻¹⁹ J, hc = 1240 eV·nm unless stated otherwise. State assumptions, check units, and check limiting cases. Submit answers with the sprint UUID above, matching the QR code and UUID printed on the sprint cover, so grading attaches to PHYS-061 and not to another sprint.

## How to present answers

Write each answer as: given quantities, equation chosen, substitution with units, result, and one check. Checks include units, limiting case, symmetry, normalization, uncertainty bound, or comparison with a known scale such as hydrogen 13.6 eV, box electron at 1 nm giving 0.38 eV, thermal energy 0.026 eV, or visible photon 1.6–3.1 eV. If a result falls far from every relevant scale, suspect factor of 2π, eV-to-joule conversion, or h versus h/(2π) before suspecting new physics. Those three errors account for most numerical failures in this subject.

Constants discipline: h = 6.626 × 10⁻³⁴ J·s. h/(2π) = 1.055 × 10⁻³⁴ J·s. Ratio is 6.283, not a rounding difference. Wavelength λ = h/p uses h. Momentum operator and phase e^(−iEt/(h/(2π))) use h/(2π). Box energy n²h²/(8mL²) uses h. Uncertainty ΔxΔp ≥ h/(4π) uses h divided by 4π. State which constant each formula needs. Graders can forgive arithmetic slips with visible method. Silent constant swaps hide the gap this evaluation exists to find.

Time guidance: calculation questions are designed for roughly fifteen minutes each with working shown, essays twenty minutes each. If one question consumes far longer, mark the exact step where progress stopped, move on, and return later. That mark is feedback. It tells the next sprint whether to add complex-number practice, integral practice, operator drills, or scale-estimation exercises. Do not erase failed attempts. Cross out, label the error if found, and continue. Process evidence is part of the answer.

Notation: φ for spatial eigenfunctions, ψ for full time-dependent state, ⟨A⟩ for expectation, ΔA for standard deviation, A_op for operators. Define any other symbol you introduce. A correct number with undefined symbols cannot be checked and earns less trust than a slightly wrong number with clear method. Engineering communication is part of the skill being evaluated.

Scale benchmarks to use as checks, from sprint: electron in 1 nm box E₁ near 0.38 eV; hydrogen ground −13.6 eV, size near 0.05 nm; thermal kT 0.026 eV at 300 K; visible photons 1.6–3.1 eV, 780–400 nm; tunnelling decay length near 0.11 nm for 3 eV barrier; atomic phase frequencies near 10¹⁵–10¹⁶ rad/s; macroscopic uncertainty utterly negligible. If an answer contradicts benchmark order of magnitude, recheck conversion and constant choice. Benchmarks are not memorisation decoration. They are error-detection instruments, same role as checking a circuit voltage against supply rail before trusting a meter reading.

## Calculation questions

1. ψ = A sin(2πx/L) on 0 ≤ x ≤ L, zero outside, L = 2.0 nm. Normalize, give A with units, and find probability in 0 ≤ x ≤ L/2 and in L/4 ≤ x ≤ 3L/4.
2. ψ = A e^(−|x|/a), a = 0.050 nm. Normalize over all x and find probability |x| ≤ a. Hint: integral of e^(−2|x|/a) over all x equals a.
3. Free electron, k = 8.0 × 10⁹ m⁻¹. Find p, E in eV, wavelength, phase velocity, and group velocity. Verify E = p²/(2m).
4. Apply p_op and H_op (V = 0) to ψ = A cos(kx) and ψ = A e^(ikx). State for each whether it is a momentum eigenfunction, an energy eigenfunction, and the eigenvalues where they exist.
5. Compute [x_op, p_op] ψ for general ψ, showing each step. Then prove no state has exact x and exact p simultaneously.
6. State ψ = (3φ₁ + 4φ₂)/5, orthonormal eigenfunctions, E₁ = 0.38 eV, E₂ = 1.51 eV. Find outcome probabilities, ⟨E⟩, ΔE, and |ψ|² oscillation frequency in Hz.
7. Electron confined Δx = 0.20 nm. Find minimum Δp, Δv, and kinetic scale (Δp)²/(2m) in eV. Repeat Δv estimate for a 1.0 g object with Δx = 1.0 μm and comment on classicality.
8. Box state n = 1, L = 1.0 nm electron. Given ⟨x⟩ = L/2, Δx = 0.181L, Δp = π(h/(2π))/L, compute ΔxΔp in units of h/(2π) and compare with uncertainty minimum. Also compute E₁ from Δp.
9. Stationary state E = −1.51 eV, superposition partner E = −3.4 eV. Write time factors, find beat frequency and photon wavelength for transition between them.
10. Electron E = 2.0 eV meets barrier region V = 6.0 eV. Find decay constant κ and decay length. Estimate factor by which |φ|² falls across 0.50 nm of barrier, using e^(−2κd).
11. Electron in box L = 0.50 nm. Find E₁, E₂, E₃, gap E₃ − E₂, and emitted wavelength for E₃ → E₂. Then find L that makes E₁ = 13.6 eV.
12. Gaussian packet electron Δx₀ = 5.0 nm, ⟨p⟩ corresponding to v = 1.0 × 10⁶ m/s. Find minimum Δp, Δv, spreading time scale 2m(Δx₀)²/(h/(2π)), and Δx after 1.0 ns free flight. State packet centre position after 1.0 ns if it starts at 0.

## Essay questions

1. A student says ψ is a physical wave of smeared charge and uncertainty is instrument crudeness. Correct both claims with the Born rule, commutator, and one numerical uncertainty estimate. State what ψ does predict.
2. Derive separation of variables for time-independent V, define stationary state, and explain why stationary states do not radiate while superpositions do, using beat frequencies and hydrogen numbers.
3. Compare free particle, infinite box, and finite well: spectra discrete or continuous, ground energy, behaviour outside the region, and one real system each models well and one it models badly.
4. Outline the working method for a new V(x) from stating the problem to checking the answer, including symmetry, conservation, approximation choice, and three explicit checks. Apply it briefly to a quantum dot.

## Self-report

Answer briefly and honestly. This section is not graded for correctness. It adapts the next sprint.

1. Which topic was hardest, and at what exact step did you get stuck, if anywhere?
2. Which results can you write from memory: Born rule, time-dependent equation, p_op, commutator, expectation formula, uncertainty bound, time-independent equation, box energies? Mark each solid, shaky, or absent.
3. Did complex numbers, integrals, or units cause errors? Give one example.
4. How long did the sprint take, in how many sittings, and was topic size right?
5. What is one thing in this sprint you still do not believe or do not understand, stated as sharply as you can?
