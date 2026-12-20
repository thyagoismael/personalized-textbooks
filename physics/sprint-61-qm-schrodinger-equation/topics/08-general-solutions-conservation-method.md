# Topic 8 — General Solutions, Conservation, and the Working Method

A laser engineer, a chemist, and a transistor designer solve the same equation with different potentials and boundary conditions. The craft is not memorizing solutions. It is a repeatable method: state V, state domain, solve eigenvalue problem, expand initial state, evolve phases, compute observables, check limits. This topic assembles Topics 1–7 into that method and states what the theory conserves, what it does not claim, and where it stops.

## The general solution recipe

For time-independent V(x), eigenfunctions φ_n with energies E_n, bound and continuum together, form a **complete basis**: any acceptable ψ(x, 0) expands as:

$$ ψ(x, 0) = Σ_n c_n φ_n(x),    c_n = ∫ φ_n*(x) ψ(x, 0) dx $$

Time evolution is then trivial in this basis:

$$ ψ(x, t) = Σ_n c_n φ_n(x) e^(−iE_n t/(h/(2π))) $$

Each coefficient keeps magnitude |c_n|, gains phase. Measurement of energy gives E_n with probability |c_n|² at any time. Position density |ψ(x, t)|² changes through interference between components. This separation — hard spatial problem once, easy phase evolution forever — is why stationary states dominate practice. Numerical solvers for devices do exactly this, with φ_n on a grid and matrices replacing differential operators.

Continuum states replace sums by integrals over E or k, wave packets of Topic 6. Mixed spectra, hydrogen bound plus ionized continuum, use both. Completeness is the guarantee no state is missed.

If V depends on time, V(x, t), stationary basis of one instant does not diagonalize later instants. Transitions between levels occur: absorption, emission, Rabi oscillation under driving fields. That is perturbation theory and quantum optics, later sprints. The recipe generalizes: expand in a basis, coefficients obey coupled equations. Lasers and MRI pulses live there.

## Conservation laws

**Probability** conserved always under Schrödinger evolution, continuity equation Topic 2. Normalization preserved. **Energy**: ⟨E⟩ and full energy distribution conserved if V time-independent. If V changes with time, external agent does work and ⟨E⟩ changes; account for the driver. **Momentum**: ⟨p⟩ conserved if V independent of x, free particle, by Ehrenfest d⟨p⟩/dt = −⟨dV/dx⟩ = 0. Periodic crystal potential gives quasi-momentum conservation with reciprocal lattice, foundation of band theory. **Angular momentum** conserved under rotationally symmetric V. Each conservation law traces to a symmetry of V. No symmetry, no conservation. Check symmetry before invoking a conservation law in a problem.

Parity: if V(−x) = V(x), eigenfunctions can be chosen even or odd, φ(−x) = ±φ(x). Box centred at origin, harmonic oscillator, hydrogen. Parity simplifies integrals: ⟨x⟩ = 0 in any parity eigenstate, since |φ|² even. Selection rules for radiation follow parity changes. Symmetry first, integrals second. That ordering saves hours.

## Measurement, stated plainly

The postulates used in this sprint: state is ψ; observables are Hermitian operators; outcomes are eigenvalues; probabilities are squared coefficient magnitudes in eigenbasis; after measurement yielding eigenvalue a, state is the corresponding eigenfunction, for ideal measurement. Schrödinger evolution governs between measurements. This **collapse** rule is not derived from the equation. Interpretations differ on what collapse means physically. Predictions agree. For engineering and problem solving, apply rules as stated and do not smuggle in extra pictures.

Repeated measurement check: measure energy, get E₂, measure again immediately, get E₂ with certainty, because state is now φ₂. Measure position in between and energy certainty is destroyed, because position eigenfunction expands over many φ_n. Order of incompatible measurements matters, commutator again. Quantum non-demolition measurement in real devices is engineered around exactly this.

## Approximation is the profession

