# 8. Bridge to Quantum and Statistical Mechanics

Everything in this sprint was classical: definite q, definite p, trajectories in phase space. Yet the Hamiltonian formalism is also the skeleton of the two great theories built on top of mechanics. Quantum mechanics keeps H, promotes q and p to operators, and replaces Poisson brackets with commutators. Statistical mechanics keeps phase space, replaces the single trajectory with an ensemble density ρ(q, p), and computes averages. This closing topic maps both bridges precisely enough to be useful — what carries over, what breaks, and where the numbers (Planck's constant h, Boltzmann's constant k_B) enter. Treat it as orientation with calculations, not as a substitute for the later sprints.

## Quantum bridge: brackets become commutators

Canonical quantization recipe: q, p become operators q̂, p̂ (hats denote operators; in print here, read q̂ as "q-hat"), H(q, p) becomes an operator Ĥ by substitution (with ordering care, below), and the fundamental bracket {q, p} = 1 becomes the **canonical commutation relation**

$$[q̂, p̂] = q̂ p̂ − p̂ q̂ = i ħ$$

where ħ = h/(2π), h = 6.626×10⁻³⁴ J·s, so ħ ≈ 1.055×10⁻³⁴ J·s. General correspondence: {F, G} corresponds to (1/(iħ))[F̂, Ĝ]. Time evolution: classical dF/dt = {F, H} becomes Heisenberg equation dF̂/dt = (1/(iħ))[F̂, Ĥ]. States: instead of a phase-space point, a wavefunction ψ(q) (Schrödinger picture) evolving by iħ ∂ψ/∂t = Ĥψ, with p̂ acting as −iħ ∂/∂q in position representation. Verify the commutator quickly: [q, −iħ ∂/∂q]ψ = −iħ q ψ′ + iħ ∂(qψ)/∂q = iħψ. Works.

Consequences you already own the classical side of: q and p cannot both be sharp (uncertainty Δq Δp ≥ ħ/2), so phase-space points and trajectories dissolve; phase area ħ-scale is the quantum grain. Oscillator: Ĥ = p̂²/(2m) + (1/2)k q̂² has discrete energies E_n = ħω(n + 1/2), n = 0, 1, 2, …, spacing ħω. In action language J = E/ω takes values ħ(n + 1/2): action is quantized in units of ħ, area in units of h. Numbers: workshop oscillator ω = 20 rad/s, spacing ħω ≈ 2.1×10⁻³³ J against E = 1 J — discreteness utterly invisible. Molecular vibration ω ≈ 10¹⁴ rad/s: spacing ≈ 1.05×10⁻²⁰ J ≈ 0.066 eV, comparable to thermal energy k_B T ≈ 4.1×10⁻²¹ J at 300 K, so quantum levels run chemistry. Same formula, different regime; the ratio J/ħ decides which mechanics you need. Topic 6 found J/h ≈ 10³² for a pendulum; for an electron in an atom J ~ ħ. That ratio is the classical–quantum boundary in one number.

