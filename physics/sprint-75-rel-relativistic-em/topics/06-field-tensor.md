# Topic 6 — Four-Potential, Four-Current, and the Field Tensor

Topics 2 to 5 treated field transformation as a set of rules. This topic gives the object those rules describe. Packaging charge and current into a four-vector, and the potentials into another, the fields become components of an antisymmetric tensor F with two indices. Transformation rules, invariants, and Maxwell's equations all become single tensor statements, valid in every frame by construction. This is the covariant formulation Einstein and Minkowski recognized as the natural language of electrodynamics.

## Charge-current as a four-vector

Charge density ρ and current density J transform into each other, as the wire of Topic 4 showed: a neutral wire with current acquires charge density when boosted. The combination

$$ J(μ) = (cρ, Jx, Jy, Jz) $$

is a four-vector, transforming exactly like (ct, x, y, z): the time component mixes with the component along the boost. For a boost at v along x, cρ′ = γ(cρ − βJx) and J′x = γ(Jx − βcρ), with Jy, Jz unchanged. Check against Topic 4: the lab wire has ρ = 0 and current density corresponding to total current I; in a frame moving at v along the wire, the charge per unit length becomes λ′ = −γvI/c², which is precisely this transformation applied to (cλ, I). Charge conservation, ∂ρ/∂t + ∇·J = 0, becomes the single statement that the four-divergence of J(μ) vanishes: ∂(μ)J(μ) = 0, where ∂(μ) = (∂/(c∂t), ∇) with the sign convention that the time component enters with a minus in the contraction. A conservation law that is one tensor equation holds in all frames automatically — it could not be otherwise, since charge conservation is a frame-independent fact.

The four-velocity of a particle, U(μ) = γ(c, u), and its four-momentum p(μ) = mU(μ) = (E/c, p) follow the same pattern. The four-current of a stream of charges with proper charge density ρ₀ (density in their rest frame) is J(μ) = ρ₀U(μ), which makes its four-vector character manifest and charge invariance automatic: ρ₀ and U(μ) separately have frame-independent meaning.

## The four-potential

In ordinary electrodynamics, B = ∇ × A and E = −∇φ − ∂A/∂t, where φ is the scalar potential and A the vector potential. Relativity unifies them:

$$ A(μ) = (φ/c, Ax, Ay, Az) $$

is a four-vector. A stationary charge has only φ nonzero; boosted, it acquires A = (v/c²)φ along its motion, which is the origin of its magnetic field in Topic 5. The Lorenz gauge condition, ∇·A + (1/c²)∂φ/∂t = 0, becomes the four-divergence condition ∂(μ)A(μ) = 0, and in this gauge Maxwell's equations for the potentials become four copies of the wave equation: □A(μ) = μ₀J(μ), where □ = (1/c²)∂²/∂t² − ∇² is the d'Alembertian. Each component of A(μ) is sourced by the corresponding component of J(μ) and propagates at c. The retarded solution, A(μ) at an event depending on J(μ) on its past light cone, is the precise statement that electromagnetic influence travels at light speed.

Gauge freedom survives covariantly: A(μ) can be shifted by ∂(μ)χ for any scalar χ without changing the fields. The potentials are therefore not unique, but their four-vector character is not a convention — it is forced by the requirement that the fields transform as in Topic 2.

## The field tensor

The fields are the antisymmetric derivative of the potential:

$$ F(μν) = ∂(μ)A(ν) − ∂(ν)A(μ) $$

An antisymmetric 4×4 array has six independent components — exactly E and B. In components, with indices 0,1,2,3 for ct,x,y,z:

$$ F(01) = −Ex/c, F(02) = −Ey/c, F(03) = −Ez/c $$

$$ F(23) = −Bx, F(31) = −By, F(12) = −Bz $$

with F(νμ) = −F(μν) and diagonal entries zero. The electric components sit in the first row and column (time-space entries), the magnetic components in the space-space block. Under a boost, F transforms with two Lorentz factors, one per index, and expanding that statement reproduces every formula of Topic 2. The invariants of Topic 3 are the two scalars buildable from F: F(μν)F(μν) proportional to B² − E²/c², and the contraction with the dual tensor giving E·B. Nothing else about the field at a point is frame-independent, because these are the only scalars the tensor affords.

The Lorentz force becomes a single tensor equation for the four-force:

$$ dp(μ)/dτ = qF(μν)U(ν) $$

where τ is proper time. Its space components are the ordinary Lorentz force q(E + u × B); its time component is the power equation, dE/dt = qE·u, stating that only E does work. That energy and momentum equations are one equation is the deep reason the magnetic force does no work: antisymmetry of F forces the four-force to be perpendicular to U(μ), so the rest mass stays constant.

Index discipline is the practical skill here: every free index must match on both sides of an equation, contracted indices appear twice, and an equation violating these rules cannot be a relativistic law. Checking indices catches errors before physics does.

> **Misconception:** Tensor notation is just bookkeeping that repackages known equations. It is bookkeeping that proves things: that charge conservation and Maxwell's equations hold in all frames, that exactly two field invariants exist, that magnetic forces do no work, and that E and B must mix with precisely the Topic 2 coefficients. A formulation in which a law is a tensor equation cannot fail in some frame; discovering such a formulation is discovering why the law is true. The counting argument alone — six components, antisymmetric tensor — tells you the structure before any calculation.

## Worked examples

