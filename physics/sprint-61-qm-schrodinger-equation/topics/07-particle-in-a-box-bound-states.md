# Topic 7 — The Particle in a Box and Bound-State Quantization

A quantum dot in a modern display is a semiconductor crystal a few nanometres across. Its colour is set by its size: smaller dot, bluer light. No dye, no filter, just confinement changing allowed energies. The simplest model of that physics is a particle in a box with infinite walls. It is solvable exactly with algebra you already have, and it displays quantization, zero-point energy, nodes, and size-energy scaling in clean form. Master this model and half of quantum intuition follows.

## Setup and boundary conditions

Potential: V = 0 for 0 < x < L, V = infinite outside. Infinite V forces φ = 0 outside, otherwise Vφ diverges. Continuity of φ then requires:

$$ φ(0) = 0,    φ(L) = 0 $$

Inside, time-independent equation: d²φ/dx² = −(2mE/(h/(2π))²) φ. Write k² = 2mE/(h/(2π))². General solution φ = A sin(kx) + B cos(kx). φ(0) = 0 forces B = 0. φ(L) = A sin(kL) = 0 with A ≠ 0 forces kL = nπ, n = 1, 2, 3, ... n = 0 gives φ = 0 everywhere, no particle. Negative n duplicates positive n up to sign. So:

$$ k_n = nπ/L,    E_n = (h/(2π))² k_n²/(2m) = n² h²/(8mL²) $$

Check algebra: (h/(2π))²π²/(2mL²) = h²/(8mL²). Yes. Energies quantized as n². Ground energy E₁ = h²/(8mL²) > 0: zero-point energy. A classical particle in a box can rest at E = 0. A quantum particle cannot, because φ = constant cannot satisfy both walls, and localization forces curvature and kinetic energy.

Normalized eigenfunctions, from Topic 1:

$$ φ_n(x) = √(2/L) sin(nπx/L),  0 ≤ x ≤ L $$

Stationary states ψ_n(x, t) = φ_n(x) e^(−iE_n t/(h/(2π))). Orthogonality: ∫_0^L φ_m φ_n dx = 0 for m ≠ n, = 1 for m = n. Verify with trig identities if in doubt; it is the basis property used for expansions.

## Properties that generalize

Nodes: φ_n has n − 1 interior nodes. Wavelength λ_n = 2L/n: integer half-wavelengths fit in the box, like a string fixed at both ends. Momentum magnitude |p| = h/λ_n = nh/(2L), but direction indefinite: sin is superposition of ±p, ⟨p⟩ = 0, Δp = nh/(2L). Energy E_n = p²/(2m) with that |p|. Standing-wave picture and operator picture agree.

Expectations: ⟨x⟩ = L/2 all n, by symmetry. Δx shrinks in relative terms as n grows? Compute n = 1: Δx ≈ 0.181L, Topic 4. Large n, |φ|² oscillates rapidly, average density near uniform 1/L, Δx → L/√12 ≈ 0.289L, the classical uniform-distribution value. Correspondence: high n looks classical in distribution, though nodes remain at fine scale.

Level spacing grows: E_(n+1) − E_n = (2n + 1)E₁. Transitions emit photons hf = ΔE. For electron L = 1.0 nm: E₁ = h²/(8mL²) = (6.626 × 10⁻³⁴)²/(8 × 9.11 × 10⁻³¹ × 10⁻¹⁸) ≈ 6.0 × 10⁻²⁰ J ≈ 0.38 eV. E₂ = 1.5 eV, gap 1.13 eV, infrared photon near 1100 nm. Shrink L to 0.30 nm, atomic scale: E₁ scales 1/L², factor 11, E₁ ≈ 4.2 eV. Atomic energies from confinement alone. Quantum dot colour: L from 2 nm to 5 nm changes gaps by factor (5/2)² = 6.25 in this crude model; real dots include material band gap plus confinement, but size tuning is exactly this 1/L² physics.

