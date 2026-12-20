# Topic 7 — Potentials and the Gauge Idea

In electrostatics you replaced the vector field E with a single scalar, the electric potential φ, because E = −∇φ is easier to compute and voltage is what instruments measure. Magnetism has a similar shortcut, and time-varying fields need both at once. The **scalar potential** φ and **vector potential** A together encode E and B completely, turn Maxwell's equations into wave equations with sources, and reveal a freedom in the description — **gauge freedom** — that looks like a flaw and turns out to be deep. This topic is an introduction: definitions, the gauge idea, two standard gauge choices, and static limits you already know. Full use comes with waves and radiation in later sprints.

## Vector potential: B as a curl

Gauss's law for B, ∇·B = 0, says B has no sources. A field with zero divergence can always be written as the curl of another field (on any reasonable region), because divergence of a curl is identically zero. So define the **vector potential** A, units T·m or equivalently Wb/m, by

$$ B = ∇×A $$

Then ∇·B = 0 automatically, for any A. One Maxwell equation is satisfied by construction and never needs solving. Physically, A is related to momentum: a charge q in a magnetic field has potential momentum qA added to its mechanical momentum, a fact that matters in accelerator physics and quantum mechanics. For a long straight wire, A points along the current and varies logarithmically with distance; for a solenoid, A circles the axis even outside where B ≈ 0, a hint that A carries information B alone does not, later made famous by the Aharonov–Bohm effect. Keep that as a flag, not a derivation, at this stage.

## Scalar potential with time-varying fields

Faraday's law, ∇×E = −∂B/∂t, becomes ∇×E = −∂(∇×A)/∂t = −∇×(∂A/∂t), so ∇×(E + ∂A/∂t) = 0. A field with zero curl is a gradient, so E + ∂A/∂t = −∇φ for some scalar φ, the **electric potential** in volts. Rearranged:

$$ E = −∇φ − ∂A/∂t $$

Two Maxwell equations (Gauss for B, Faraday) are now automatic for any φ and A. The other two (Gauss for E, Ampère–Maxwell) become equations that φ and A must satisfy given ρ and J. In electrostatics ∂A/∂t = 0 and E = −∇φ, recovering PHYS-044. In general, E has two parents: charge, through φ, and changing A, which represents the induced field from changing B. A voltmeter in a time-varying field measures a path-dependent quantity for exactly this reason; "the voltage between two points" is unambiguous only when ∂A/∂t contributes nothing along the measuring leads, a practical trap in fast circuits and induction measurements.

## Gauge freedom

The potentials are not unique. For any scalar function χ(x, y, z, t), the transformation

$$ A' = A + ∇χ , φ' = φ − ∂χ/∂t $$

leaves the fields unchanged: B' = ∇×A' = ∇×A because ∇×∇χ = 0, and E' = −∇φ' − ∂A'/∂t = −∇φ + ∇(∂χ/∂t) − ∂A/∂t − ∂(∇χ)/∂t = E, since the χ terms cancel. Different potentials, identical E and B, identical forces on every charge. This redundancy is **gauge freedom**, and choosing a χ to impose a convenient condition is **choosing a gauge**. It is not sloppiness; it is the theory telling you that φ and A contain more description than physics, and you may spend the surplus on convenience. Electrostatics had a baby version: φ defined up to an additive constant, the χ = constant-in-space case. Time-varying gauge freedom is that idea grown up.

> **Misconception:** "Gauge freedom means the potentials are meaningless, so only E and B are real." Half true and misleading. No experiment measures φ or A at a point without a gauge convention, yet potential differences and loop integrals of A (which equal magnetic flux) are measurable, and quantum mechanics makes A indispensable. The safe statement: E and B are gauge-invariant observables; potentials are the efficient variables, with redundancy you must fix by a gauge choice before computing.

## Two standard gauges

The **Lorenz gauge** imposes ∇·A + (1/c²)∂φ/∂t = 0, where c is the speed appearing in Topic 8. Its reward: φ and A each obey a clean wave equation with a single source,

$$ ∇²φ − (1/c²)∂²φ/∂t² = −ρ/ε₀ $$
$$ ∇²A − (1/c²)∂²A/∂t² = −μ₀J $$

Charge sources φ, current sources A, and disturbances in both travel at speed c. This is the form used for radiation and antennas: solve for retarded potentials from moving charges, then differentiate to get fields. The **Coulomb gauge** imposes ∇·A = 0. Then φ obeys Poisson's equation ∇²φ = −ρ/ε₀ at each instant, exactly as in electrostatics, while A carries all the time-delay physics. Coulomb gauge suits bound systems and much of atomic physics; Lorenz gauge suits radiation. Neither is more correct. Choosing between them is choosing which equation you want simple, a recurring engineering pattern: spend redundancy where it buys the most.

You do not need to solve these wave equations in this sprint. Recognise their shape: it is the wave equation of PHYS-028 with a source on the right. That potentials obey wave equations at speed c, before we even discuss E and B waves, is the theory announcing that electromagnetic influence propagates finitely.

## Worked checks

**Check 1 — static limit.** A point charge Q = 1.0 μC: φ = Q/(4πε₀r). At r = 0.10 m, φ = 8.99 × 10⁹ × 1.0 × 10⁻⁶/0.10 ≈ 9.0 × 10⁴ V. E = −∇φ points outward with magnitude Q/(4πε₀r²) ≈ 9.0 × 10⁵ V/m. With A = 0 and nothing changing, E = −∇φ − ∂A/∂t reduces correctly. Units: φ in volts, gradient in V/m, matching E.

