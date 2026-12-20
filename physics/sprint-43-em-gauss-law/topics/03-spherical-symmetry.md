# Topic 3 — Spherical Symmetry: Shells and Solid Spheres

A metal ball charged on a laboratory bench, a spherical water droplet carrying charge, the terminal sphere of a Van de Graaff generator: all share one feature. Nothing in the setup picks out a special direction. Rotate the whole arrangement and it looks the same. That symmetry forces the electric field to point radially, toward or away from the centre, with magnitude depending only on distance r from the centre. Once that is established, Gauss's law becomes arithmetic: choose a spherical Gaussian surface of radius r, concentric with the charge, and E is constant and perpendicular everywhere on it. This topic derives the field of a point charge, a charged shell, and a uniformly charged solid sphere in one pattern, and shows why the interior of a shell is field-free.

## The symmetry argument and the master formula

**Spherical symmetry** means the charge distribution depends only on distance from a centre, not on direction: ρ may vary with r, but at fixed r it is the same in every direction. A point charge, a uniformly charged spherical shell, and a uniformly charged solid ball all qualify. By symmetry **E** must be radial, **E** = E(r) r̂, where r̂ points outward; a tangential component would pick a preferred sideways direction, which the setup does not have. Also E(r) is the same at every point of a concentric sphere of radius r.

Choose that sphere as Gaussian surface S. Then **E** is parallel to d**A** everywhere, magnitude constant, so ∫_S **E** · d**A** = E(r) × 4πr². Gauss's law gives E(r) × 4πr² = Q_enc(r)/ε₀, where Q_enc(r) is charge inside radius r. Therefore

$$ E(r) = Q_enc(r) / (4π ε₀ r²) = k Q_enc(r) / r² $$

with direction outward if Q_enc is positive, inward if negative. Read it as: at radius r, the field is exactly as if all enclosed charge sat at the centre, and charge outside r contributes nothing to E(r). That second clause surprises people. A uniform shell outside you produces fields at your location from its near and far sides that cancel exactly. It is a consequence of the inverse-square law, and Gauss's law packages it in one line. The formula holds for any spherically symmetric distribution, uniform or not, as long as you can compute Q_enc(r).

## Three standard cases

**Point charge or outside any spherical distribution.** If r is outside all the charge, Q_enc = Q_total, so E = kQ/r², Coulomb's field from the previous sprint, now derived rather than assumed. A charged conducting sphere, charge on its surface, behaves outside exactly like a point charge at its centre. This is why sphere size does not matter for far field, only total charge and distance from centre, a fact used constantly in high-voltage estimates.

**Uniform spherical shell.** Charge Q spread on a shell of radius R, surface density σ = Q/(4πR²). Outside, r > R: E = kQ/r². Inside, r < R: the Gaussian sphere encloses no charge, Q_enc = 0, so E = 0 everywhere inside the shell. Not small, not approximately: zero, for a uniform shell, even off-centre. The near side of the shell is closer and pulls harder per area, but there is less of it in that direction; inverse-square geometry balances exactly. A charged hollow conductor is this case with charge free to move, Topic 6.

**Uniform solid sphere.** Charge Q spread through volume, density ρ = Q/((4/3)πR³), radius R. Outside: E = kQ/r² as always. Inside, r < R: enclosed charge is the fraction (r/R)³ of Q, so Q_enc = Q r³/R³ and

$$ E(r) = k Q r / R³ = ρ r / (3 ε₀), r < R $$

The interior field grows linearly with r, zero at the centre, maximum at the surface, where it matches kQ/R² from outside. There is no jump at the surface for a volume distribution, because σ there is zero; contrast a shell, where E jumps from 0 inside to kQ/R² outside, a discontinuity of σ/ε₀, previewing Topic 7. Linear interior field means a charge inside a uniform sphere feels a restoring force proportional to displacement, like a spring. Tunnel through a uniformly charged sphere, ignoring gravity and friction, and a charge would oscillate harmonically. The same mathematics describes gravity inside a uniform planet.

