# Topic 4 — Field Lines and Superposition

Grass seeds in oil around a charged electrode line up in curves. Faraday pictured space filled with such lines of force, an idea that became field theory. Read correctly, a field-line diagram gives direction, relative strength, charges, and null points at a glance. This topic teaches the drawing rules and the arithmetic behind them: superposition.

## Field lines: the rules

An **electric field line** is a curve whose tangent at every point points along E at that point, with arrowheads in the direction of E, that is, the direction of force on a positive test charge. The rules:

- Lines start on positive charges and end on negative charges, or extend to infinity if net charge is not zero.
- Lines never cross. At a crossing, E would need two directions at one point, impossible unless E = 0 there.
- Line density, lines per unit area perpendicular to the field, is proportional to |E|. Crowded lines mean strong field; sparse lines mean weak field.
- The number of lines leaving a charge is proportional to its magnitude. A +2Q charge emits twice as many lines as +Q in the same diagram.
- Near a point charge, lines are radial and evenly spaced in angle, matching E = kQ/r²: density falls as 1/r² because the same lines spread over a sphere of area 4πr². The picture and the formula are the same statement.

For a single positive charge, lines radiate outward. For a single negative charge, they point inward. For two equal positive charges, lines bend away from each other, and midway between them E = 0: a **null point**, where a test charge feels no net force. For a positive and negative pair, lines leave the positive and curve into the negative; far away the pattern weakens faster than a single charge, Topic 5. For a charged conductor in electrostatic equilibrium, lines meet the surface at right angles and no lines exist inside the metal, where E = 0; Topic 7 and the next nodes use this constantly.

> **Misconception:** "Field lines are paths that charges travel along." A charge released from rest initially accelerates along the line, but once moving, inertia carries it across lines unless the line is straight. A positive charge near a dipole does not slide along a curved line like a bead on a wire. Lines show force direction at each point, not trajectories.

> **Misconception:** "The space between lines has no field." Lines are a sample, like contour lines on a map. The field exists everywhere; the diagram draws finitely many curves to represent it. Density comparisons work only within one consistently drawn diagram.

## Superposition of fields

Fields obey **superposition**: total E at a point is the vector sum of fields from each source charge, each computed as if alone. For point charges,

$$ E_total = Σ k q_i / r_i² × r̂_i $$

where r̂_i points from source i to the field point. This is Coulomb superposition divided by the test charge, so nothing new is assumed; but it is far more efficient. Compute E once at a point, then F = qE for any charge placed there.

Working method, every time: sketch positions and the field point; for each source find distance, magnitude k|q|/r², and direction by sign; resolve into components; add components; report magnitude and angle. Symmetry is the great shortcut. On the perpendicular bisector of two equal charges, components along the joining line cancel. On the axis of a ring, sideways components cancel, Topic 6. Before computing, ask what must cancel; then compute only what survives. That habit separates fast solvers from brute-force ones.

E = 0 at a null point means vector cancellation, not absence of charges. Displaced slightly, a charge may be pushed away or pulled back depending on direction. Earnshaw's theorem: no fixed-charge arrangement gives stable equilibrium in all directions in empty space.

Superposition extends to continuous charge: split the object into pieces dq and integrate, E = ∫k dq/r² r̂. Topics 6 and 7 do this for lines, rings, disks, and sheets; symmetry kills most components.

## Worked checks

**Check 1 — two equal charges, midpoint and bisector.** Charges +2.0 μC at x = −0.10 m and x = +0.10 m. At the origin, each field has magnitude k(2.0 × 10⁻⁶)/(0.10)² = 1.80 × 10⁶ N/C, pointing away from its source: left charge pushes field point rightward, right charge pushes leftward. They cancel: E = 0. At point (0, 0.10 m) on the perpendicular bisector, distance to each charge is √(0.10² + 0.10²) = 0.141 m, magnitude each = 8.99 × 10⁹ × 2.0 × 10⁻⁶/0.020 = 8.99 × 10⁵ N/C. X-components cancel by symmetry; y-components add: each contributes E cos 45° = 6.36 × 10⁵ N/C, total E ≈ 1.27 × 10⁶ N/C in +y. Units N/C throughout. Limiting case: far up the bisector, the pair looks like one charge +4.0 μC, and E approaches k(4.0 × 10⁻⁶)/y². At y = 1.0 m that estimate gives 3.6 × 10⁴ N/C; exact superposition gives about 3.5 × 10⁴ N/C. Close, as expected.

**Check 2 — opposite charges.** +3.0 μC at x = 0, −3.0 μC at x = 0.20 m. At midpoint x = 0.10 m: field from positive charge points +x, magnitude 8.99 × 10⁹ × 3.0 × 10⁻⁶/0.010 = 2.70 × 10⁶ N/C. Field from negative charge points toward it, also +x, same magnitude. Total E ≈ 5.4 × 10⁶ N/C in +x. Between opposite charges fields reinforce; between like charges they cancel at midpoint. The field-line picture says the same: lines run straight from + to − through the midpoint, crowded there.

**Check 3 — unequal charges, null point.** +4.0 μC at x = 0 and +1.0 μC at x = 0.30 m. Null point between them at distance x from the larger charge: k(4.0)/x² = k(1.0)/(0.30 − x)², using μC which cancel. Taking square roots: 2/x = 1/(0.30 − x), so 2(0.30 − x) = x, x = 0.20 m. Null point 0.20 m from the +4.0 μC charge, 0.10 m from the +1.0 μC charge: closer to the smaller charge, as it must be, since weaker source needs smaller r to match. Check magnitudes: 4.0/0.040 = 100; 1.0/0.010 = 100. Equal, opposite directions. Correct.

