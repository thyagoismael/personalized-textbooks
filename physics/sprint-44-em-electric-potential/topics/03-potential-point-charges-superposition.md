# Topic 3 — Potential of Point Charges and Superposition

Two charges near a point pull a test charge in competing directions, and finding the field means resolving vectors, drawing triangles, and watching signs. Finding the potential at the same point means adding two numbers. This topic is where electrostatics becomes arithmetically kind: potential is a scalar, superposition is plain addition, and many hard field problems are solved by computing V everywhere first and extracting E afterwards.

Keep the concrete picture: each charge raises or lowers the electrical landscape around it. Positive charge is a hill, negative charge is a pit, and heights add. A test charge's potential energy is its charge times the total height. Rolling behaviour then follows Topic 2 sign rules.

## Potential of a single point charge

For a point charge Q, with V = 0 at infinity, the potential at distance r is

$$ V = kQ/r $$

Derivation in one line: U for a test charge q₀ near Q is kQq₀/r from Topic 1; divide by q₀. The sign of V is the sign of Q. The dependence is 1/r, gentler than the field's 1/r². Numbers are often startling: 1.0 μC at 0.10 m gives V = 8.99 × 10⁹ × 10⁻⁶/0.10 ≈ 9.0 × 10⁴ V. Ninety kilovolts from a microcoulomb. Static electricity lives at high voltage and low charge, which is why shocks sting without delivering much energy.

A charged conducting sphere behaves, outside itself, exactly like a point charge at its centre, for both E and V. Its surface potential is V = kQ/R where R is the sphere radius. Small radius means high surface potential and high surface field for the same charge, which is why sharp points leak charge by corona discharge and why high-voltage terminals are polished spheres, not spikes. A sphere of radius 5.0 cm carrying 2.0 μC sits at V ≈ 3.6 × 10⁵ V. Air breakdown limits real spheres well before textbook numbers grow absurd; the formula is exact, the insulation is not.

Inside a hollow charged conductor, E = 0 and V is constant, equal to the surface value. No work is done moving a charge around inside, and no field pushes it, yet it sits at high potential relative to infinity. This is the cleanest proof that V and E are different quantities: zero slope, nonzero height, like a plateau.

> **Misconception:** "If V = 0 at a point, nothing electrical happens there." A point midway between equal opposite charges has V = 0 and a strong field. A test charge placed there accelerates hard. Zero height, steep slope. Conversely the plateau inside a charged shell has E = 0 and V large. Always ask which quantity a problem is about.

## Superposition: add numbers, keep signs

For several point charges, total potential at a point P is

$$ V(P) = Σ_i k Q_i / r_i $$

where r_i is the distance from charge i to P. No components, no angles, no unit vectors. The only discipline required is signs and distances. Distances are always positive; signs come from the charges. This is the computational heart of the topic, and it extends directly to continuous distributions in Topic 7, where the sum becomes an integral over charge elements dq.

Superposition for V works because potential energies add: bringing q₀ in from infinity, the work against each source charge is independent of the others, provided the source charges are held fixed. If sources are free to move, their own pair energies change too, and Topic 1 pair accounting is the right tool. Fixed sources: use V. Free assembly: use pair sum. Knowing which situation you are in is half the problem.

Worked pattern: charges +6.0 μC at x = 0 and −3.0 μC at x = 0.30 m. Potential at x = 0.10 m: V = k(6.0 × 10⁻⁶)/0.10 + k(−3.0 × 10⁻⁶)/0.20 = 5.39 × 10⁵ − 1.35 × 10⁵ ≈ 4.0 × 10⁵ V. The nearer, larger positive charge dominates. Note the arithmetic: each term is k times microcoulombs over tenths of a metre, giving hundreds of kilovolts. Expect large voltages in point-charge problems and do not "correct" them downward.

## Zero potential and zero field are different addresses

Between a positive and a negative charge there is generally a point where V = 0, where the two contributions cancel: kQ₁/r₁ = k|Q₂|/r₂. At that point E is generally not zero, because fields from opposite charges point the same way between them and reinforce. Between two like charges there is a point where E = 0, fields opposing and cancelling, while V is the sum of two same-sign terms and definitely not zero. Equal like charges: midpoint E = 0, V = 2kQ/(d/2), large. Equal opposite charges: midpoint V = 0, E = 2kQ/(d/2)², large. These two configurations, side by side, are the fastest cure for V–E confusion. Sketch both until the contrast is automatic.

Finding zero-V points is algebra with ratios. Charges +8.0 μC and −2.0 μC, 0.30 m apart: between them, V = 0 where 8.0/x = 2.0/(0.30 − x), giving x = 0.24 m from the +8.0 μC charge. There may also be a zero outside the segment on the side of the smaller charge; checking for second solutions is good practice, since 1/r equations often have them.

## Dipole potential

A dipole, charges ±q separated by small distance d, dipole moment p = qd pointing from negative to positive, has potential at distance r much larger than d:

$$ V = k p cos θ / r² $$

where θ is the angle between p and the line from dipole centre to the field point. Potential falls as 1/r², one power faster than a single charge, because the leading 1/r terms of the two charges nearly cancel. On the perpendicular bisector θ = 90 degrees and V = 0 everywhere, by symmetry: every point there is equidistant from +q and −q. Yet E on the bisector is not zero; it points opposite p. Another plateau-versus-slope lesson, now with a whole plane of zero potential crossed by field lines.

Molecular dipoles make this concrete. A water molecule has p ≈ 6.2 × 10⁻³⁰ C·m. At 1.0 nm on its axis, V ≈ 8.99 × 10⁹ × 6.2 × 10⁻³⁰/(10⁻⁹)² ≈ 0.056 V. Small, but multiplied by an ion's charge and compared with thermal energy k_B T, it helps explain why water dissolves salts: ion-dipole energies compete with thermal agitation. Chemistry is, in large part, potential-energy accounting at nanometre scale.