> **Misconception:** "Inside a charged shell the field is zero because the shell's charges are far away or shielded by the metal." Distance and shielding are not the reason; a non-conducting plastic shell with fixed uniform charge also has E = 0 inside, and points near the inner wall are not far from charge at all. The cancellation is geometric and exact only because the force law is inverse-square. If Coulomb's law were 1/r³, shell interiors would have field, and Gauss's law in this form would fail. The zero is evidence for the exponent 2.

Another error: using r measured from the surface instead of the centre. Every formula here uses distance from the centre. A point 5 cm above a sphere of radius 10 cm is at r = 15 cm. Forgetting the radius is the most common numerical slip in sphere problems.

## Worked checks

**Check 1 — outside a charged sphere.** Q = +4.0 μC on a sphere, field at r = 0.20 m from centre: E = kQ/r² = 8.99 × 10⁹ × 4.0 × 10⁻⁶/0.040 ≈ 9.0 × 10⁵ N/C, radially outward. Check via flux: E × 4πr² = 9.0 × 10⁵ × 0.503 ≈ 4.5 × 10⁵ N·m²/C, and Q/ε₀ = 4.0 × 10⁻⁶/8.85 × 10⁻¹² ≈ 4.5 × 10⁵. Consistent.

**Check 2 — inside a solid sphere.** Uniform solid sphere R = 0.10 m, Q = +8.0 μC. At r = 0.050 m, halfway out: E = kQr/R³ = 8.99 × 10⁹ × 8.0 × 10⁻⁶ × 0.050/0.0010 ≈ 3.6 × 10⁶ N/C outward. At the surface E = kQ/R² ≈ 7.2 × 10⁶ N/C, exactly double, as linear growth requires. At the centre, E = 0. Note these fields exceed air breakdown, about 3 × 10⁶ N/C; a real sphere in air would discharge before holding this charge. The mathematics is fine; the material limit is separate, and checking it is engineering judgement.

**Check 3 — density form.** A solid sphere has ρ = 2.0 × 10⁻⁶ C/m³, R = 0.15 m. Surface field E = ρR/(3ε₀) = 2.0 × 10⁻⁶ × 0.15/(3 × 8.85 × 10⁻¹²) ≈ 1.13 × 10⁴ N/C. At r = 0.050 m inside, E = ρr/(3ε₀) ≈ 3.8 × 10³ N/C, one third of surface value at one third of radius. Units: (C/m³ × m)/(C²/(N·m²)) = N/C, correct.

## Calculation exercises

1. A spherical distribution carries Q = +4.0 μC total. Find E at r = 0.20 m and r = 0.40 m from the centre, both outside the charge.
2. A shell of radius R = 0.10 m carries Q = −3.0 μC uniformly. Find E at r = 0.050 m, just outside r = 0.10 m, and r = 0.30 m, with directions.
3. A uniform solid sphere R = 0.10 m, Q = +8.0 μC. Find E at r = 0, 0.050 m, 0.10 m, and 0.20 m.
4. A uniform solid sphere has ρ = 2.0 × 10⁻⁶ C/m³ and R = 0.15 m. Find total Q, E at the surface, and E at r = 0.050 m.
5. Outside a spherical charge distribution, E = 4000 N/C at r = 0.50 m, outward. Find total charge Q.
6. Two concentric shells: inner radius 0.050 m with Q₁ = +2.0 μC, outer radius 0.15 m with Q₂ = −5.0 μC. Find E at r = 0.030 m, 0.10 m, and 0.20 m.
7. A uniform solid sphere, density ρ = 3.0 × 10⁻⁶ C/m³, has a spherical cavity whose centre is displaced d = 0.020 m from the sphere centre. Show from superposition that E inside the cavity is uniform, magnitude ρd/(3ε₀), and compute it. State its direction relative to the displacement.
8. A conducting sphere radius 0.080 m in air, breakdown field 3.0 × 10⁶ N/C. Find the maximum charge before the surface field reaches breakdown, and the surface charge density then.

## Essay prompts