Exact solutions exist for few potentials: free, box, oscillator, hydrogen, delta well. Everything else — molecules, solids, devices — uses approximation: perturbation theory for small corrections, variational method for ground-state estimates, WKB for slowly varying V, numerical diagonalization on grids. The practical project simulates numerically. Approximation does not mean guessing. Each method has error control, limiting cases, and checks: normalization, units, symmetry, classical limit, known exact case. A result without checks is a number, not knowledge.

Variational principle preview: for any trial ψ, ⟨E⟩ ≥ E_ground, equality only for true ground state. Guess a reasonable shape, compute ⟨E⟩, minimize over parameters. Hydrogen ground energy estimated within percent by simple exponential trial. Engineers should respect this: bounded error, one-sided, improvable.

## Limits of the theory

Non-relativistic, fixed particle number, no spin yet. Spin is intrinsic angular momentum of electrons, essential for magnetism, chemistry, and Pauli exclusion; it enters as additional postulate, later sprint. Relativistic corrections shift hydrogen levels by fine structure near 10⁻⁴ relative. Quantum electrodynamics refines further. None of this invalidates Schrödinger results in domain: eV energies, nanometre scales, speeds far below c. State domain in every report. A model without stated domain is unfinished.

Decoherence: interaction with environment suppresses interference between macroscopically distinct states, explaining classical appearance without changing equations. It does not select one outcome by itself in standard accounts. Keep claims modest and precise.

> **Misconception:** "If we cannot solve V exactly, quantum mechanics gives no answer." Wrong. Approximation methods with error bounds plus numerical solution cover essentially all chemistry and device physics. Exact solvability is a textbook convenience. Controlled approximation is the working science, same as in structural or fluid engineering.

## Worked discipline: reporting a quantum result

A complete report states system, potential, domain, boundary conditions, method, basis or grid, normalization check, symmetry used, observables computed, comparison case, and domain of validity. Example sentence: electron, finite well depth 5 eV width 1 nm, domain 5 nm, zero boundary, 500-point diagonalisation, norm error below 10⁻⁶, energies checked against infinite box upper bound, non-relativistic, spin ignored. That sentence lets another engineer reproduce or challenge result. Missing elements force guessing, and guessed boundary conditions are a leading cause of irreproducible simulation claims.

Keep exact, approximate, and numerical claims labelled. Exact box energy, variational upper bound, and grid eigenvalue with refinement trend are different epistemic objects. Mixing them in one table without labels invites false precision. Precision without provenance is decoration. In safety or money decisions, provenance is the product.

## Worked examples

**Example 1 — full method on box superposition.** L = 1 nm electron, ψ(x, 0) = (φ₁ + φ₂)/√2. Coefficients c₁ = c₂ = 1/√2. ψ(x, t) = (φ₁e^(−iE₁t/(h/(2π))) + φ₂e^(−iE₂t/(h/(2π))))/√2. ⟨E⟩ = (0.38 + 1.51)/2 = 0.94 eV constant. ⟨x⟩(t) oscillates about L/2 at ΔE/h ≈ 2.7 × 10¹⁴ Hz because cross term ∫φ₁xφ₂ dx ≠ 0. Check: energy distribution constant, position average oscillates. Both from same ψ. No contradiction.

**Example 2 — conservation audit.** Electron in time-independent asymmetric well. Claim: ⟨E⟩ constant, ⟨p⟩ not necessarily, probability conserved, parity not defined. Audit: V time-independent gives energy conservation. dV/dx ≠ 0 gives force, ⟨p⟩ changes. Probability always. V(−x) ≠ V(x), no parity eigenstates guaranteed. Each verdict from symmetry, no solving required.

**Example 3 — variational estimate.** Trial ψ = √(a) e^(−a|x|) normalized, for some potential, compute ⟨E⟩(a), minimize. Suppose result ⟨E⟩_min = −12.0 eV for hydrogen-like problem, true −13.6 eV. Variational principle says estimate lies above true ground, −12.0 > −13.6. Consistent, error 12 percent, improvable with better trial. If a calculation gave −15 eV, it would violate the principle and must contain algebra error. Powerful check.

## Calculation exercises

