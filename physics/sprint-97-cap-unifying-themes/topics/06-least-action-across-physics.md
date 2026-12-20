# Topic 6 — Least Action Across Physics

A ray of light crossing from air into water bends at the surface. A planet traces an ellipse. A charged particle spirals in a magnetic field. Each motion can be obtained two ways: by local rules applied instant by instant (forces, refraction laws), or by a global variational principle — among all conceivable paths between fixed endpoints, the actual path makes a certain quantity, the action, stationary. That one principle, with different actions, generates classical mechanics, optics, electromagnetism, general relativity, and, in quantum form, all of quantum field theory. It is the deepest known statement of what a physical theory is.

## From Fermat to Hamilton

Fermat proposed in the seventeenth century that light travels between two points along the path of least time. Snell's law of refraction follows immediately: minimising travel time across an interface, with different light speeds in the two media, gives sinθ₁/sinθ₂ = v₁/v₂ = n₂/n₁. For light entering water (n = 1.33) from air at 30 degrees from the normal, sinθ₂ = sin30°/1.33 = 0.376, so θ₂ ≈ 22.1 degrees: the ray bends toward the normal, trading a longer path in the fast medium for a shorter one in the slow medium.

Maupertuis and later Hamilton generalised the idea to mechanics. Hamilton's principle: for a system with Lagrangian L = T − V, the actual path between fixed endpoints in fixed time makes the action

$$ S = ∫ L dt $$

stationary — unchanged to first order under small path variations. "Stationary" is the correct word, not "least": the action can be a minimum, a maximum, or a saddle depending on the system and interval, and only stationarity is required. The Euler–Lagrange equations follow, and with them Newton's laws for standard systems.

The variational form looks teleological — as if the particle surveys all paths and chooses — but it is mathematically equivalent to local differential equations. Its advantages are practical and conceptual: coordinates can be chosen freely because the action is a scalar; constraints are handled naturally; symmetries are visible as invariances of S, which is exactly what Noether's theorem needs; and the formulation generalises to fields and to quantum theory, where force language does not.

## The action in field theory and relativity

For fields, the action is an integral over spacetime of a Lagrangian density, S = ∫ L d³x dt, where L depends on the fields and their derivatives at each point. Varying the fields gives the field equations: Maxwell's equations from the electromagnetic Lagrangian density, the Klein–Gordon and Dirac equations for scalar and electron fields, and the Yang–Mills equations for non-abelian gauge fields. Writing a theory means writing an action; everything else — equations, conservation laws, quantum amplitudes — is derived.

General relativity fits the same mould. The Einstein–Hilbert action integrates the spacetime curvature scalar R over spacetime, plus a matter action; varying the metric gives Einstein's field equations. Gravity, electromagnetism, and matter thus appear as terms in one action, and their coupling is fixed by how the terms combine. Even the cosmological constant is an action term, constant energy density, whose measured smallness is a standing puzzle.

The action has units of energy times time, the same as angular momentum, measured in joule-seconds. Its natural quantum unit is ħ ≈ 1.055 × 10⁻³⁴ J·s. A macroscopic motion — a 1 kg mass moving at 1 m/s over 1 m — has action of order 1 J·s, about 10³⁴ times ħ. That enormous ratio is why classical paths look unique and deterministic: quantum interference between neighbouring paths cancels except near the stationary path, as the next section explains.

## The quantum version: sum over paths

Feynman's path integral reformulates quantum mechanics as a sum over all paths, each contributing a phase factor e raised to iS/ħ, where S is the classical action of that path. Where S varies rapidly between neighbouring paths — when S is huge compared with ħ — the phases cancel. Near the stationary-action path, S varies only to second order, phases align, and contributions add. Classical mechanics emerges as the stationary-phase approximation to the quantum sum. Hamilton's principle is therefore not a rival to quantum theory but its large-action limit.

Numerically, two paths whose actions differ by ΔS = 1.0 × 10⁻³⁴ J·s differ in phase by ΔS/ħ ≈ 0.95 radian, about 54 degrees: partial interference. Paths differing by a hundred times that action difference interfere destructively in aggregate. For an electron in an atom, actions are of order ħ and the full quantum sum matters; for a thrown ball, actions are 10³⁴ ħ and only the classical path survives. One formula covers both regimes, with ħ setting the boundary.

The path integral generalises to fields — sum over all field configurations weighted by e raised to iS/ħ — and is the working foundation of quantum field theory, the Standard Model, and lattice computations of the strong interaction. The action is thus the single object from which classical equations, conservation laws, and quantum amplitudes all derive. Specifying a fundamental theory today means specifying its fields, its symmetries, and its action.

## Why the action principle unifies

Three features make the action the natural meeting point of the sprint's themes. First, symmetry: invariances of the action are precisely the inputs to Noether's theorem, so conservation laws are read off the action's symmetries. Second, locality: the Lagrangian density depends on fields at one point, so the action encodes local dynamics and finite propagation speed. Third, quantisation: the same action that gives classical equations gives quantum phases through S/ħ.