**Check 2 — gauge transformation leaves B unchanged.** Take A = (−By/2, Bx/2, 0) for uniform B along z (check: ∇×A = B z-hat). Choose χ = αxy. Then A' = A + (αy, αx, 0). Curl of the added part: ∂(αx)/∂x − ∂(αy)/∂y = α − α = 0 in the z-component, others zero. B' = B. The potentials look different; the field does not. Any α works, which is the redundancy made concrete.

**Check 3 — induced E from A.** In a region with φ constant (∇φ = 0) and A changing at ∂A/∂t = 0.30 V/m along x, E = −∂A/∂t = −0.30 x-hat V/m. A charge there feels a force with no charge nearby producing it; the source is changing B elsewhere, encoded locally in ∂A/∂t. This is Faraday induction in potential language.

## Calculation exercises

1. φ = 100 − 50x volts, x in metres, static, A = 0. Find E. What charge density does ∇·E imply?
2. A = (0, B₀x, 0) with B₀ = 0.20 T (x in metres, A in T·m). Find B = ∇×A.
3. A = (−B₀y/2, B₀x/2, 0), B₀ = 0.20 T. Find B and confirm it matches Exercise 2's field. What does the pair of exercises demonstrate?
4. φ = −E₀x with E₀ = 1000 V/m, and A = (0, 0, −E₁t) with E₁ = 200 V/m (t in seconds). Find E and B.
5. Under a gauge transformation with χ = βt², β = 3.0 V/s... take χ in units such that ∂χ/∂t = 2βt with β = 3.0 (units suppressed). How do φ and A change? What happens to E and B?
6. A long wire carries steady I. Using symmetry and B = μ₀I/(2πr) circling the axis, argue that A along the wire with A = −(μ₀I/2π)ln(r/r₀) gives the correct B. (Curl of an axial field varying with r circles the axis; magnitude is −dA/dr.)
7. In Lorenz gauge, a static charge distribution has ∂φ/∂t = 0 and J = 0. Write the equations φ and A obey and name them.
8. A voltmeter leads form a loop enclosing changing flux dΦ_B/dt = 0.010 Wb/s while measuring between two points. Estimate the path-dependent error in the reading and explain its origin in potential language.

## Essay prompts

1. Gauge freedom means many potentials describe one physical situation. Is that a defect of the theory or a feature? Answer using the electrostatic analogy of φ up to a constant, and one practical benefit of choosing a gauge.
2. "Voltage between two points" fails to be unique when B changes. Explain why, using E = −∇φ − ∂A/∂t and a measuring loop. When is the everyday notion safe?
3. Lorenz gauge makes φ and A obey wave equations; Coulomb gauge makes φ obey Poisson's equation instantly. Does Coulomb gauge allow faster-than-light signalling? Explain where the time delay hides.

## Solutions

1. E = −∇φ = +50 x-hat V/m, uniform. ∇·E = 0, so ρ = 0 in the region; the field comes from charges elsewhere or boundaries.
2. B = ∇×A: only z-component survives, ∂A_y/∂x − ∂A_x/∂y = B₀ = 0.20 T along z. Uniform field.
3. (∇×A)_z = ∂(B₀x/2)/∂x − ∂(−B₀y/2)/∂y = B₀/2 + B₀/2 = B₀ = 0.20 T. Same B as Exercise 2 from a different A: gauge freedom in action. The two A's differ by a gradient, χ = −B₀xy/2.
4. E = −∇φ − ∂A/∂t = E₀ x-hat + E₁ z-hat = (1000, 0, 200) V/m. B = ∇×A = 0, since A depends only on t, not position. A spatially uniform, time-varying A produces E with no B — an idealisation, useful for thinking, not a field a finite source makes everywhere.
5. A' = A + ∇χ = A, since χ depends only on t and its gradient is zero. φ' = φ − ∂χ/∂t = φ − 6.0t (in the suppressed units). E' = −∇φ' − ∂A'/∂t = −∇φ − ∂A/∂t = E, because ∇(6.0t) = 0. B' = B. Potentials shifted, fields untouched.
6. For A = A_z(r) z-hat, ∇×A circles the axis with magnitude −dA_z/dr. Here −d/dr[−(μ₀I/2π)ln(r/r₀)] = μ₀I/(2πr), matching the wire's B, direction by right-hand rule. The arbitrary r₀ is gauge/reference freedom: changing it adds a constant to A, a gradient of χ proportional to z.
7. ∇²φ = −ρ/ε₀ (Poisson's equation) and ∇²A = 0 with J = 0, so A can be taken as zero for a purely static charge distribution. Electrostatics recovered.
8. Error is of order the EMF around the lead loop, 0.010 V. In potential terms, the meter responds to ∫E·dl along its leads, which includes −∫(∂A/∂t)·dl, path-dependent when changing flux threads the loop; φ difference alone is not what is measured. Keep lead loops small and twisted to minimise enclosed flux.

## Summary

Potentials B = ∇×A and E = −∇φ − ∂A/∂t satisfy Gauss's law for B and Faraday's law automatically. Gauge transformations A → A + ∇χ, φ → φ − ∂χ/∂t leave fields unchanged; Lorenz and Coulomb gauges spend that freedom differently, Lorenz giving wave equations for both potentials at speed c. You can now compute fields from simple potentials, verify gauge invariance, and state when voltage is path-dependent. Forward: Topic 8 takes the source-free Maxwell equations and derives the prediction that made the theory famous — electromagnetic waves at the speed of light.
