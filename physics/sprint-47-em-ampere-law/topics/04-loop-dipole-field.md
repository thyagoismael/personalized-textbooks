# Topic 4 — Field of a Loop and the Magnetic Dipole

Wind wire into a coil and connect a battery: you have built an electromagnet, the working part of relays, motors, loudspeakers, MRI scanners, and every solenoid valve. The building block is a single circular loop. Its field on its axis is one of the few Biot–Savart integrals that finishes cleanly, and far away the loop becomes a **magnetic dipole** — the magnetic counterpart of the electric dipole of PHYS-042, and the correct model for a bar magnet, a compass needle, and (approximately) the Earth.

## Field on the axis of a loop

A circular loop of radius R carries current I. At a point on its axis at distance x from the centre, symmetry does the heavy lifting: for each current element, the element opposite it across the loop contributes a field whose component perpendicular to the axis cancels, while the axial components add. Every element is the same distance √(R² + x²) from the point, and integrating around the circumference 2πR gives

$$ B(x) = μ₀ I R²/(2 (R² + x²)^(3/2)) $$

directed along the axis by the right-hand rule: curl your fingers in the current direction, your thumb points along **B** through the loop. For N tightly wound turns, multiply by N. At the centre (x = 0) this reduces to

$$ B_centre = μ₀ N I/(2R) $$

Note what the centre formula says: smaller radius, stronger field, for the same current and turns. Concentrating the same ampere-turns into a smaller loop raises B. That is a real design lever, limited by wire heating and by how much space the winding itself takes.

Off the axis, the loop's field has no elementary closed form (it needs elliptic integrals), but its shape is easy to picture: field lines pass through the loop in the thumb direction, spread out, and return around the outside, exactly like the field of a bar magnet with its north pole on the thumb side. Inside the loop the field is roughly uniform near the centre; near the wire itself it circles the wire as Topic 2 says it must.

> **Misconception:** "The field inside a loop points from south to north outside and north to south inside, like electric field from positive to negative." Magnetic field lines have no beginnings or ends (Topic 7). Through the loop they go one way (south pole side to north pole side inside the magnet), and outside they return from north to south, closing the curve. A bar magnet is not two magnetic charges; cutting it in half gives two smaller dipoles, never an isolated pole.

## The magnetic dipole moment

Far from the loop (x much larger than R), the axis formula simplifies: (R² + x²)^(3/2) approaches x³, so

$$ B_axis ≈ μ₀ I R²/(2 x³) = (μ₀/4π) × 2μ/x³,  where μ = N I A $$

Here A = πR² is the loop area and **μ**, the **magnetic dipole moment** (units A·m²), points along the axis by the right-hand rule. The combination μ = NIA is the loop's magnetic identity card: far away, only μ matters, not R, N, or I separately. On the equatorial plane (the plane of the loop, far away), the field is

$$ B_equator ≈ −(μ₀/4π) × μ/r³ $$

half the axial magnitude at the same distance and opposite in direction to μ. Compare the electric dipole of PHYS-042: axial field 2kp/r³ along p, equatorial kp/r³ opposite p. The pattern is identical with k replaced by μ₀/4π and p by μ. One pattern, two physics: learn it once, use it twice.

A dipole in an external field feels torque τ = μ × B, tending to align μ with B, and has potential energy U = −μ·B, minimum when aligned — exactly parallel to the electric dipole results, and the reason a compass needle (a dipole) aligns with Earth's field. In a non-uniform field there is also a net force pulling an aligned dipole toward stronger field; that is how a magnet lifts a steel screw, by first magnetising it (Topic 8) and then pulling its induced dipole up the field gradient.

> **Misconception:** "A stronger magnet is just one with more magnetic charge at its poles." There is no magnetic charge in the theory (Topic 7). Strength is dipole moment: for a coil, turns × current × area; for a permanent magnet, the summed atomic moments aligned in the material. Two magnets with the same μ produce the same far field whatever their shape; shape matters near the surface and for how the moment survives abuse.

## Numbers that keep you honest

Earth's field at the surface, about 30 μT at the equator, fits a dipole of moment roughly 8 × 10²² A·m² buried in the core: B = 10⁻⁷ × 8 × 10²²/(6.4 × 10⁶)³ ≈ 3.1 × 10⁻⁵ T. A fridge magnet's moment is of order 0.1–1 A·m². A coil of 200 turns, radius 4 cm, at 0.5 A has μ = 200 × 0.5 × π × (0.040)² ≈ 0.50 A·m² — fridge-magnet class, switchable. An MRI main magnet reaches 1.5–3 T in its bore, some 50,000 times Earth's field, using superconducting coils carrying hundreds of amperes with no resistive loss; the dipole far-field of such a magnet is strong enough that ferromagnetic tools become projectiles metres away, which is why MRI suites control access with the seriousness they do.

The dipole approximation's domain: distance large compared with the source size. At x = 3R on the axis, the exact formula versus dipole formula: exact denominator (R² + 9R²)^(3/2) = (10)^(3/2) R³ ≈ 31.6 R³ against the dipole's x³ = 27 R³ with the same numerator structure — the dipole estimate is high by roughly 15%. At x = 10R the error is about 1.5%. State your ratio, as always.

## Worked checks

**Check 1 — centre of a loop.** R = 0.050 m, I = 2.0 A, N = 1. B = μ₀I/(2R) = (4π × 10⁻⁷ × 2.0)/(0.10) ≈ 2.5 × 10⁻⁵ T = 25 μT, Earth-strength from one loop. With N = 100 turns, R = 0.020 m, I = 1.0 A: B = 4π × 10⁻⁷ × 100 × 1.0/0.040 ≈ 3.1 × 10⁻³ T = 3.1 mT. Turns are cheap field, paid for in wire resistance and heating.