## Worked checks

**Check 1 — single charge and test energy.** Q = +5.0 μC, r = 0.20 m: V = 8.99 × 10⁹ × 5.0 × 10⁻⁶/0.20 ≈ 2.25 × 10⁵ V. A test charge of −3.0 nC there has U = qV = −3.0 × 10⁻⁹ × 2.25 × 10⁵ ≈ −6.7 × 10⁻⁴ J. Negative U: the pair is bound; separating the test charge to infinity costs 6.7 × 10⁻⁴ J.

**Check 2 — square of charges.** Four charges of +2.0 μC at corners of a square, side 0.20 m. Centre distance from each corner is 0.141 m. V_centre = 4 × k × 2.0 × 10⁻⁶/0.141 ≈ 5.1 × 10⁵ V. E at the centre is zero by symmetry. Half a megavolt of potential with no field: the plateau again, built by superposition.

**Check 3 — dipole.** p = 1.2 × 10⁻¹¹ C·m, r = 0.15 m, θ = 60 degrees. V = k p cos θ/r² = 8.99 × 10⁹ × 1.2 × 10⁻¹¹ × 0.50/0.0225 ≈ 2.4 V. Modest, because p is small and r is macroscopic. Units: (N·m²/C²)(C·m)/m² = N·m/C = J/C = V. Correct.

## Calculation exercises

1. Find V at 0.20 m from Q = +5.0 μC. Find U of a −3.0 nC test charge placed there.
2. Charges +4.0 μC and −4.0 μC are 0.20 m apart. Find V and E magnitude at the midpoint. State the direction of E.
3. Charges +6.0 μC at x = 0 and −3.0 μC at x = 0.30 m. Find V at x = 0.10 m and at x = 0.60 m.
4. Charges +8.0 μC and −2.0 μC are 0.30 m apart. Find the point between them where V = 0. Is there another zero-V point outside the segment? Find it or argue none exists.
5. Four charges of +2.0 μC sit at the corners of a square of side 0.20 m. Find V at the centre and state E there, with reasoning.
6. A dipole p = 1.2 × 10⁻¹¹ C·m: find V at r = 0.15 m for θ = 0, 60, and 90 degrees.
7. A conducting sphere of radius 5.0 cm carries Q = +2.0 μC. Find V at its surface, at 0.10 m from its centre, and inside the sphere. Find E at the same three places.
8. Charges +3.0 μC at (0, 0) and +3.0 μC at (0.40 m, 0). Find V at (0.20 m, 0.30 m). Distances first, then add.

## Essay prompts

1. Why is superposition for potential arithmetic while superposition for field is vectorial? Trace both back to definitions: energy and force. What physical fact makes the scalar version legitimate?
2. A point can have V = 0 with strong E, or E = 0 with large V. Give one concrete configuration of each, with numbers, and explain both with the height-versus-slope picture. Where does the picture mislead?
3. Sharp points on a charged conductor leak charge; high-voltage terminals are smooth spheres. Explain using V = kQ/R and surface field, and say why a lightning rod is pointed on purpose despite this.

## Solutions

1. V ≈ 2.25 × 10⁵ V. U = −6.7 × 10⁻⁴ J.
2. V = k(4.0 × 10⁻⁶)/0.10 − k(4.0 × 10⁻⁶)/0.10 = 0. Each field at midpoint: k × 4.0 × 10⁻⁶/0.010 = 3.6 × 10⁶ N/C, both pointing from + toward −. Total E ≈ 7.2 × 10⁶ N/C toward the negative charge.
3. At x = 0.10 m: V ≈ 4.0 × 10⁵ V (worked in text). At x = 0.60 m: V = k(6.0 × 10⁻⁶)/0.60 − k(3.0 × 10⁻⁶)/0.30 = 8.99 × 10⁴ − 8.99 × 10⁴ = 0. The far point is also a zero.
4. Between: 8.0/x = 2.0/(0.30 − x) gives x = 0.24 m from +8.0 μC. Outside, beyond the −2.0 μC charge at distance s past it: 8.0/(0.30 + s) = 2.0/s gives s = 0.10 m. Yes, a second zero exists, 0.40 m from the positive charge. Beyond the positive charge, V stays positive; no zero there.
5. V ≈ 5.1 × 10⁵ V. E = 0 by symmetry: opposite corners produce equal and opposite fields.
6. θ = 0: V = kp/r² ≈ 4.8 V. θ = 60 degrees: ≈ 2.4 V. θ = 90 degrees: V = 0.
7. Surface: V = kQ/R ≈ 3.6 × 10⁵ V; E = kQ/R² ≈ 7.2 × 10⁶ N/C outward. At 0.10 m: V ≈ 1.8 × 10⁵ V; E ≈ 1.8 × 10⁶ N/C. Inside: V = 3.6 × 10⁵ V constant; E = 0.
8. Distance to each charge: √(0.20² + 0.30²) = 0.361 m. V = 2 × k × 3.0 × 10⁻⁶/0.361 ≈ 1.5 × 10⁵ V.

## Summary

Point-charge potential V = kQ/r, sign included, falling as 1/r; many charges superpose by plain addition, and a dipole's potential falls as kp cos θ/r². Zero V and zero E occur at different places, and confusing them is the main error to unlearn. You can now compute potentials for charge assemblies, locate zero-V points, and use sphere and dipole formulas with correct signs. Forward: Topic 4 draws the landscape as equipotential surfaces, the contour map of V, and connects it back to field lines.
