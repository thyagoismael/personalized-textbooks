# Topic 6 — Continuous Charge Distributions: Line and Ring

A charged rod is not two point charges. Charge sits along its whole length, and a test charge near the middle feels contributions from every part: near pieces strongly, far pieces weakly, sideways components cancelling by symmetry. Real sources are almost always continuous: wires, plates, clouds, beams of particles, charged surfaces. This topic turns superposition into integration for the two cleanest cases, the line and the ring. The method is general and worth learning as a procedure, not as two formulas.

## The method

For a continuous distribution, divide the charge into small elements dq, each small enough to treat as a point charge. The field element is dE = k dq/r² in the direction from dq to the field point. Total field is the vector integral

$$ E = ∫ k dq / r² × r̂ $$

Four decisions make or break the calculation. First, choose coordinates and name the field point. Second, express dq through a density: dq = λ dx for a line, σ dA for a surface, ρ dV for a volume. Third, use symmetry to decide which components survive; integrate only those. Fourth, express everything in one integration variable, with geometry relating r and angles, then integrate between correct limits. Finish with checks: units, direction, limiting cases such as far away, where the object must look like a point charge with its total Q, and near the object, where the nearest charge dominates.

> **Misconception:** "Integrate the magnitude dE and attach a direction at the end." Magnitudes do not add when directions differ. Components add. On a ring's axis, sideways components cancel in pairs while axial components add; integrating total magnitude overcounts and gives a field pointing nowhere. Symmetry first, integral second.

## Field of a finite line segment

Take a straight segment length L, uniform linear density λ, total charge Q = λL. Field point on the perpendicular bisector at distance a from the centre. By symmetry, field components parallel to the rod cancel; E points perpendicular to the rod, away if λ positive. An element at position x from centre carries dq = λ dx, distance r = √(a² + x²), and its perpendicular component carries factor a/r. So

$$ E = ∫ k λ a dx / (a² + x²)^(3/2) $$

from x = −L/2 to +L/2. The standard integral gives

$$ E = (2kλ/a) × sin θ_max $$

where θ_max is the angle from the perpendicular to the line joining field point to either end, sin θ_max = (L/2)/√(a² + (L/2)²). Equivalently,

$$ E = (λ / (2π ε₀ a)) × (L/2)/√(a² + (L/2)²) $$

Check limits. Far away, a >> L: the fraction approaches L/(2a), so E approaches λL/(2π ε₀ a²) = Q/(4π ε₀ a²) = kQ/a². Point charge recovered. Close to a long rod, a << L: fraction approaches 1, E approaches λ/(2π ε₀ a), the infinite-line result below. A formula that passes both limits is probably right; one that fails either is certainly wrong. Use this test on every result you derive.

## Infinite line of charge

For an infinitely long uniform line, or a long wire far from its ends with a << L,

$$ E = λ / (2π ε₀ r) = 2kλ / r $$

directed radially away from the line if λ positive, toward it if negative. Falloff is 1/r, slower than point charge 1/r², because going farther away also brings more of the line into effective range. This is the field around a charged wire, a power-line conductor approximated as a line, and, with current added later, the ancestor of the magnetic field around a wire, which also falls as 1/r.

Non-uniform λ(x) usually breaks symmetry; set up dq = λ(x) dx honestly. Finite-element software does this sum over millions of elements; analytic cases teach you when to distrust it.

## Field of a charged ring on its axis

Ring radius R, total charge Q uniform, field point on the axis at distance x from centre. Every element dq is the same distance r = √(R² + x²) from the point. Sideways components cancel in opposite pairs; axial components each carry factor x/r. Integration is then trivial because r is constant over the ring:

$$ E = kQx / (R² + x²)^(3/2) $$

directed along the axis, away from the ring if Q positive and x positive. Checks: at centre x = 0, E = 0, as symmetry demands; every element's pull is cancelled by the opposite element. Far away x >> R, denominator approaches x³, E approaches kQ/x², point charge recovered. Maximum field occurs where derivative vanishes, x = R/√2, with E_max = 2kQ/(3√3 R²) ≈ 0.385 kQ/R². Off-axis ring fields need elliptic integrals; nobody does them by hand, and recognising when a problem leaves analytic territory is a skill, not a failure.