Macroscopic check: electron in L = 1 cm box: E₁ ≈ 0.38 eV × (10⁻⁹/10⁻²)² = 3.8 × 10⁻¹⁵ eV. Level spacing utterly unmeasurable, spectrum effectively continuous. Classical mechanics recovered by scale, not by decree. A 1 g ball in 10 cm box: E₁ smaller by mass ratio 10²⁷, absurdly tiny. Quantization is always present in the equations and almost always irrelevant macroscopically. Both statements matter.

## Finite wells: reality check

Real walls are finite. Then φ decays exponentially outside instead of vanishing, penetration depth 1/κ from Topic 5, effective width larger, energies lower than infinite-box values, and only finitely many bound states exist. Above the well depth, continuum. Quantum dots, atoms, and nuclei are finite wells. Infinite box overestimates energies but gets scaling, nodes, and quantization right. Know which regime you are in before quoting numbers: if E approaches wall height, finite-well correction is large.

In two and three dimensions, box energies add: E = (h²/(8m))(n_x²/L_x² + n_y²/L_y² + n_z²/L_z²). Degeneracy appears when different quantum-number sets give same E, for example cube n = (2,1,1), (1,2,1), (1,1,2). Degeneracy matters in atoms, crystals, and statistical mechanics. Symmetry creates degeneracy; breaking symmetry, rectangular box, splits it.

> **Misconception:** "Ground-state energy E₁ > 0 violates energy conservation, since the particle could radiate it away and rest." Wrong. There is no lower state to fall to. Radiation requires a transition to lower E. E₁ is the floor set by boundary conditions. Zero-point energy is not available work waiting to be extracted cyclically; attempts to extract it must change the confinement, costing at least as much. Thermodynamics survives.

## Design use and misuse of the box model

Use box model for scaling, feasibility, and teaching. Do not use it for final device wavelength, threshold, or binding energy without finite barriers, effective mass, dielectric environment, and many-electron effects. Quantum dot emission estimates from infinite box can miss by 0.2–0.5 eV, hundreds of nanometres in wavelength terms at visible energies if uncorrected. That error is acceptable for deciding whether confinement matters. It is unacceptable for ordering optical filters.

Sensitivity analysis is where box model earns keep. E ∝ 1/L² means ten percent size variation gives about twenty percent confinement-energy variation, explaining inhomogeneous broadening in dot ensembles: each dot sharp, ensemble wide. Manufacturing control of size distribution is therefore optical linewidth control. Similarly mass uncertainty, alloy composition changing m*, shifts levels. Propagate tolerances through scaling law before detailed simulation. If tolerance budget already fails at scaling level, finer model will not rescue design.

## Worked examples

**Example 1 — quantum dot estimate.** Electron effective mass m* = 0.10m in dot modelled as L = 4.0 nm box. E₁ = h²/(8m*L²). Relative to electron 1 nm value 0.38 eV: scale (m/m*) × (1/4)² = 10/16 = 0.625. E₁ ≈ 0.24 eV. Gap E₂ − E₁ = 3E₁ ≈ 0.71 eV. Add host band gap, say 1.7 eV, total photon near 2.4 eV, green-blue. Crude, but size and mass trends correct: smaller dot or lighter effective mass, bluer emission.

**Example 2 — expansion and probabilities.** Initial state ψ(x, 0) = (φ₁ + φ₂)/√2 in L = 1 nm box. Energy outcomes E₁ = 0.38 eV and E₂ = 1.51 eV, probability 1/2 each, ⟨E⟩ = 0.94 eV. |ψ|² oscillates at ΔE/h = 1.13 eV/h ≈ 2.7 × 10¹⁴ Hz as the packet sloshes side to side. Check period ≈ 3.7 fs. Fast, because eV gaps mean optical frequencies.

**Example 3 — proton versus electron.** Proton in L = 1.0 fm box, nuclear scale. E₁ = h²/(8m_p L²). Scale from electron 1 nm: mass ratio 1/1836, length ratio (10⁻⁹/10⁻¹⁵)² = 10¹². E₁ ≈ 0.38 eV × 10¹²/1836 ≈ 2.1 × 10⁸ eV = 210 MeV. Overestimate versus real nuclear binding per nucleon near 8 MeV, because real well is finite and wider effectively, but MeV-to-hundreds-of-MeV scale is right. Confinement sets nuclear energy scale.

## Calculation exercises