1. ψ(x, 0) = (φ₁ + 2φ₂ + 2φ₃)/3 orthonormal basis, E = 1, 4, 9 eV. Probabilities, ⟨E⟩, ΔE.
2. Same state at later t: write ψ(x, t) coefficients. Which probabilities change?
3. V(x, t) driven periodically. Which conservations survive: probability, energy distribution, ⟨p⟩ if V also x-dependent?
4. Parity eigenstate odd φ. Show ⟨x⟩ = 0 and φ(0) = 0.
5. Measure E, get E₂, then measure E again, then measure x exactly, then E. Describe outcome certainty at each step.
6. Trial ⟨E⟩ = −12.0 eV, claimed ground −11.0 eV from another method. Can both be right? Use variational principle.
7. Electron speed 0.50c in accelerator. Is Schrödinger equation adequate? Estimate relativistic kinetic correction scale.
8. Packet in smooth V, width 1 nm, V varies over 100 nm. Classical trajectory for ⟨x⟩ reasonable? State criterion used.

## Essay prompts

1. Write the working method as instructions to a junior engineer facing a new V(x), including checks at each step.
2. Conservation from symmetry: give three pairs, and one false conservation claim with the symmetry error identified.
3. Measurement postulates versus Schrödinger evolution: what each governs, where collapse enters, and why predictions do not wait on interpretation.

## Solutions

1. Probabilities 1/9, 4/9, 4/9. ⟨E⟩ = (1 + 16 + 36)/9 = 53/9 ≈ 5.89 eV. ⟨E²⟩ = (1 + 64 + 324)/9 = 43.2 eV². Variance 43.2 − 34.7 = 8.5, ΔE ≈ 2.9 eV.
2. Coefficients c_n e^(−iE_n t/(h/(2π))). Magnitudes unchanged, energy probabilities unchanged. Position density changes by interference.
3. Probability conserved. Energy distribution not conserved, driver does work. ⟨p⟩ not conserved with x-dependent force.
4. |φ|² even, x|φ|² odd, integral zero. Odd means φ(0) = −φ(0), so φ(0) = 0.
5. First E₂, second E₂ certain. Position outcome random per |φ₂|², state becomes position eigenfunction. Final E distributed over many E_n, not certain.
6. No. Variational ⟨E⟩ ≥ E_ground, so E_ground ≤ −12.0 eV, contradicting claimed −11.0 eV ground. At least one calculation wrong.
7. No. v = 0.5c, relativistic kinetic (γ − 1)mc² with γ = 1.155 gives 0.155mc² versus classical 0.125mc², 24 percent error. Use relativistic theory.
8. Yes, width much smaller than V variation scale, Ehrenfest average force ≈ force at ⟨x⟩. Criterion Δx << scale of V variation, and packet stays narrow over time of interest.

Final checklist before trusting any result: normalization equals one, units balance, symmetry respected, limiting case recovered, conservation laws obeyed, scale plausible against eV, nanometre, femtosecond benchmarks, method error stated. Seven checks, minutes each, catching most fatal errors. Skipping checks to save time usually costs more time later, in debugging or in wrong design. Professional speed is checklists executed quickly, not checks omitted. Apply same list to hand algebra, simulation output, and claims read in papers or vendor documents.

## Summary

General solution: expand ψ(x, 0) in stationary eigenfunctions, evolve each coefficient by phase e^(−iE_n t/(h/(2π))), compute observables from ψ(x, t). Probability always conserved; energy, momentum, angular momentum conserved when V has matching symmetry. Measurement outcomes are eigenvalues with squared-coefficient probabilities; collapse is a separate postulate. Exact solutions are rare; controlled approximation and numerical methods are the profession. Domain: non-relativistic, fixed particle number, spin added later.

**What you can now do:** run the full recipe on a new potential, audit conservation by symmetry, apply measurement rules in sequence, and state model limits with numbers.

Forward link: next nodes apply this method to specific potentials — harmonic oscillator, tunnelling barriers, hydrogen atom — where spectra and devices become concrete.