> **Misconception:** "At the centre of a charged ring the field is strongest because charge surrounds you." The opposite: E = 0 at the centre by symmetry. Potential there is not zero, next node, but force on a test charge is zero. Surrounding charge can cancel as easily as it can add.

## Worked checks

**Check 1 — infinite line.** λ = 10 nC/m, r = 5.0 cm. E = 2kλ/r = 2 × 8.99 × 10⁹ × 10 × 10⁻⁹/0.050 ≈ 3600 N/C radially outward. Units: kλ/r gives (N·m²/C²)(C/m)/(m) = N/C. At r = 10 cm, E halves to 1800 N/C: 1/r falloff, not quartering.

**Check 2 — finite line.** Same λ, but L = 0.20 m, field point on bisector at a = 0.050 m. Fraction (L/2)/√(a² + (L/2)²) = 0.10/√(0.0025 + 0.010) = 0.10/0.112 = 0.894. E = 3600 × 0.894 ≈ 3200 N/C. Finite ends cost about 11 percent. Limiting case: L = 2.0 m gives fraction 0.999, essentially infinite. Rule: length twenty times distance is infinite for most purposes.

**Check 3 — ring.** Q = 10 nC, R = 5.0 cm, x = 5.0 cm. E = kQx/(R² + x²)^(3/2) = 8.99 × 10⁹ × 10⁻⁸ × 0.050/(0.0050)^(3/2). Numerator 4.50; denominator 3.54 × 10⁻⁴; E ≈ 1.27 × 10⁴ N/C along axis. Check maximum: x_max = R/√2 = 3.5 cm, E_max ≈ 0.385 × 8.99 × 10⁹ × 10⁻⁸/0.0025 ≈ 1.38 × 10⁴ N/C. Our value at 5 cm is below maximum and of same order: consistent. Far check x = 0.50 m: formula gives about kQ/x² = 360 N/C; exact denominator correction is about 1.5 percent.

## Calculation exercises

1. An infinite line has λ = −20 nC/m. Find E at r = 2.0 cm and r = 8.0 cm, magnitude and direction.
2. A finite rod L = 0.40 m, λ = 15 nC/m. Find E on its perpendicular bisector at a = 0.10 m. Compare with infinite-line value and with point-charge value kQ/a². Which approximation is better here?
3. A ring R = 0.10 m, Q = 50 nC. Find E on axis at x = 0, x = R/√2, x = 0.10 m, and x = 1.0 m.
4. A semicircular arc radius R = 0.050 m carries Q = 10 nC uniformly. Find E at its centre. Hint: integrate components; result magnitude 2kλ/R with λ = Q/(πR).
5. A rod from x = 0 to x = L = 0.30 m has λ = 10 nC/m. Find E at a point on its axis at x = 0.40 m, beyond the end. Set up and evaluate the integral; result form kλ[1/(0.10) − 1/(0.40)] with sign care.
6. Two infinite parallel lines, λ = +10 nC/m and λ = −10 nC/m, are 0.10 m apart. Find E at the midpoint and at a point 0.10 m beyond the negative line on the line joining them.
7. A charged wire λ = 1.0 μC/m runs above a workshop. At what distance is E down to 1000 N/C? Comment on whether a real finite wire reaches that distance before end effects matter, if the wire is 20 m long.
8. A ring Q = 20 nC, R = 0.030 m. An electron is released on the axis at x = 0.040 m. Find initial force and acceleration, direction included.

## Essay prompts

1. Explain the four-step method for continuous distributions to a student who integrates magnitudes. Where exactly does their method fail for the ring?
2. Why does line field fall as 1/r and point field as 1/r²? Give a physical argument with spreading geometry, not only algebra.
3. When should an engineer stop deriving and use numerical field software? Give criteria: geometry, accuracy needed, time, and how analytic cases validate the numerics.

## Solutions

