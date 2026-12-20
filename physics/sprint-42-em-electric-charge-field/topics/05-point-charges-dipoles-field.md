# Topic 5 — Field of Point Charges and Dipoles

A water molecule has no net charge, yet it is pulled toward a charged rod, dissolves salt, and makes water a high-permittivity liquid. The reason is geometry: its negative charge sits near the oxygen atom, its positive charge near the hydrogens, separated by about 10⁻¹⁰ m. Two equal opposite charges held a small distance apart form an **electric dipole**, and dipoles are everywhere: molecules, antennas, nerve membranes, charged dust near surfaces. This topic derives the dipole field and fixes the standard point-charge geometries you will reuse for the rest of electromagnetism.

## Dipole moment

An electric dipole is charges +q and −q separated by distance d. Its **dipole moment** is the vector

$$ p = qd $$

directed from the negative charge to the positive charge. Unit: C·m. The direction convention surprises everyone once: p points from − to +, because that is the direction from the centre of negative charge to the centre of positive charge, and it makes torque and energy formulas clean in Topic 8. Memorise it now.

Water's dipole moment is about 6.17 × 10⁻³⁰ C·m. A laboratory dipole with q = 2.0 nC and d = 1.0 mm has p = 2.0 × 10⁻¹² C·m, enormously larger. Molecular dipoles matter because there are 10²⁸ of them per cubic metre in liquid water and because fields inside matter are huge.

## Field on the dipole axis

Place +q at x = +d/2 and −q at x = −d/2, so p points in +x. Field point on the axis at x, with x much larger than d. Superposition: E = kq/(x − d/2)² − kq/(x + d/2)², both terms along x with signs as written. Expand for d/x small, or combine fractions and approximate the denominator as x⁴: the numerator becomes 2kqdx, giving

$$ E_axis ≈ 2kp / x³, x >> d $$

directed along p on both sides of the dipole. Note the falloff: 1/x³, not 1/x². Net charge is zero, so the leading 1/x² terms cancel, leaving the next term. That cancellation is the signature of a dipole field and why neutral objects interact weakly at long range compared with charged ones.

## Field on the perpendicular bisector

Field point at distance y from the centre, on the line perpendicular to p. Distances to both charges are equal, √(y² + (d/2)²), so field magnitudes are equal. Components perpendicular to p cancel; components parallel to p add, pointing opposite p, from positive side toward negative side. Result for y >> d:

$$ E_bisector ≈ −kp / y³ $$

Half the axial magnitude at the same distance, opposite direction relative to p. The factor of two and the sign are favourite examination traps; derive them once by components and they stop being traps. In general, at angle θ from the p axis, the far field is

$$ E_r = 2kp cos θ / r³, E_θ = kp sin θ / r³ $$

with magnitude E = (kp/r³)√(1 + 3cos²θ). You do not need to memorise the general form if you can do axis and bisector; but recognise the pattern: dipole field scales as p/r³ with angular factors of order unity.

> **Misconception:** "A dipole's field is zero far away because charges cancel." Cancellation is partial, not total. The charges are at different places, so their 1/r² fields differ slightly; the difference is the 1/r³ dipole field. Exact cancellation at a point happens only at specific null points, not everywhere far away.

## Point-charge geometries worth owning

Three configurations recur. First, **two equal like charges**: null at midpoint, field on bisector along the bisector, Check 1 of Topic 4. Second, **two opposite charges** not approximated as a dipole: field between them reinforced, outside partially cancelled; exact superposition when distance is comparable to separation, dipole approximation when far. Decide by ratio: if r is at least about ten times d, dipole formulas are accurate to roughly a percent; if r is two or three times d, do exact superposition. Third, **charge near a grounded conducting plane**: induced surface charge makes the field above the plane identical to that of an image charge of opposite sign mirrored below the plane. This **method of images** is proved in the Gauss's law node, but use the result now: force attracting charge q at height h above a grounded plane is F = kq²/(2h)² toward the plane, as if a −q sat at depth h. It explains charged dust sticking to metal and the attraction of a charged balloon to a wall, with polarisation as the microscopic story.

