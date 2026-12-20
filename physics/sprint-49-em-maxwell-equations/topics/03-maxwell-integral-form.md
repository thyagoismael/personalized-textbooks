# Topic 3 — Maxwell's Equations in Integral Form

A radio transmitter in an equatorial town and a receiver across town share no wire. Between them is air, mostly empty space. Yet energy and information cross. The complete rules for that crossing fit in four equations. This topic writes them together, in integral form — fluxes through surfaces and circulations around loops — because integral form is what you compute with when symmetry helps, and because it states global facts plainly: what is enclosed, what passes through, what circulates. Topic 4 then shrinks the surfaces and loops to points and gets the differential form. Same physics, two lenses.

## The four equations, vacuum form

For fields E and B in vacuum, with enclosed charge Q_enc, conduction current I_enc through a surface bounded by loop C, electric flux Φ_E and magnetic flux Φ_B through that surface:

| Law | Equation | Source |
|---|---|---|
| Gauss (E) | ∫ E · dA = Q_enc/ε₀ | charge |
| Gauss (B) | ∫ B · dA = 0 | none |
| Faraday | ∫_C E · dl = −dΦ_B/dt | changing B |
| Ampère–Maxwell | ∫_C B · dl = μ₀I_enc + μ₀ε₀ dΦ_E/dt | current, changing E |

The first two integrals are over closed surfaces; the last two are line integrals around closed loops, with fluxes through any surface the loop bounds. That last phrase, "any surface", is now safe: Topic 2's displacement term guarantees every choice of surface gives the same answer, for Faraday's law because B flux through two surfaces sharing a loop differs by flux through a closed surface, which is zero by Gauss's law for B. The four equations are mutually consistent; each protects the others from ambiguity. That interlocking is a sign the set is complete, not a list of separate observations.

Read the set as a machine. Charges and currents are inputs. Fields are outputs. But the fields also feed back: a changing B is a source for circulating E, and a changing E is a source for circulating B. Once started, the two fields can sustain each other in empty space, each generating the other. That self-sustaining possibility is the electromagnetic wave of Topic 8. In a static situation the time derivatives vanish and the set splits into electrostatics (Laws 1 and 3 with zero right side) and magnetostatics (Laws 2 and 4), which is why your earlier sprints could treat them separately.

## Matter: the fields D and H

Real devices contain dielectrics and magnetic materials. Bound charge in a dielectric and bound current in a magnetised material are real sources, but tracking every molecule is hopeless. Two auxiliary fields package the material response. The **electric displacement field** is D = ε₀E + P, where **polarisation** P is dipole moment per unit volume of the material. The **magnetic field strength** is H = B/μ₀ − M, where **magnetisation** M is magnetic dipole moment per unit volume. In terms of D and H, Maxwell's equations count only **free** charge and **free** current — charge and current you place and control, as opposed to bound charge that shifts within molecules:

$$ ∫ D · dA = Q_free,enc $$
$$ ∫_C H · dl = I_free,enc + d/dt ∫ D · dA $$

while Gauss's law for B and Faraday's law keep their E and B forms unchanged. For a linear dielectric, D = εE with ε = ε_rε₀; for a linear magnetic material, B = μH with μ = μ_rμ₀. Capacitors with dielectric (PHYS-045) and inductors with iron cores are computed this way: solve for D or H from free sources, then get E or B from the material relation. The displacement current in matter is d/dt of D flux, which includes both the vacuum term ε₀ dΦ_E/dt and the polarisation current from shifting bound charge. One warning: D and H are conveniences, not more fundamental than E and B. The force on a charge is always q(E + v × B). No charge ever feels D or H directly.

> **Misconception:** "D is the real electric field inside a material and E is an approximation." Backwards. E and B exert forces and carry the physics; D and H are accounting devices that hide bound sources. They are extremely useful accounting, but a test charge responds to E, full stop.

## Using integral form: when it works