**Example 1 — Boosting a charge density.** A beam of electrons has lab charge density ρ = −1.0×10⁻⁶ C/m³ moving at β = 0.60 along x, so Jx = ρv = −1.0×10⁻⁶ × 0.60 × 3.00×10⁸ = −180 A/m². In the beam rest frame, cρ′ = γ(cρ − βJx) = 1.25 × (3.00×10⁸ × (−1.0×10⁻⁶) − 0.60 × (−180)) = 1.25 × (−300 + 108) = −240, so ρ′ = −8.0×10⁻⁷ C/m³. The density drops by γ, as length contraction in reverse requires: ρ = γρ′. And J′x = γ(Jx − βcρ) = 1.25 × (−180 − 0.60 × (−300)) = 0, as it must in the rest frame. The four-vector transformation passes both checks.

**Example 2 — Potential of a moving charge.** A charge q = 1.0×10⁻⁹ C at rest has φ = q/(4πε₀r) = 90 V at r = 0.10 m. Moving at β = 0.80, at a transverse point at the same present distance, φ is enhanced by γ: φ = γ × 90 = 150 V, and A along the motion is A = (v/c²)φ = (0.80/3.00×10⁸) × 150 = 4.0×10⁻⁷ T·m. Then B = ∇ × A gives the azimuthal field of Topic 5, 4.0×10⁻⁶ T at this point. The magnetic field of a moving charge is literally the curl of the boosted scalar potential.

**Example 3 — Four-force and power.** An electron moves at β = 0.60 through E = 1.0×10⁶ V/m parallel to its velocity, B = 0. Lab power: dE/dt = qEv with sign for electron charge: magnitude e × 1.0×10⁶ × 0.60 × 3.00×10⁸ = 1.602×10⁻¹⁹ × 1.8×10¹⁴ = 2.88×10⁻⁵ W per electron. In the electron rest frame E′ = E (parallel component unchanged), and the instantaneous power there is zero because the electron is momentarily at rest; the four-force time component, dp(0)/dτ = γ(dE/dt)/c, reconciles the two: energy gain rate is frame-dependent, the tensor equation is not. Over 1.0 ns in the lab the electron gains 2.88×10⁻¹⁴ J = 180 keV, consistent with falling through E × v × t = 1.0×10⁶ × 0.18 m = 1.8×10⁵ V.

## Exercises

1. A region has ρ = 2.0×10⁻⁶ C/m³ and Jx = 300 A/m². For a boost at β = 0.60 along x, find ρ′ and J′x.
2. A wire is neutral in the lab with I = 10 A. Using (cλ, I) as a four-vector, find λ′ and I′ in a frame moving at β = 0.80 along the current. Compare λ′ with Topic 4.
3. A charge q = 2.0×10⁻⁹ C moves at β = 0.60. At a transverse point r = 0.050 m from its present position, find φ and A, then E from Topic 5 for comparison.
4. Write out all six independent components F(μν) for fields Ey = 3.0×10⁵ V/m, Bz = 2.0×10⁻³ T. Which entries are zero?
5. A particle of charge q moves at velocity u perpendicular to B, with E = 0. Show from dp(μ)/dτ = qF(μν)U(ν), or from antisymmetry, that its energy is constant.
6. The Lorenz gauge condition is ∂(μ)A(μ) = 0. For a static charge with A = 0 and φ = q/(4πε₀r), verify the condition holds and state what □A(0) = μ₀J(0) reduces to.

### Solutions

1. γ = 1.25. cρ = 600. cρ′ = 1.25 × (600 − 0.60 × 300) = 1.25 × 420 = 525, so ρ′ = 525/(3.00×10⁸) = 1.75×10⁻⁶ C/m³. J′x = 1.25 × (300 − 0.60 × 600) = 1.25 × (−60) = −75 A/m². The current reverses sign in this frame because the charge density's motion dominates.
2. γ = 1.667. cλ′ = γ(0 − βI) = −1.667 × 0.80 × 10 = −13.33, λ′ = −4.4×10⁻⁸ C/m, matching Topic 4. I′ = γ(I − 0) = 16.7 A. Note (cλ′)² − I′² = 178 − 278 = −100 = −I², the invariant of the four-vector.
3. Rest-frame φ at 0.050 m: (9.0×10⁹ × 2.0×10⁻⁹)/0.050 = 360 V. Moving: φ = γ × 360 = 450 V. A = (v/c²)φ = (0.60/(3.00×10⁸)) × 450 = 9.0×10⁻⁷ T·m. E transverse = γ × (9.0×10⁹ × 2.0×10⁻⁹)/0.0025 = 1.25 × 7200 = 9000 V/m.
4. F(02) = −Ey/c = −3.0×10⁵/(3.00×10⁸) = −1.0×10⁻³ T (in units where F entries carry tesla). F(12) = −Bz = −2.0×10⁻³ T. All other independent entries zero: F(01) = F(03) = F(23) = F(31) = 0, plus antisymmetric partners and zero diagonal.
5. The time component of the four-force is proportional to qE·u, which vanishes when E = 0; equivalently, antisymmetry F(μν) = −F(νμ) makes U(μ)dp(μ)/dτ = qF(μν)U(μ)U(ν) = 0, so p(μ)p(μ) = m²c² is constant and, with |p| changing only in direction, energy is constant. Magnetic forces steer, never accelerate.
6. ∂(μ)A(μ) = (1/c²)∂φ/∂t + ∇·A = 0 + 0 = 0 for static φ and A = 0. The wave equation for A(0) = φ/c becomes −∇²(φ/c) = μ₀cρ, i.e. ∇²φ = −ρ/ε₀ using μ₀c² = 1/ε₀: Poisson's equation. Electrostatics is the static limit of the covariant wave equation.

## Essay prompts

1. "A law written as a tensor equation holds in all frames by construction." Explain this claim using charge conservation and the Lorentz force, and discuss what it means for the status of Maxwell's equations as relativistic laws.
2. The field tensor has six components because it is antisymmetric in four dimensions. Trace how this single fact explains the existence of exactly two field invariants, the mixing of E and B, and the no-work property of magnetic forces.