Also own the **uniformly charged sphere** result, proved next node: outside, E = kQ/r² as if all charge sat at the centre; inside a conducting sphere, E = 0. Until Gauss's law, treat it as a stated result and use it. A charged metal ball is therefore a point charge for outside observers, which justifies Topic 2's experiments.

> **Misconception:** "Dipole moment direction is from positive to negative, like field lines." Field lines go from + to −, but p is defined from − to +. Torque τ = p × E and energy U = −p·E then give alignment of p with E as the stable state, which is physically right: positive end turns toward where field points. Keep the convention straight or every Topic 8 sign flips.

## Worked checks

**Check 1 — axial versus bisector.** Dipole p = 2.0 × 10⁻¹² C·m. At r = 0.10 m on axis: E = 2kp/r³ = 2 × 8.99 × 10⁹ × 2.0 × 10⁻¹²/0.0010 ≈ 36 N/C along p. On bisector at same distance: E = kp/r³ ≈ 18 N/C opposite p. Units: (N·m²/C²)(C·m)/(m³) = N/C. Limiting case: double r and both fields fall by eight. A single charge field would fall by four; measuring falloff distinguishes dipole from monopole sources.

**Check 2 — exact versus dipole approximation.** q = 10 nC, d = 2.0 cm, so p = 2.0 × 10⁻¹⁰ C·m. Axial point x = 0.10 m from centre, only five times d. Exact: E = kq[1/(0.090)² − 1/(0.110)²] = 89.9 × (123.5 − 82.6) ≈ 3670 N/C. Dipole approximation: 2kp/x³ = 2 × 8.99 × 10⁹ × 2.0 × 10⁻¹⁰/0.0010 ≈ 3600 N/C. Error about 2 percent. At x = 0.030 m, exact gives 89.9 × (1/0.020² − 1/0.040²) = 89.9 × (2500 − 625) ≈ 1.69 × 10⁵ N/C; approximation gives 2kp/x³ ≈ 1.33 × 10⁵ N/C, error over 20 percent. Approximation quality is a ratio question, always.

**Check 3 — image charge.** q = +1.0 μC held 2.0 cm above a grounded metal plate. Attractive force F = kq²/(0.040)² = 8.99 × 10⁹ × 10⁻¹²/0.0016 ≈ 5.6 N toward the plate. That is large; real microcoulomb charges near plates spark or leak before such force is measured cleanly. Magnitude check: same as two microcoulombs 4 cm apart attracting, which matches the image construction.

## Calculation exercises

1. A dipole has q = 5.0 nC, d = 4.0 mm. Find p. Find E on axis and on bisector at r = 0.20 m.
2. Water molecule p = 6.17 × 10⁻³⁰ C·m. Estimate E on its axis at r = 1.0 nm, and force on a proton there. State the approximation's weakness at this distance.
3. Charges +4.0 μC and −4.0 μC are 0.10 m apart. Find exact E at a point on the axis 0.30 m from the centre on the positive side, and compare with dipole approximation.
4. At what axial distance does a dipole p = 1.0 × 10⁻¹² C·m produce E = 10 N/C?
5. A dipole field on the bisector at distance r is 40 N/C. What is E on the axis at distance 2r? Give directions relative to p.
6. Charge q = 2.0 μC is 3.0 cm above a grounded conducting plane. Find the attractive force. If q doubles, how does force change, and why is it not simply double?
7. A conducting sphere radius 5.0 cm carries Q = 3.0 μC. Find E at r = 10 cm from centre, at the surface, and inside. State which results are quoted ahead of Gauss's law.
8. Two dipoles, each p = 1.0 × 10⁻¹² C·m, sit on the x-axis 0.10 m apart, both p along +x. Estimate the field of the left dipole at the right dipole's centre, and the force tendency on the right dipole's positive end. Qualitative direction is enough for the second part.