The principle also disciplines theory construction. Terms in L must respect the stated symmetries, have correct units, and — for a fundamental theory — be built from few derivatives and fields, since higher-derivative terms bring pathologies or signal an effective theory with a cutoff scale. Much of model-building in particle physics is the enumeration of allowed action terms under a symmetry group, followed by measurement of their coefficients.

There are honest limits. Dissipative systems — friction, viscosity — have no simple action for the subsystem alone; the action exists for system plus environment, with dissipation emerging after the environment is averaged out. Some theories, such as certain formulations of general relativity with boundaries, need boundary terms added to the action for the variational principle to work. And the action principle does not explain itself: why nature extremises anything is answered only by the quantum sum over paths, which in turn is a postulate tested by its predictions.

> **Misconception:** Least action means nature is lazy or purposeful, choosing the easiest path in advance. The correct statement is stationarity, not minimality, and the variational principle is equivalent to local equations of motion with no foresight involved. In quantum theory the picture is literal but not teleological: all paths contribute amplitudes, and interference selects the classical path when actions are large. A second error is treating the action as defined only for particles; field theory and gravity have actions too, and those are where the principle does its most important work.

## Worked examples

**Example 1 — Snell's law from Fermat.** Light travels from air (n₁ = 1.00) into glass (n₂ = 1.50) at incidence angle 30° from the normal. Minimising time gives sinθ₂ = (n₁/n₂) sinθ₁ = 0.500/1.50 = 0.333, so θ₂ = 19.5°. The ray bends toward the normal because the slower medium penalises distance travelled within it.

**Example 2 — Action of a free particle.** A particle of mass 2.0 kg moves at constant 3.0 m/s for 4.0 s. With V = 0, L = T = (1/2)(2.0)(9.0) = 9.0 J, so S = L × Δt = 36 J·s. Compared with ħ, S/ħ ≈ 36/(1.055 × 10⁻³⁴) ≈ 3.4 × 10³⁵: overwhelmingly classical. Neighbouring paths have actions differing by vastly more than ħ and cancel in the quantum sum, leaving the straight constant-speed path.

**Example 3 — Stationary, not least.** For a harmonic oscillator observed over more than half a period, the true path is a saddle point of the action rather than a minimum: some path variations increase S, others decrease it, but the first-order change vanishes. Hamilton's principle survives because it only ever required stationarity. Textbooks saying "least action" are using a historical name, not a precise claim.

## Exercises

1. Light passes from water (n = 1.33) to air at 40° from the normal. Find the refraction angle. At what incidence angle does total internal reflection begin?
2. A 0.50 kg particle moves at 2.0 m/s for 3.0 s in zero potential. Compute its action and the ratio S/ħ. (ħ = 1.055 × 10⁻³⁴ J·s.)
3. For L = (1/2)mẋ² − (1/2)kx², write the Euler–Lagrange equation and identify the resulting motion and its angular frequency in terms of m and k.
4. Two quantum paths have actions differing by ΔS = 3.3 × 10⁻³⁴ J·s. Compute the phase difference ΔS/ħ in radians and degrees, and state whether interference is constructive, destructive, or partial.
5. A Lagrangian density term must have units of energy per volume. The electromagnetic term ε₀E² has those units. Explain why adding a term proportional to E⁴ would break the superposition principle, and what its presence would signify about the theory.
6. State Hamilton's principle precisely, including what is held fixed, and explain why "least" is the wrong word.

### Solutions

1. sinθ₂ = 1.33 × sin40° = 1.33 × 0.643 = 0.855, so θ₂ ≈ 58.8°. Total internal reflection begins when sinθ₂ = 1, i.e. sinθ₁ = 1/1.33 = 0.752, giving θ₁ ≈ 48.8°.
2. L = T = (1/2)(0.50)(4.0) = 1.0 J; S = 1.0 × 3.0 = 3.0 J·s. S/ħ ≈ 3.0/(1.055 × 10⁻³⁴) ≈ 2.8 × 10³⁴, deeply classical.
3. d/dt(mẋ) + kx = 0, i.e. mẍ = −kx: simple harmonic motion with angular frequency ω = √(k/m).
4. ΔS/ħ = 3.3 × 10⁻³⁴ / 1.055 × 10⁻³⁴ ≈ 3.13 radians ≈ 179 degrees. The two contributions nearly cancel: destructive interference.
5. A term quartic in the field makes the field equations nonlinear, so solutions no longer superpose. In fundamental electrodynamics such a term is absent at the classical level (it arises only as a tiny quantum correction, light-by-light scattering); its presence with a large coefficient would signal an effective theory valid only below some field scale, or new physics.
6. Among all paths between fixed endpoints at fixed times, the actual path makes S = ∫ L dt stationary: first-order variations of the path produce no first-order change in S. The stationary point may be a minimum, maximum, or saddle, so "least action" is a historical misnomer; "stationary action" is correct.

## Essay prompts

1. The action principle appears in optics, mechanics, field theory, gravity, and quantum theory. Explain what stays the same across these appearances and what changes, and why the quantum path integral explains the classical principle rather than merely resembling it.
2. "To write a theory is to write an action." Assess this claim: what must be specified besides the action, what constraints limit the allowed terms, and where does the action approach run into difficulty?
