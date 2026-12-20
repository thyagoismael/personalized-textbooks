# Topic 3 — Plane Electromagnetic Waves and the E/B Relation

Far from a radio transmitter, the wavefronts are nearly flat sheets sweeping past you, like surf approaching a beach seen from far away. Locally, over a few wavelengths, curvature is negligible and the wave is well described as a **plane wave**: fields depend on one coordinate and time, and are uniform over planes perpendicular to the travel direction. Sunlight at Earth, a laser beam over a bench, and the wave inside a waveguide to a first approximation are all treated this way. This topic fixes the geometry: which way E points, which way B points, how their sizes are locked together, and how to write the wave so that directions are never guessed.

## The plane wave, written down

Take a wave travelling in the +z direction in vacuum, with E along x. Then:

$$ E = E₀ cos(kz − ωt) in the x-direction $$

$$ B = B₀ cos(kz − ωt) in the y-direction $$

with ω = ck, k = 2π/λ. **E₀** and **B₀** are the **amplitudes**, the maximum values, always positive by convention. The argument (kz − ωt) is the **phase**, in radians. Points of constant phase satisfy kz − ωt = constant, so z increases with t at speed ω/k = c: the pattern moves in +z. Changing the sign, cos(kz + ωt), gives travel in −z. A common equivalent form uses sine instead of cosine; that only shifts the phase origin.

Three geometric facts, each forced by Maxwell's equations, define the wave:

- E is perpendicular to the direction of travel.
- B is perpendicular to the direction of travel.
- E is perpendicular to B.

A wave with fields perpendicular to travel is **transverse**. Sound in air is longitudinal, compressions along travel; electromagnetic waves in vacuum are transverse, and Topic 1, Exercise 8 showed why a longitudinal E cannot satisfy ∇·E = 0 in source-free vacuum. The orientation rule that fixes the remaining sign is:

$$ direction of travel = direction of E × B $$

For E along +x and B along +y, E × B points along +z, using x̂ × ŷ = ẑ. If E is along +x and the wave travels in −z, then B must be along −y. Given any two of the three directions — travel, E, B — the third is determined. Never assign them independently.

> **Misconception:** "E and B take turns: E peaks, then converts into B, then back, like energy sloshing in an LC circuit." In a travelling plane wave in vacuum, E and B peak at the same place and time and pass through zero together; they are in phase. The LC-like exchange describes a standing wave or a resonator, where E and B are 90 degrees out of phase in time. Confusing the two gives wrong energy and intensity results in Topic 4.

## The magnitude relation: E = cB

Faraday's law applied to the plane wave gives the size relation. The curl of E has magnitude kE₀ (spatial variation over scale 1/k), and ∂B/∂t has magnitude ωB₀. Equating, kE₀ = ωB₀, so:

$$ E₀/B₀ = ω/k = c,        E = cB at every instant $$

The Ampère–Maxwell law gives the same relation, a consistency check, not new information. In SI units E and B have different units, so the factor c carries the conversion: E in V/m, B in tesla, c in m/s, and (m/s)(T) = V/m. Numerically B is small: sunlight with E₀ around 1000 V/m has B₀ = E₀/c ≈ 3.3 × 10⁻⁶ T, about a tenth of Earth's magnetic field. That does not mean B is unimportant. Topic 4 shows electric and magnetic energy densities are exactly equal in the wave. Small B, multiplied by the large constants in the energy formula, carries half the energy.

In a material with refractive index n, the relation becomes E = vB = (c/n)B, for a simple non-magnetic dielectric. The geometry — transverse, mutually perpendicular, E × B along travel — survives. What changes is speed, wavelength, and the E/B ratio.

A useful companion quantity is the **wave impedance** of vacuum:

$$ Z₀ = μ₀c = √(μ₀/ε₀) ≈ 377 Ω $$

It is the ratio E/H, where H = B/μ₀ is the magnetic field strength in A/m. Antenna engineers use 377 Ω the way circuit engineers use a resistor value: it sets how much power a given E field carries, Topic 4, and how antennas couple to free space. It is not a resistance that dissipates heat; vacuum absorbs nothing. It is a ratio of field amplitudes, with units of ohms.

## Phase, wavelength, and what a detector sees

At a fixed point, E oscillates sinusoidally in time with period T = 1/f. At a fixed instant, E varies sinusoidally in space with wavelength λ. A detector slower than the oscillation — your eye for visible light, a thermal power meter, most antennas followed by rectification — responds to a time average, typically of E², which is why intensity in Topic 4 involves E₀²/2. The factor 1/2 is the average of cos² over a cycle. Remember where it comes from and you will not drop it or double it.

Superposition applies: two plane waves add field by field. Two waves of equal amplitude travelling in opposite directions give a standing wave, with nodes where E is always zero. That is the pattern inside a microwave oven, a laser cavity, and the space in front of a metal reflector. Interference — bright and dark fringes, antenna array patterns, anti-reflection coatings — is superposition of plane waves with different phases. If you can write each wave with correct direction, phase, and E/B relation, superposition is bookkeeping. If the directions are wrong, no bookkeeping saves the answer.

> **Misconception:** "B is a minor side effect because its numerical value in tesla is tiny compared with E in volts per metre." Comparing numbers in different units is meaningless. The correct comparisons are energy densities, which are equal, and forces on a charge: F_electric = qE versus F_magnetic = qvB = qvE/c. For a slow charge, v far below c, the electric force dominates, which is why antennas and eyes respond mainly to E. For energy transport, both fields are equal partners.

