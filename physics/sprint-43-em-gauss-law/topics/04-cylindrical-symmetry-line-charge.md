# Topic 4 — Cylindrical Symmetry: Line Charge and Coaxial Geometry

A long straight wire carrying static charge, a power-line conductor, the inner conductor of a coaxial cable: near the middle of a long cylinder, far from its ends, the setup looks the same after sliding along the axis or rotating around it. That is cylindrical symmetry. It forces the field to point radially outward or inward from the axis, with magnitude depending only on distance r from the axis. Gauss's law with a coaxial cylindrical Gaussian surface then gives the field in two lines, reproducing the infinite-line result you integrated painfully in the previous sprint, and extending it to solid cylinders and coaxial shells. The practical question, when a real finite wire counts as "infinite", is a ratio question, and this topic treats it as one.

## Symmetry, Gaussian cylinder, and the line-charge field

**Cylindrical symmetry** means charge density depends only on distance r from an axis: not on angle around the axis, and not on position along it. The last condition is exact only for an infinitely long distribution; for a real wire it is an approximation valid near the middle when r is much smaller than the length. By symmetry **E** is radial from the axis, **E** = E(r) r̂, with no component along the axis and none around it, since either would pick a preferred direction the setup lacks.

Choose as Gaussian surface S a cylinder of radius r and length L, coaxial with the charge, closed by flat caps at each end. Flux crosses only the curved side: on the caps **E** is radial, perpendicular to the cap normals which point along the axis, so cap flux is zero. On the curved side **E** is parallel to d**A** and constant in magnitude, area 2πrL, so ∫_S **E** · d**A** = E(r) × 2πrL. Gauss's law: E(r) × 2πrL = Q_enc/ε₀. For a line charge with **linear charge density** λ, charge per unit length in C/m, the enclosed charge in length L is Q_enc = λL. The arbitrary L cancels:

$$ E(r) = λ / (2π ε₀ r) = 2kλ / r $$

directed radially outward for positive λ, inward for negative. Compare the point charge, 1/r²: the line field falls as 1/r, slower, because moving away from a line you still see charge stretching in both directions along it; flux spreads over cylinder area proportional to r, not sphere area proportional to r². At r = 0.050 m from λ = 20 nC/m, E = 2 × 8.99 × 10⁹ × 20 × 10⁻⁹/0.050 ≈ 7.2 × 10³ N/C. Doubling distance halves the field. Surface field λ/(2π ε₀ R) sets corona onset on power lines; bundled conductors increase effective radius to lower it.

The same master pattern handles other radial profiles. For a uniformly charged solid cylinder, volume density ρ, radius R: inside, r < R, enclosed charge per length is ρπr², giving E(r) = ρr/(2ε₀), linear in r like the solid sphere but with factor 2 instead of 3, because area grows as r² in two dimensions rather than volume as r³ in three. Outside, r > R, enclosed charge per length is the full λ = ρπR², and E = λ/(2π ε₀ r), as if all charge were on the axis. A cylindrical shell, charge on its surface, has E = 0 inside and line-charge field outside, the cylindrical twin of the spherical shell. Concentric cylinders superpose by enclosed λ: at radius r, only charge inside r counts.

## Finite wires: when "infinite" is honest

No wire is infinite. On a finite line's perpendicular bisector, exact field is the infinite-line value times (L/2)/sqrt(r² + (L/2)²). For L = 20 m, r = 0.050 m, that factor differs from 1 by about one part in 10⁵. For L = 0.40 m, r = 0.10 m, it is ≈ 0.89, and near ends **E** gains an axial component, breaking symmetry. Far away, r much larger than L, the wire is a point charge Q = λL, E falling as 1/r². Compare r with L, state the regime, then choose. Gauss's law stays true for finite wires, flux = Q_enc/ε₀, but without symmetry it does not yield E point by point: true versus useful, Topic 8.

> **Misconception:** "Gauss's law derived E = 2kλ/r, so it must hold for any charged rod." The derivation used cylindrical symmetry twice: E radial, and E constant over the Gaussian cylinder's side. A short rod has neither property except approximately near its midpoint. Applying 2kλ/r at a point beyond the rod's end, or far away where point-charge behaviour takes over, is not Gauss's law failing; it is the symmetry assumption failing. Check r against L before using the formula, every time.