**Check 2 — on axis at x = R.** B = μ₀IR²/(2(2R²)^(3/2)) = B_centre/(2√2) ≈ 0.354 × B_centre. For Check 1's single loop: about 8.9 μT at x = 5 cm. Moving one radius away costs almost two-thirds of the field — loop fields are local, which is why a relay's armature must close the gap to be held firmly.

**Check 3 — dipole far field.** Coil μ = 0.50 A·m², point on axis r = 0.20 m (r/R = 5, dipole approximation fair). B ≈ 10⁻⁷ × 2 × 0.50/(0.20)³ = 10⁻⁷ × 1.0/0.0080 = 1.25 × 10⁻⁵ T = 12.5 μT. On the equator at the same distance: 6.3 μT, opposite direction. Units: (T·m/A)(A·m²)/(m³) = T. Correct.

## Calculation exercises

1. A single loop R = 0.10 m carries I = 5.0 A. Find B at the centre.
2. A coil of N = 200 turns, R = 0.040 m, carries I = 0.50 A. Find B at the centre and its dipole moment μ.
3. For the loop of Exercise 1, find B on the axis at x = 0.10 m. Compare with the centre value as a ratio.
4. A loop R = 0.050 m, I = 2.0 A. Find B on the axis at x = 0.10 m using the exact formula, then using the dipole approximation, and give the percentage error of the approximation.
5. A dipole μ = 0.50 A·m². Find B on its axis and on its equator at r = 0.20 m, with directions relative to μ.
6. Earth's dipole moment is about 8 × 10²² A·m². Estimate B at the magnetic equator at the surface (r = 6.4 × 10⁶ m) and at the magnetic pole (axial point, same r). Compare with the measured roughly 30 μT and 60 μT.
7. A compass needle has μ = 0.010 A·m² in Earth's field B = 50 μT. Find the maximum torque on it and the energy difference between aligned and anti-aligned orientations.
8. Design check: you need B_centre = 10 mT from a coil of R = 0.030 m with I = 2.0 A available. How many turns are needed? What is μ then?

## Essay prompts

1. A bar magnet and a current loop have the same far field. Explain what this equivalence does and does not claim about what is inside the magnet, and why cutting a magnet never isolates a pole.
2. "Doubling the turns of a coil doubles its field, so turns are free." Attack the second half: what limits turns in a real coil wound in a fixed space with a fixed supply voltage?
3. Explain why a compass needle aligns with Earth's field but is not pulled noticeably toward either pole, using torque, energy, and field gradient. Then explain why a steel screw is pulled toward a magnet.

## Solutions

1. B = μ₀I/(2R) = 4π × 10⁻⁷ × 5.0/0.20 ≈ 3.1 × 10⁻⁵ T = 31 μT along the axis, direction by right-hand rule.
2. B_centre = μ₀NI/(2R) = 4π × 10⁻⁷ × 200 × 0.50/0.080 ≈ 1.6 × 10⁻³ T = 1.6 mT. μ = NIA = 200 × 0.50 × π × (0.040)² ≈ 0.50 A·m².
3. x = R, so B = B_centre/(2√2) ≈ 0.354 × 31 μT ≈ 11 μT.
4. Exact: B = μ₀IR²/(2(R² + x²)^(3/2)) = (4π × 10⁻⁷ × 2.0 × 0.0025)/(2 × (0.0125)^(3/2)). Numerator: 6.28 × 10⁻⁹. Denominator: 2 × 1.40 × 10⁻³ = 2.80 × 10⁻³. B ≈ 2.25 × 10⁻⁶ T = 2.25 μT. Dipole: μ = IA = 2.0 × π × 0.0025 ≈ 0.0157 A·m²; B ≈ 10⁻⁷ × 2 × 0.0157/(0.10)³ = 3.14 × 10⁻⁶ T. The dipole estimate is about 40% high at x = 2R — ratio too small for the approximation.
5. Axis: B = 10⁻⁷ × 2 × 0.50/0.0080 = 12.5 μT along μ. Equator: 6.3 μT opposite μ. Factor of two, as with the electric dipole.
6. Equator: B = 10⁻⁷ × 8 × 10²²/(6.4 × 10⁶)³ ≈ 3.1 × 10⁻⁵ T = 31 μT. Pole (axial): twice that, about 62 μT. Both match the measured values well; Earth really is, to first order, a dipole.
7. τ_max = μB = 0.010 × 50 × 10⁻⁶ = 5.0 × 10⁻⁷ N·m. ΔU between anti-aligned and aligned = 2μB = 1.0 × 10⁻⁶ J. Tiny numbers, but the needle's friction is tinier; that is the whole design of a compass.
8. N = B × 2R/(μ₀I) = 0.010 × 0.060/(4π × 10⁻⁷ × 2.0) = 6.0 × 10⁻⁴/2.51 × 10⁻⁶ ≈ 239 turns, so about 240 turns. μ = NIA = 240 × 2.0 × π × (0.030)² ≈ 1.36 A·m².

## Summary

A loop's axial field is B(x) = μ₀NIR²/(2(R² + x²)^(3/2)), with centre value μ₀NI/(2R); far away it is a dipole of moment μ = NIA with axial field (μ₀/4π)(2μ/r³) and equatorial field half as large and reversed, torque μ × B and energy −μ·B. You can now compute coil fields, use the dipole model with a stated distance ratio, and read a bar magnet as a dipole. Forward: Topic 5 states Ampère's law, the symmetry tool that makes wires, solenoids, and toroids one-line calculations.