Integral form gives exact answers when symmetry lets you pull the field magnitude out of the integral: spherical, cylindrical, and planar symmetry for flux laws; circular or rectangular loops with constant tangential field for circulation laws. That is how every field formula in PHYS-043 to PHYS-048 was derived. When symmetry fails — an oddly shaped antenna, a motor with slotted iron — integral laws remain true but stop being a calculator. Then you use the differential form (Topic 4) solved numerically, which is what electromagnetic simulation software does. Knowing which regime you are in is half of engineering judgement: do not grind a numerical simulation for a coaxial cable, and do not force a symmetry formula onto a shape that has no symmetry.

## Sources, fields, and completeness

Given charges and currents everywhere for all time, plus fields at one instant and conditions at boundaries, Maxwell's equations determine E and B everywhere thereafter. That is a strong claim: classical electromagnetism is a closed theory. It needs one more ingredient to be fully predictive in matter — the **constitutive relations** linking D to E and B to H for the material at hand, which are measured properties, not derived from Maxwell. Vacuum needs none: D = ε₀E and H = B/μ₀ exactly. Also note the Lorentz force law, F = q(E + v × B), is a separate statement about how fields act on charges; Maxwell's equations say how charges and changing fields create fields. Together they are the whole classical theory, and they underlie every electrical machine, circuit, and radio ever built. Quantum mechanics later corrects them at atomic scales and for single photons, but does not overturn any engineering calculation in this sprint's regime.

## Worked checks

**Check 1 — D in a dielectric capacitor.** Plates carry free charge density σ_free = 2.0 × 10⁻⁶ C/m², dielectric ε_r = 4.0 between them. A pillbox at the plate gives D = σ_free = 2.0 × 10⁻⁶ C/m² inside. Then E = D/(ε_rε₀) = 2.0 × 10⁻⁶/(4.0 × 8.854 × 10⁻¹²) ≈ 5.6 × 10⁴ V/m. Without dielectric, E would be σ/ε₀ ≈ 2.3 × 10⁵ V/m. The dielectric's bound charge cancels three quarters of the field. Units: D is C/m², dividing by ε in C/(V·m) gives V/m. Correct.

**Check 2 — H in a solenoid core.** A solenoid, n = 1000 turns/m, I = 0.50 A, iron core μ_r = 500 (idealised, unsaturated). Ampère's law for H: H = nI = 500 A/m inside, independent of the core. Then B = μ_rμ₀H = 500 × 4π × 10⁻⁷ × 500 ≈ 0.31 T. The same winding in air gives B = μ₀nI ≈ 6.3 × 10⁻⁴ T. The core multiplies B by μ_r; H is what the winding controls. Real iron saturates near 1–2 T, so μ_r = 500 cannot hold at large H — the constitutive relation is where reality pushes back.

**Check 3 — consistency of surfaces.** Around a charging capacitor, flat surface: I_enc = I, dΦ_E/dt negligible, circulation μ₀I. Balloon surface through the gap: I_enc = 0, ε₀ dΦ_E/dt = I_d = I, circulation μ₀I. Same answer, as Topic 2 established. If your two surfaces ever disagree in a problem, you have dropped a term — usually the displacement current.

## Calculation exercises

1. A closed surface encloses free charge 5.0 μC and bound charge −3.0 μC. Find ∫ D · dA and ∫ E · dA. Explain the difference in one sentence.
2. A dielectric with ε_r = 3.0 fills a capacitor; E between plates is 2.0 × 10⁴ V/m. Find D and the free surface charge density on the plates.
3. A toroid core, μ_r = 200, has H = 300 A/m in the core from its winding. Find B. What H would give the same B in air?
4. A loop bounds a surface through which Φ_B changes at −0.40 Wb/s and Φ_E changes at dΦ_E/dt = 2.0 × 10¹⁰ V·m/s. No conduction current crosses. Find ∫ E · dl and ∫ B · dl around the loop.
5. A coaxial cable carries I = 3.0 A out on the inner conductor and back on the outer shield. Use Ampère–Maxwell (steady current, no displacement term) to state B outside the cable, and B between conductors at r = 0.010 m.
6. A parallel-plate capacitor in vacuum has plate area 0.020 m² and E rising at 5.0 × 10¹¹ V/(m·s). Find dΦ_E/dt, I_d, and the circulation of B around a loop encircling the lead wire.
7. A material has D = 1.0 × 10⁻⁵ C/m² and E = 2.0 × 10⁵ V/m in the same direction. Find ε_r. Is this a plausible ordinary dielectric?
8. A solenoid in air, n = 2000/m, must produce B = 0.020 T. Find I. If a core with μ_r = 100 is inserted (assume no saturation), what I gives the same B?