## Essay prompts

1. Why does dipole field fall as 1/r³ while point-charge field falls as 1/r²? Explain by cancellation, and state what falloff a quadrupole, two opposed dipoles, would show and why.
2. Neutral water is attracted to both positive and negative rods. Explain using dipole orientation and field non-uniformity. Why would a perfectly uniform field exert no net force on a dipole?
3. The method of images replaces a conductor with a fictitious charge. Why is that legitimate above the plane and wrong below it? What physical charge actually sits on the surface?

## Solutions

1. p = 5.0 × 10⁻⁹ × 4.0 × 10⁻³ = 2.0 × 10⁻¹¹ C·m. Axis: E = 2kp/r³ = 2 × 8.99 × 10⁹ × 2.0 × 10⁻¹¹/0.0080 ≈ 45 N/C along p. Bisector: half, 22 N/C opposite p.
2. E = 2kp/r³ = 2 × 8.99 × 10⁹ × 6.17 × 10⁻³⁰/10⁻²⁷ ≈ 1.1 × 10⁸ N/C. Force on proton F = eE ≈ 1.8 × 10⁻¹¹ N. Weakness: r is only about ten molecular sizes, higher multipoles and molecular structure matter; order of magnitude only.
3. p = 4.0 × 10⁻⁶ × 0.10 = 4.0 × 10⁻⁷ C·m. Exact: distances 0.25 m and 0.35 m, E = k(4.0 × 10⁻⁶)[1/0.0625 − 1/0.1225] = 35960 × (16.0 − 8.16) ≈ 2.82 × 10⁵ N/C. Dipole: 2kp/r³ = 2 × 8.99 × 10⁹ × 4.0 × 10⁻⁷/0.027 ≈ 2.66 × 10⁵ N/C. Error about 6 percent at r = 3d.
4. r = (2kp/E)^(1/3) = (2 × 8.99 × 10⁹ × 10⁻¹²/10)^(1/3) = (1.80 × 10⁻³)^(1/3) ≈ 0.12 m.
5. Bisector E = kp/r³ = 40. Axis at 2r: E = 2kp/(8r³) = (1/4)(kp/r³) = 10 N/C, along p. Bisector field was opposite p.
6. F = kq²/(2h)² = 8.99 × 10⁹ × 4.0 × 10⁻¹²/0.0036 ≈ 10 N. Doubling q quadruples F, because induced image charge also doubles: both factors in q × q_image grow.
7. Outside r = 0.10 m: E = kQ/r² = 8.99 × 10⁹ × 3.0 × 10⁻⁶/0.010 = 2.7 × 10⁶ N/C. Surface r = 0.050 m: E = 8.99 × 10⁹ × 3.0 × 10⁻⁶/0.0025 ≈ 1.08 × 10⁷ N/C, above air breakdown, so in air charge would leak by corona; in vacuum fine. Inside conductor: E = 0. Outside-as-point-charge and inside-zero are quoted results, proved with Gauss's law next node.
8. Axial field E = 2kp/r³ = 2 × 8.99 × 10⁹ × 10⁻¹²/0.0010 ≈ 18 N/C along +x at the right dipole. Its positive end is pushed +x, negative end pulled −x; field decreases with x, so net force is toward the left dipole: head-to-tail dipoles attract. This is part of why polar molecules cohere.

## Summary

A dipole, charges ±q separated by d, has moment p = qd pointing from − to +. Far field falls as 1/r³: E = 2kp/r³ on axis along p, E = kp/r³ on bisector opposite p. Exact superposition replaces the approximation when r is not large compared with d. Image charges and charged spheres are standard geometries to recognise. You can now estimate dipole fields, judge approximation error by ratio, and handle charge-near-plane forces. Forward: Topic 6 spreads charge continuously along lines and rings, turning superposition into integrals.