Ordering warning: classical F = q p equals p q; operators q̂p̂ ≠ p̂q̂. Quantization of general F(q, p) has ordering ambiguities (resolved case by case, e.g. symmetric ordering). The bracket-to-commutator correspondence is exact for q, p, H of standard form and approximate in general (Dirac's programme cannot be made exact for all F — a theorem, not a technicality). Honest statement: Hamiltonian structure guides quantization; it does not mechanically determine it.

Conservation carries over: if [F̂, Ĥ] = 0, F̂ is conserved (its expectation and distribution constant). Cyclic coordinate classically (p conserved) becomes translation symmetry quantumly (momentum conserved). Angular momentum: [L̂ₓ, L̂_y] = iħ L̂_z, the bracket {Lₓ, L_y} = L_z with iħ inserted. The algebra you learned is the algebra quantum mechanics uses, deformed by ħ.

## Statistical bridge: ensembles on phase space

A gas has ~10²³ particles; phase space dimension ~6×10²³; trajectories exist in principle and are useless in practice. Statistical mechanics replaces the point by density ρ(q, p) over phase space, evolving by Liouville's equation (Topic 7), and predicts averages: mean of F = integral of F ρ over phase space. Equilibrium ensembles are stationary, ρ = ρ(H) forms:

- **Microcanonical:** isolated system, ρ constant on shell H = E, zero elsewhere. All accessible states equally likely — the fundamental postulate, justified by ergodicity arguments and by results.
- **Canonical:** system at temperature T in contact with a reservoir, ρ proportional to exp(−H/(k_B T)), k_B = 1.381×10⁻²³ J/K. The Boltzmann factor: states of higher energy are exponentially suppressed.

Partition function Z = integral over phase space of exp(−H/(k_B T)) dq dp / hⁿ (the hⁿ, one h per coordinate pair, makes Z dimensionless and counts quantum states — phase area per state is h, the quantum grain again; n here is number of coordinate pairs). From Z: free energy, mean energy, heat capacity follow by differentiation. You will compute these in the statistical sprint; here, see the structure: classical phase integral, quantum cell size h, Boltzmann weight.

Worked example — oscillator mean energy, classical: canonical average of H = p²/(2m) + (1/2)k x². Gaussian integrals give mean kinetic (1/2)k_B T and mean potential (1/2)k_B T (equipartition: (1/2)k_B T per quadratic term), total k_B T. At T = 300 K: 4.14×10⁻²¹ J. Quantum correction: exact mean = ħω/(exp(ħω/(k_B T)) − 1) + ħω/2. For ω = 20 rad/s, ħω/(k_B T) ≈ 5×10⁻¹³, classical exact for all purposes. For molecular ω = 10¹⁴: ratio ≈ 2.55, mean thermal part = ħω/(e^2.55 − 1) ≈ 1.05×10⁻²⁰/11.8 ≈ 8.9×10⁻²² J, far below k_B T: the mode is frozen out. Heat capacities dropping at low temperature were early evidence for quantization; equipartition failure is a measurement of ħω versus k_B T.

Worked check — ideal gas pressure from phase space, sketch: H = Σ pᵢ²/(2m) inside volume V. Z proportional to V^N (position integrals) times momentum Gaussians. Mean energy (3/2)N k_B T, pressure p = N k_B T/V. The Hamiltonian plus Boltzmann factor plus counting gives the gas laws. Engineering thermodynamics (engines, refrigeration) is downstream of this counting.

Entropy connection: S = k_B log Ω, Ω = phase volume (in units of hⁿ) of the energy shell. Liouville says fine-grained volume is preserved; coarse-grained volume (counting macrostates) grows toward equilibrium. That distinction, flagged in Topic 7, is where irreversibility lives: mechanics reversible, statistics irreversible in practice because initial macrostates occupy tiny phase volume.

> **Misconception:** "Quantum and statistical mechanics replace Hamiltonian mechanics, so this sprint is obsolete foundation." The opposite: both theories are built by deforming Hamiltonian structure — brackets to commutators, points to densities — and H remains the central object (energy operator, Boltzmann weight). Classical Hamiltonian mechanics is also the working tool for accelerators, spacecraft, molecular dynamics, and control. Foundations that both successors copy are not obsolete; they are load-bearing.

## What to carry forward

Carry: H as generator of time evolution; (q, p) as conjugate pair with {q, p} = 1 becoming [q̂, p̂] = iħ; action J and phase area with quantum grain h; ensembles ρ(H), Boltzmann factor exp(−H/(k_B T)), partition integral with hⁿ denominator; conservation as bracket/commutator vanishing; symmetry-generator duality. Leave behind, when crossing: trajectories and sharp (q, p) in quantum theory; single-system determinism as practical method in statistical theory. Knowing which side of each bridge you are on, and the size of ħ or k_B T that decides, is most of physical judgement in these subjects.

## Exercises

1. Compute ħω and ħω/(k_B T) at T = 300 K for ω = 20, 10¹², 10¹⁴ rad/s. Which oscillators are classical, which quantum/frozen?
2. Oscillator E_n = ħω(n + 1/2), ω = 10¹⁴ rad/s. E₀, spacing in eV (1 eV = 1.602×10⁻¹⁹ J), and n corresponding to E = k_B T at 300 K (roughly).
3. Verify [q̂, p̂] = iħ with p̂ = −iħ d/dq acting on ψ(q) = exp(−q²/(2a²)). Show steps.
4. J for pendulum (Topic 6) ≈ 0.063 J·s. J/ħ? J/h? State the conclusion in one sentence.
5. Equipartition: mean energy of 1 mol of monatomic ideal gas at 300 K (3 quadratic momentum terms per atom, R = N_A k_B = 8.314 J/(mol·K)). Heat capacity at constant volume per mol.
6. Canonical oscillator: using mean total k_B T, find rms displacement sqrt(mean x²) for k = 200 N/m at 300 K, and rms momentum for m = 0.5 kg. Compare with workshop amplitudes (0.10 m, 1.0 kg·m/s).
7. Boltzmann factor ratio: probability density at energy E + ΔE versus E, ΔE = 0.10 eV, T = 300 K (k_B T = 0.02585 eV). Ratio? At T = 1000 K?
8. Phase cell counting: 1D oscillator phase area enclosed at E = 1.0 J, ω = 20 rad/s is 0.314 J·s. Number of quantum states below E, approximately area/h. Comment.

## Solutions

1. ħω: 2.11×10⁻³³ J, 1.055×10⁻²² J, 1.055×10⁻²⁰ J. k_B T = 4.14×10⁻²¹ J. Ratios: 5.1×10⁻¹³ (classical), 0.025 (mostly classical), 2.55 (quantum, frozen-ish).
2. E₀ = (1/2)ħω ≈ 5.27×10⁻²¹ J ≈ 0.0329 eV. Spacing ħω ≈ 0.0659 eV. k_B T = 0.02585 eV < spacing: n = 0 dominates; thermal excitation rare.
3. p̂ψ = −iħ (−q/a²)ψ = iħ(q/a²)ψ. q̂p̂ψ = iħ(q²/a²)ψ. p̂(qψ) = −iħ d(qψ)/dq = −iħ[ψ + q(−q/a²)ψ] = −iħψ + iħ(q²/a²)ψ. Subtract: q̂p̂ψ − p̂q̂ψ = iħψ. Verified.
4. J/ħ ≈ 0.063/1.055×10⁻³⁴ ≈ 6.0×10³². J/h ≈ 9.5×10³¹. Action is ~10³² quantum units: classical mechanics exact beyond any measurement.
5. Mean per atom (3/2)k_B T; per mol (3/2)RT = 1.5 × 8.314 × 300 ≈ 3741 J/mol. C_V = (3/2)R ≈ 12.5 J/(mol·K).
6. (1/2)k mean x² = (1/2)k_B T, mean x² = k_B T/k = 4.14×10⁻²¹/200 = 2.07×10⁻²³ m², rms x ≈ 4.6×10⁻¹² m. Mean p² = m k_B T = 2.07×10⁻²¹, rms p ≈ 4.6×10⁻¹¹ kg·m/s. Thermal motion is ~10¹⁰ times smaller than workshop amplitudes: invisible, but it is the noise floor for precision instruments.
7. Ratio exp(−ΔE/(k_B T)) = exp(−0.10/0.02585) = exp(−3.87) ≈ 0.021. At 1000 K, k_B T = 0.0862 eV, ratio exp(−1.16) ≈ 0.31. Temperature controls access to higher states exponentially.
8. States ≈ 0.314/6.626×10⁻³⁴ ≈ 4.7×10³². Enormous count; discreteness irrelevant, classical phase area is effectively continuous. Same conclusion as J/h.

## Essay prompts

1. Map the quantum bridge: brackets, H, conservation, symmetry. What exactly is deformed, what survives, and where does ordering ambiguity show the correspondence is not mechanical?
2. Map the statistical bridge: point to density, Liouville to equilibrium ensembles, phase volume to entropy. Why does irreversibility not contradict reversible mechanics?
3. The ratio J/ħ (or ħω/(k_B T)) decides classical versus quantum behaviour. Give three systems across regimes with numbers, and explain why a workshop pendulum and a molecular vibration need different theories despite identical H form.

## Summary

Quantum mechanics deforms Hamiltonian structure: {q, p} = 1 becomes [q̂, p̂] = iħ, H becomes the energy operator, action quantizes in units of ħ, oscillator energies ħω(n + 1/2). Statistical mechanics populates phase space with density ρ, equilibrium ρ(H) (microcanonical shell, canonical Boltzmann factor exp(−H/(k_B T))), partition integral over phase space in cells of h per pair, equipartition (1/2)k_B T per quadratic term with quantum freeze-out when ħω exceeds k_B T. H, brackets, symmetry, and phase area carry across both bridges.

What you can now do: state both correspondences, compute ħω versus k_B T and J/ħ regime checks, verify the canonical commutator, and use Boltzmann factors and equipartition for estimates.

Forward link: quantum mechanics and statistical mechanics sprints build directly on this map; chaos (mech-chaos) stays classical and explores non-integrable phase flow (mech-hamiltonian).