1. Electron L = 2.0 nm box. E₁, E₂, E₃ in eV, and photon wavelength E₂ → E₁.
2. Electron L = 0.20 nm. E₁ in eV. Compare hydrogen ground magnitude 13.6 eV.
3. Box state n = 3, L = 3.0 nm. Nodes positions, wavelength, |p|, Δp.
4. State (3φ₁ + 4φ₂)/5, L = 1 nm electron. Probabilities, ⟨E⟩.
5. Cube box L = 1 nm electron. Ground energy, first excited energy and its degeneracy.
6. Rectangular box L_x = 1 nm, L_y = 2 nm, two dimensions. Energies for (1,1), (2,1), (1,2) in units of electron 1 nm E₁ = 0.38 eV.
7. What L gives electron E₁ = 1.0 eV?
8. Ball m = 0.10 kg, L = 0.10 m. E₁ in joules and eV. Comment on observability.

## Essay prompts

1. Explain quantum-dot colour tuning to a display technician using E_n ∝ n²/(mL²), stating model limits.
2. Zero-point energy: why it exists, why it cannot be mined for free work, and one measurable consequence.
3. Infinite versus finite well: list three predictions that change and one that survives, with physical reasons.

## Solutions

1. E₁ = 0.38/4 = 0.094 eV. E₂ = 0.38 eV, E₃ = 0.85 eV. Gap 0.28 eV, wavelength 1240/0.28 ≈ 4400 nm, infrared.
2. E₁ = 0.38 × (1/0.2)² = 9.4 eV. Same order as 13.6 eV. Confinement explains atomic scale.
3. Nodes at x = L/3, 2L/3, that is 1.0 nm and 2.0 nm. λ = 2L/3 = 2.0 nm. |p| = h/λ ≈ 3.3 × 10⁻²⁵ kg·m/s. Δp = |p| since ⟨p⟩ = 0.
4. Probabilities 9/25 and 16/25. ⟨E⟩ = 0.36 × 0.38 + 0.64 × 1.51 ≈ 1.10 eV.
5. Ground (1,1,1): 3E₁ = 1.13 eV. First excited (2,1,1) permutations: (4 + 1 + 1)E₁ = 6E₁ = 2.26 eV, degeneracy 3.
6. Unit 0.38 eV for L = 1 nm; L_y term quarter. (1,1): 1.25 units = 0.47 eV. (2,1): 4.25 units = 1.60 eV. (1,2): 2 units = 0.75 eV. No degeneracy, rectangle split it.
7. E₁ ∝ 1/L², L = 1 nm × √(0.38/1.0) ≈ 0.62 nm.
8. E₁ = (6.626 × 10⁻³⁴)²/(8 × 0.10 × 0.01) ≈ 5.5 × 10⁻⁶⁵ J ≈ 3.4 × 10⁻⁴⁶ eV. Unobservable by any instrument.

Three-dimensional box warning: ground state quantum numbers are (1,1,1), never (0,0,0). Each confined direction contributes zero-point energy. Thin film confines one direction strongly, other directions nearly free, giving subbands: discrete in confined direction, continuum in plane. Quantum wire confines two directions. Quantum dot confines three. Dimensionality language in devices counts free directions, so two-dimensional electron gas means free in two, confined in one. Translate terminology before applying formulas, or energy counting goes wrong by whole subbands.

## Summary

Infinite box: φ_n = √(2/L) sin(nπx/L), E_n = n²h²/(8mL²), n = 1, 2, ... Boundary conditions quantize k, energy, and wavelength λ_n = 2L/n. Ground energy positive, nodes n − 1, ⟨x⟩ = L/2, ⟨p⟩ = 0, Δp = nh/(2L). Scaling E ∝ 1/(mL²) explains atoms, quantum dots, nuclei, and macroscopic classicality. Finite wells lower energies, allow leakage, and hold finitely many bound states. Higher dimensions add terms and create degeneracy.

**What you can now do:** derive box states from boundary conditions, compute energies and transitions at any scale, expand superpositions, and judge infinite-box model limits.

Forward link: Topic 8 assembles the full method — general solutions, time evolution, conservation laws, and a checklist for attacking new potentials.