A second error is measuring r from the wire's surface. In E = 2kλ/r, r is distance from the axis. For a thick conductor of radius 2 cm, a point 3 cm above the surface is at r = 5 cm. The same slip as spheres, same fix: draw the axis, measure from it.

## Worked checks

**Check 1 — line field and scaling.** λ = +20 nC/m, r = 0.050 m: E = 2kλ/r = 2 × 8.99 × 10⁹ × 20 × 10⁻⁹/0.050 ≈ 7.2 × 10³ N/C outward. At r = 0.10 m, E ≈ 3.6 × 10³ N/C. Units: kλ/r has units (N·m²/C²)(C/m)/m = N/C, correct. Flux check: E × 2πrL for L = 1.0 m gives 7.2 × 10³ × 0.314 ≈ 2.26 × 10³ N·m²/C, and Q_enc/ε₀ = 20 × 10⁻⁹/8.85 × 10⁻¹² ≈ 2.26 × 10³. Consistent.

**Check 2 — solid cylinder, inside and out.** ρ = 1.0 × 10⁻⁶ C/m³, R = 0.040 m. Surface field from inside formula: E = ρR/(2ε₀) = 1.0 × 10⁻⁶ × 0.040/(2 × 8.85 × 10⁻¹²) ≈ 2.3 × 10³ N/C. At r = 0.020 m inside, half that, ≈ 1.1 × 10³ N/C. Outside at r = 0.080 m: λ = ρπR² = 1.0 × 10⁻⁶ × 5.03 × 10⁻³ ≈ 5.0 × 10⁻⁹ C/m, E = 2kλ/r ≈ 2 × 8.99 × 10⁹ × 5.0 × 10⁻⁹/0.080 ≈ 1.1 × 10³ N/C. Note E at r = 0.020 inside equals E at r = 0.080 outside, linear rise then 1/r fall, peak at surface. Continuity at R: outside formula gives 2kλ/R ≈ 2.3 × 10³ N/C, matching inside.

**Check 3 — coaxial shells.** Inner cylinder λ₁ = +30 nC/m, outer cylindrical shell λ₂ = −30 nC/m, radii 0.010 m and 0.050 m. Between them, r = 0.030 m: enclosed λ is +30 nC/m, E = 2kλ₁/r ≈ 1.8 × 10⁴ N/C outward. Outside, r = 0.10 m: enclosed λ total zero, E = 0. Inside the inner cylinder, if it is a shell or conductor, E = 0. This is the electrostatic idea of a coaxial cable: field confined between conductors, none outside, when outer charge balances inner. Real coax carries currents and signals, but the shielding principle starts here.

## Calculation exercises

1. A long line carries λ = +20 nC/m. Find E at r = 0.050 m and r = 0.20 m from the axis.
2. A long line carries λ = −8.0 nC/m. Find E magnitude and direction at r = 0.020 m.
3. At r = 0.10 m from a long line, E = 5000 N/C outward. Find λ.
4. A uniform solid cylinder, ρ = 1.0 × 10⁻⁶ C/m³, R = 0.040 m. Find E at r = 0.020 m, at the surface, and at r = 0.080 m.
5. Coaxial cylinders: inner λ₁ = +30 nC/m radius 0.010 m, outer shell λ₂ = −30 nC/m radius 0.050 m. Find E at r = 0.0050 m (inside inner shell), 0.030 m, and 0.10 m.
6. A wire 20 m long carries λ = 10 nC/m. Estimate E at its midpoint, r = 0.050 m, and state why the infinite-line formula is justified. What formula applies at r = 50 m, and what E does it give?
7. Two long parallel lines, each λ = +10 nC/m, are 0.20 m apart. Find E at the midpoint between them, and at a point 0.10 m beyond one line on the line joining them, on the side away from the other line.
8. A cylindrical shell radius 0.020 m has surface density σ = 1.0 μC/m². Find λ, E just outside the surface, and E inside. Verify E outside equals σ/ε₀.