## Essay prompts

1. The four equations interlock: Gauss's law for B guarantees Faraday's law does not depend on the choice of surface, and the displacement term does the same for Ampère–Maxwell. Explain one of these guarantees in your own words. Why does surface-independence matter for a physical law?
2. D and H hide bound charge and bound current. What do you gain by hiding them, and what do you risk forgetting? Give one device where D/H thinking is the right tool and one question where only E and B will do.
3. Maxwell's equations plus the Lorentz force law are called a complete classical theory, yet engineers still measure material properties. Where exactly does measurement enter, and why does that not make the theory incomplete?

## Solutions

1. ∫ D · dA = Q_free = 5.0 μC. ∫ E · dA = Q_total/ε₀ = (5.0 − 3.0) × 10⁻⁶/8.854 × 10⁻¹² ≈ 2.3 × 10⁵ N·m²/C. D counts only free charge; E counts all charge, free plus bound.
2. D = ε_rε₀E = 3.0 × 8.854 × 10⁻¹² × 2.0 × 10⁴ ≈ 5.3 × 10⁻⁷ C/m². Free surface charge density σ_free = D ≈ 5.3 × 10⁻⁷ C/m².
3. B = μ_rμ₀H = 200 × 4π × 10⁻⁷ × 300 ≈ 0.075 T. In air, H = B/μ₀ = 0.075/(4π × 10⁻⁷) ≈ 6.0 × 10⁴ A/m, two hundred times larger, as μ_r requires.
4. ∫ E · dl = −dΦ_B/dt = +0.40 V. ∫ B · dl = μ₀ε₀ dΦ_E/dt = 4π × 10⁻⁷ × 8.854 × 10⁻¹² × 2.0 × 10¹⁰ ≈ 2.2 × 10⁻⁷ T·m. The displacement term is tiny unless flux changes extremely fast.
5. Outside: net enclosed current zero, so B = 0 (ideal cable). Between conductors only the inner current is enclosed: B = μ₀I/(2πr) = (4π × 10⁻⁷ × 3.0)/(2π × 0.010) = 6.0 × 10⁻⁵ T, circling the axis.
6. dΦ_E/dt = A dE/dt = 0.020 × 5.0 × 10¹¹ = 1.0 × 10¹⁰ V·m/s. I_d = ε₀ × that ≈ 0.089 A. Circulation around the lead = μ₀I = 4π × 10⁻⁷ × 0.089 ≈ 1.1 × 10⁻⁷ T·m.
7. ε = D/E = 1.0 × 10⁻⁵/2.0 × 10⁵ = 5.0 × 10⁻¹¹ C/(V·m). ε_r = ε/ε₀ ≈ 5.6. Plausible for glass or a ceramic.
8. In air B = μ₀nI, so I = 0.020/(4π × 10⁻⁷ × 2000) ≈ 8.0 A. With μ_r = 100 core, I ≈ 0.080 A for the same B, saturation permitting.

## Summary

Maxwell's equations in integral form: E flux counts charge, B flux is zero, changing B flux drives E circulation, and current plus changing E flux drives B circulation. D and H repackage the laws to count only free sources in matter, with constitutive relations D = εE and B = μH for linear materials. You can now write the full set from memory, choose vacuum or matter form appropriately, and compute with symmetry. Forward: Topic 4 converts each law to differential form, where divergence and curl state what happens at a point.