1. E = 2k|λ|/r. At 0.020 m: 2 × 8.99 × 10⁹ × 20 × 10⁻⁹/0.020 ≈ 1.80 × 10⁴ N/C toward the line. At 0.080 m: one quarter distance ratio gives 4.5 × 10³ N/C toward the line. Halving twice: 1/r scaling.
2. Q = 15 × 10⁻⁹ × 0.40 = 6.0 nC. Fraction = 0.20/√(0.010 + 0.040) = 0.20/0.224 = 0.894. Infinite value 2kλ/a = 2 × 8.99 × 10⁹ × 15 × 10⁻⁹/0.10 = 2700 N/C. Exact E ≈ 2410 N/C. Point charge kQ/a² = 8.99 × 10⁹ × 6.0 × 10⁻⁹/0.010 = 5390 N/C, far too high because a is not >> L. Infinite approximation is much better here.
3. x = 0: E = 0. x = R/√2 = 0.0707 m: E_max = 0.385 kQ/R² = 0.385 × 8.99 × 10⁹ × 50 × 10⁻⁹/0.010 ≈ 1.73 × 10⁴ N/C. x = 0.10 m: E = kQx/(0.020)^(3/2) = 44.95/0.00283 ≈ 1.59 × 10⁴ N/C. x = 1.0 m: E ≈ kQ/x² = 450 N/C, exact about 443 N/C.
4. λ = Q/(πR) = 10 × 10⁻⁹/(0.157) = 6.37 × 10⁻⁸ C/m. E_centre = 2kλ/R = 2 × 8.99 × 10⁹ × 6.37 × 10⁻⁸/0.050 ≈ 2.29 × 10⁴ N/C, pointing away from the arc's midpoint, that is, from arc toward centre and beyond, along symmetry axis. Derivation: components along axis add with cos θ factor, integral over semicircle gives factor 2.
5. Elements at position s, distance (0.40 − s). E = ∫₀^L kλ ds/(0.40 − s)² = kλ[1/(0.40 − L) − 1/0.40] = 8.99 × 10⁹ × 10⁻⁸ × (10 − 2.5) = 89.9 × 7.5 ≈ 670 N/C in +x, away from rod. Point-charge estimate kQ/(0.25)² with Q = 3.0 nC gives 430 N/C; nearer end dominates, so exact exceeds it.
6. Midpoint: each line contributes 2k(10 nC/m)/0.050 = 3600 N/C, both pointing from positive toward negative line. Total 7200 N/C in that direction. Beyond negative line by 0.10 m: distances 0.20 m from positive, 0.10 m from negative. E = 2kλ(1/0.20 − 1/0.10) with signs: positive line field points away, +1800 N/C; negative line field points toward it, −3600 N/C relative to outward direction. Net 1800 N/C toward the pair.
7. r = 2kλ/E = 2 × 8.99 × 10⁹ × 10⁻⁶/1000 ≈ 18 m. A 20 m wire at 18 m distance is not remotely infinite; finite-length and point-charge behaviour take over. The infinite formula has left its domain; check a << L before using it.
8. E = kQx/(R² + x²)^(3/2) = 8.99 × 10⁹ × 20 × 10⁻⁹ × 0.040/(0.0025)^(3/2) = 7.19/1.25 × 10⁻⁴ ≈ 5.75 × 10⁴ N/C along +x away from ring. Electron force F = eE ≈ 9.2 × 10⁻¹⁵ N toward ring centre, −x. Acceleration a = F/mₑ ≈ 1.0 × 10¹⁶ m/s². Released, it oscillates through the ring centre if constrained to axis, a nice nonlinear oscillator.

## Summary

Continuous charge is superposition plus integration: dq from a density, symmetry to kill components, one variable, then limits checks. Infinite line: E = λ/(2π ε₀ r), 1/r falloff. Finite line on bisector carries the end-correction fraction. Ring on axis: E = kQx/(R² + x²)^(3/2), zero at centre, maximum at R/√2, point-like far away. You can now set up line and ring integrals and test results by limits. Forward: Topic 7 does disks and sheets, where field stops depending on distance, the fact capacitors are built on.