1. Explain why E = 0 inside a uniform charged shell without saying "shielding", using near-side versus far-side charge and the inverse-square law. What would change if the force law fell as 1/r³?
2. "At radius r, only enclosed charge matters." Attack the sloppy version of this claim: enclosed charge determines E(r) only under what condition, and what does outside charge still affect in general?
3. A charge in a tunnel through a uniformly charged solid sphere oscillates like a mass on a spring. Explain why, identifying the restoring force and what sets the period. Compare with gravity inside a uniform planet.

## Solutions

1. E = kQ/r². At 0.20 m: 8.99 × 10⁹ × 4.0 × 10⁻⁶/0.040 ≈ 9.0 × 10⁵ N/C outward. At 0.40 m: one quarter, ≈ 2.2 × 10⁵ N/C outward.
2. Inside shell r = 0.050 m: E = 0. Just outside surface: E = k|Q|/R² = 8.99 × 10⁹ × 3.0 × 10⁻⁶/0.010 ≈ 2.7 × 10⁶ N/C, inward because Q is negative. At r = 0.30 m: ≈ 3.0 × 10⁵ N/C inward.
3. r = 0: 0. r = 0.050 m inside: E = kQr/R³ ≈ 3.6 × 10⁶ N/C. Surface r = 0.10 m: kQ/R² ≈ 7.2 × 10⁶ N/C. Outside r = 0.20 m: kQ/r² ≈ 1.8 × 10⁶ N/C. All outward. Continuity at surface: interior formula at r = R gives kQ/R², matching exterior.
4. Q = ρ(4/3)πR³ = 2.0 × 10⁻⁶ × 0.0141 ≈ 2.8 × 10⁻⁸ C. Surface E = ρR/(3ε₀) ≈ 1.13 × 10⁴ N/C. At r = 0.050 m: E = ρr/(3ε₀) ≈ 3.8 × 10³ N/C.
5. Q = Er²/k = 4000 × 0.25/8.99 × 10⁹ ≈ 1.1 × 10⁻⁷ C = 0.11 μC, positive since E is outward.
6. r = 0.030 m: inside both shells, Q_enc = 0, E = 0. r = 0.10 m: Q_enc = +2.0 μC, E = k(2.0 × 10⁻⁶)/0.010 ≈ 1.8 × 10⁶ N/C outward; outer shell contributes nothing here. r = 0.20 m: Q_enc = −3.0 μC, E = 8.99 × 10⁹ × 3.0 × 10⁻⁶/0.040 ≈ 6.7 × 10⁵ N/C inward.
7. Treat cavity as full sphere density +ρ plus a smaller sphere density −ρ centred at cavity centre. Inside the cavity, field from full sphere is ρ**r**/(3ε₀) measured from main centre; field from negative sphere is −ρ**r'**/(3ε₀) from cavity centre. Difference: ρ(**r** − **r'**)/(3ε₀) = ρ**d**/(3ε₀), constant. Magnitude = 3.0 × 10⁻⁶ × 0.020/(3 × 8.85 × 10⁻¹²) ≈ 2.3 × 10³ N/C, direction from main centre toward cavity centre for positive ρ.
8. Surface E = kQ/R² = 3.0 × 10⁶ gives Q = 3.0 × 10⁶ × 0.0064/8.99 × 10⁹ ≈ 2.1 × 10⁻⁶ C. σ = Q/(4πR²) = 2.1 × 10⁻⁶/0.0804 ≈ 2.7 × 10⁻⁵ C/m². Check: σ/ε₀ = 2.7 × 10⁻⁵/8.85 × 10⁻¹² ≈ 3.0 × 10⁶ N/C, consistent with Topic 7.

## Summary

Spherical symmetry forces radial **E** with E(r) = kQ_enc(r)/r²: outside any spherical distribution it acts like a point charge, inside a uniform shell it is zero, and inside a uniform solid sphere it grows linearly, E = ρr/(3ε₀). Charge outside your radius contributes nothing to E at that radius. You can now handle shells, solid spheres, concentric combinations, and cavities by superposition, measuring r from the centre. Forward: Topic 4 does the same for cylindrical symmetry, the charged wire and coaxial cable.