## Worked checks

**Check 1 — sunlight fields.** Take E₀ = 1000 V/m as a round value for strong sunlight. B₀ = E₀/c = 1000/(3.00 × 10⁸) = 3.3 × 10⁻⁶ T. Earth's field is about 5 × 10⁻⁵ T, so the wave's B amplitude is about 7 percent of Earth's static field, oscillating 5 × 10¹⁴ times per second. A compass ignores it because the average is zero and it cannot respond at that frequency.

**Check 2 — direction drill.** A wave travels in +x, with E along +z. Find B. Travel direction is E × B direction, so ẑ × B must point along +x. Since ẑ × ŷ = −x̂ and ẑ × (−ŷ) = +x̂, B is along −y. Check with cyclic order x, y, z: E × B along travel is the only rule needed; do not memorise cases.

**Check 3 — phase and distance.** Two points along the travel direction are separated by λ/4. Their phase difference is k(λ/4) = (2π/λ)(λ/4) = π/2, ninety degrees. When E is maximum at one point, it is zero at the other. Separation λ/2 gives phase π: E opposite in sign. These two cases, quarter-wave and half-wave, recur in antennas, coatings, and interferometers.

## Calculation exercises

1. A plane wave in vacuum has E₀ = 300 V/m. Find B₀. If instead B₀ = 1.0 × 10⁻⁷ T, find E₀.
2. A wave travels in +y with E along +z. State the direction of B, and justify with E × B.
3. A wave has λ = 3.0 cm in vacuum. Find f, k, ω, and period T.
4. Write E(z,t) and B(z,t), with directions, for a wave travelling in −z, E along +y, E₀ = 50 V/m, f = 1.0 GHz.
5. In glass, n = 1.50, a wave has E₀ = 600 V/m. Find B₀ in the glass, using E = (c/n)B.
6. Two points are 0.75 m apart along the travel direction of a 100 MHz wave in vacuum. Find the phase difference in radians and degrees.
7. An electron moves at v = 1.0 × 10⁶ m/s perpendicular to B in a wave with E₀ = 1000 V/m. Compare maximum magnetic force qvB₀ with maximum electric force qE₀. Repeat for v = 0.10c.
8. Using Z₀ = 377 Ω and H₀ = E₀/Z₀, find H₀ for E₀ = 377 V/m, then B₀ = μ₀H₀, and confirm E₀/B₀ = c.

## Essay prompts

1. Explain why a vacuum electromagnetic wave must be transverse, using ∇·E = 0 and ∇·B = 0 in words. Why is sound in air allowed to be longitudinal?
2. A student says B can be ignored because B₀ for sunlight is only microteslas. Refute this with energy and with the force comparison, stating when the electric force genuinely does dominate.
3. Explain the difference between a travelling plane wave and a standing wave formed by two opposite travelling waves: phase relation of E and B, energy flow, and one device that uses each.

## Solutions

1. B₀ = 300/(3.00 × 10⁸) = 1.0 × 10⁻⁶ T. Conversely E₀ = cB₀ = 3.00 × 10⁸ × 1.0 × 10⁻⁷ = 30 V/m.
2. E × B must point along +y. ẑ × x̂ = ŷ, so B is along +x.
3. f = c/λ = 3.00 × 10⁸/0.030 = 1.0 × 10¹⁰ Hz = 10 GHz. k = 2π/0.030 = 209 rad/m. ω = 2πf = 6.28 × 10¹⁰ rad/s. T = 1.0 × 10⁻¹⁰ s.
4. Travel −z, E along +y: ŷ × B must point along −z; ŷ × x̂ = −ẑ, so B along +x. k = 2πf/c = 20.9 rad/m, ω = 6.28 × 10⁹ rad/s, B₀ = 50/(3.00 × 10⁸) = 1.67 × 10⁻⁷ T. E = 50 cos(kz + ωt) ŷ V/m; B = 1.67 × 10⁻⁷ cos(kz + ωt) x̂ T. The plus sign gives travel in −z.
5. B₀ = nE₀/c = 1.50 × 600/(3.00 × 10⁸) = 3.0 × 10⁻⁶ T.
6. λ = c/f = 3.0 m. Phase difference = kΔz = (2π/3.0)(0.75) = π/2 rad = 90 degrees.
7. Ratio F_magnetic/F_electric = vB₀/E₀ = v/c. For v = 1.0 × 10⁶ m/s, ratio = 0.0033, electric dominates. For v = 0.10c, ratio = 0.10. Only near c do the forces become comparable for a charge moving with the wave geometry.
8. H₀ = 377/377 = 1.0 A/m. B₀ = μ₀H₀ = 1.257 × 10⁻⁶ T. E₀/B₀ = 377/(1.257 × 10⁻⁶) = 3.00 × 10⁸ m/s = c. Consistent.

## Summary

A plane wave in vacuum is transverse: E perpendicular to B, both perpendicular to travel, with travel along E × B, E and B in phase, and E = cB at every instant. In matter, E = (c/n)B. Vacuum impedance Z₀ ≈ 377 Ω links E and H. You can now write a plane wave with correct directions, convert between E₀ and B₀, and compute phase differences from path differences. Forward: Topic 4 asks how much energy this wave carries, and in which direction it flows — the Poynting vector.