## Calculation exercises

1. Charges +1.0 μC at x = 0 and +1.0 μC at x = 0.20 m. Find E at x = 0.10 m and at x = 0.30 m.
2. Charges +2.0 μC at (0, 0) and −2.0 μC at (0.40 m, 0). Find E at the midpoint and at (0.20 m, 0.30 m).
3. Three charges +1.0 μC each sit at corners of a square of side 0.10 m. Find E at the empty fourth corner.
4. Find the null point for +9.0 μC at x = 0 and +1.0 μC at x = 0.40 m. Then for +9.0 μC at x = 0 and −1.0 μC at x = 0.40 m, find where E = 0 on the axis.
5. A charge +5.0 μC at origin and −5.0 μC at x = 0.10 m. Estimate E at x = 10 m on the axis using superposition exactly, then compare with a single +5.0 μC charge at origin. What does the comparison teach?
6. Four charges: +q at (±a, ±a) with signs +, +, −, − arranged as a quadrupole of your choosing; state your arrangement and find E at origin by symmetry or components. Use q = 1.0 μC, a = 0.10 m.
7. E at a point is (300, −400) N/C in components. Find magnitude, angle, and force on an electron there.
8. Two charges +3.0 μC and +6.0 μC are 0.30 m apart. A third charge is placed so net force on it is zero. Where? Does its sign matter for the location? For stability along the axis?

## Essay prompts

1. Field lines never cross and their density shows strength. Explain both rules from E = kQ/r² and the definition of E, not as drawing conventions.
2. "At a null point nothing electrical is happening." Refute using potential energy intuition or displacement: what happens to a positive charge nudged from the midpoint of two equal positive charges, along and across the axis?
3. Faraday's lines were once dismissed as unscientific. Why did the field picture win? Connect lines, superposition, and energy carried by light.

## Solutions

1. At midpoint, fields cancel: E = 0. At x = 0.30 m: from first charge, 8.99 × 10⁹ × 10⁻⁶/0.090 = 9.99 × 10⁴ N/C in +x; from second, distance 0.10 m, 8.99 × 10⁵ N/C in +x. Total ≈ 1.0 × 10⁶ N/C in +x.
2. Midpoint: each field 8.99 × 10⁹ × 2.0 × 10⁻⁶/0.040 = 4.50 × 10⁵ N/C, both in +x, total 9.0 × 10⁵ N/C in +x. At (0.20, 0.30): distance to each charge √(0.04 + 0.09) = 0.361 m, magnitude each 8.99 × 10⁹ × 2.0 × 10⁻⁶/0.13 = 1.38 × 10⁵ N/C. Directions: away from + charge, toward − charge; y-components cancel, x-components add: each E_x = 1.38 × 10⁵ × (0.20/0.361) = 7.66 × 10⁴, total E ≈ 1.53 × 10⁵ N/C in +x.
3. Place charges at (0,0), (0.10, 0), (0, 0.10); field point (0.10, 0.10). Two adjacent charges each give E = 8.99 × 10⁹ × 10⁻⁶/0.010 = 8.99 × 10⁵ N/C, one in +x, one in +y. Diagonal charge: distance 0.141 m, E = 4.50 × 10⁵ N/C at 45 degrees, components 3.18 × 10⁵ each. Total components (1.217 × 10⁶, 1.217 × 10⁶) N/C, magnitude 1.72 × 10⁶ N/C at 45 degrees from x-axis.
4. Like signs: 3/x = 1/(0.40 − x) gives x = 0.30 m from +9.0 μC. Opposite signs: null outside, beyond the smaller charge. Let d be distance beyond −1.0 μC: 9/(0.40 + d)² = 1/d², so 3/(0.40 + d) = 1/d, d = 0.20 m, position x = 0.60 m. Check directions there: fields oppose and magnitudes match.
5. E = k(5.0 × 10⁻⁶)[1/100 − 1/(9.90)²] = 44950 × (0.0100 − 0.010203) ≈ −9.1 N/C, meaning 9.1 N/C in −x. Single charge would give 44950/100 = 450 N/C. Near-cancellation of opposite charges leaves a field about 50 times smaller, falling as 1/r³: the dipole field of Topic 5.
6. Example arrangement: +q at (a, a) and (−a, −a), −q at (a, −a) and (−a, a). By symmetry E at origin is zero: opposite corners cancel pairwise. Any arrangement with inversion symmetry gives zero; arrangements without it give nonzero E of order kq/a² = 8.99 × 10⁵ N/C. State arrangement, then components decide.
7. Magnitude √(300² + 400²) = 500 N/C, angle arctan(−400/300) ≈ −53 degrees from +x. Force on electron: F = −eE, magnitude 1.602 × 10⁻¹⁹ × 500 = 8.0 × 10⁻¹⁷ N, direction opposite E, components (−4.8 × 10⁻¹⁷, +6.4 × 10⁻¹⁷) N.
8. Null where 3/x² = 6/(0.30 − x)², x from +3.0 μC: √3/x = √6/(0.30 − x), x ≈ 0.124 m. Location independent of third charge sign or size. Stability along axis: positive charge displaced toward either source is pushed back, stable along axis, unstable sideways; negative charge reverses both. No full stability, per Earnshaw.

## Summary

Field lines show direction by tangent, strength by density, start on positive and end on negative charges, and never cross. Total field is the vector sum of contributions, E = Σkqᵢ/rᵢ² r̂ᵢ, with symmetry cancelling components before arithmetic. Null points are cancellation points, not empty physics. You can now read diagrams quantitatively and compute multi-charge fields with components. Forward: Topic 5 applies superposition to point charges in standard geometries and to the dipole, the most important two-charge system in nature.