## Essay prompts

1. Point field falls as 1/r², line field as 1/r. Explain physically, through flux spreading over sphere versus cylinder area, why the exponents differ, and predict the exponent for a sheet before Topic 5.
2. A technician applies E = 2kλ/r to a rod 0.30 m long at a point 2.0 m away and gets a field ten times too large. Diagnose the error quantitatively: what should the field approximately be, in terms of λ?
3. Coaxial cable confines its field between conductors. Explain using enclosed λ why E = 0 outside when charges balance, and what happens electrostatically if the outer conductor is grounded instead of carrying −λ.

## Solutions

1. E = 2kλ/r. At 0.050 m: ≈ 7.2 × 10³ N/C outward. At 0.20 m: one quarter the distance ratio gives ≈ 1.8 × 10³ N/C outward. Note 1/r: four times the distance, one quarter the field, not one sixteenth.
2. E = 2 × 8.99 × 10⁹ × 8.0 × 10⁻⁹/0.020 ≈ 7.2 × 10³ N/C, directed toward the line because λ is negative.
3. λ = Er/(2k) = 5000 × 0.10/(2 × 8.99 × 10⁹) ≈ 2.8 × 10⁻⁸ C/m = 28 nC/m, positive.
4. Inside r = 0.020 m: E = ρr/(2ε₀) ≈ 1.1 × 10³ N/C. Surface: ρR/(2ε₀) ≈ 2.3 × 10³ N/C. Outside r = 0.080 m: λ = ρπR² ≈ 5.0 nC/m, E = 2kλ/r ≈ 1.1 × 10³ N/C. All radially outward.
5. Inside inner shell: E = 0. Between, r = 0.030 m: enclosed λ = +30 nC/m, E = 2kλ/r ≈ 1.8 × 10⁴ N/C outward. Outside, r = 0.10 m: enclosed λ = 0, E = 0.
6. Midpoint r = 0.050 m, r/L = 0.0025, correction factor essentially 1, so E ≈ 2kλ/r = 2 × 8.99 × 10⁹ × 10 × 10⁻⁹/0.050 ≈ 3.6 × 10³ N/C. At r = 50 m, r is larger than L, treat as point charge Q = λL = 2.0 × 10⁻⁷ C: E ≈ kQ/r² = 8.99 × 10⁹ × 2.0 × 10⁻⁷/2500 ≈ 0.72 N/C. The line formula would give 3.6 N/C, five times too large.
7. Midpoint: each line gives E = 2kλ/0.10 ≈ 1.8 × 10³ N/C, directions opposite, net E = 0. Point 0.10 m beyond one line: distances 0.10 m and 0.30 m, both fields point away from both lines, same direction: E = 2kλ(1/0.10 + 1/0.30) ≈ 180 × (10 + 3.33) ≈ 2.4 × 10³ N/C away from the pair. Superposition still applies; Gauss alone does not give this point.
8. λ = σ × 2πR = 1.0 × 10⁻⁶ × 0.126 ≈ 1.26 × 10⁻⁷ C/m. Just outside: E = 2kλ/R = 2 × 8.99 × 10⁹ × 1.26 × 10⁻⁷/0.020 ≈ 1.13 × 10⁵ N/C. σ/ε₀ = 1.0 × 10⁻⁶/8.85 × 10⁻¹² ≈ 1.13 × 10⁵ N/C, matching. Inside shell: E = 0. The jump across the surface is σ/ε₀, as Topic 7 generalises.

## Summary

Cylindrical symmetry gives radial E depending only on r, and a coaxial Gaussian cylinder yields E = λ/(2π ε₀ r) = 2kλ/r for a line, E = ρr/(2ε₀) inside a uniform solid cylinder, and zero inside a cylindrical shell, with only enclosed λ counting at each radius. Finite wires need the ratio r/L checked: line formula near the middle when r is much smaller than L, point-charge formula far away. You can now handle wires, cylinders, and coaxial geometry, measuring r from the axis. Forward: Topic 5 completes the trio with planar symmetry, sheets, and the pillbox.
