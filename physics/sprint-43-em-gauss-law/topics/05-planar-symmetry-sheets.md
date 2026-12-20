# Topic 5 — Planar Symmetry: Sheets, Plates, and the Pillbox

Charge a large flat sheet of plastic, or consider the facing surfaces of a parallel-plate capacitor. Near the middle of a wide sheet, far from its edges compared with your distance from it, the setup looks the same after sliding sideways in any direction parallel to the sheet. That is planar symmetry. It forces the field to point perpendicular to the sheet, with magnitude depending only on distance from the sheet, and Gauss's law then delivers a startling result: for an ideal infinite sheet the field magnitude does not decrease with distance at all. You met this as the limit of a charged disk in the previous sprint. Now it falls out of a pillbox in three lines, and the factor-of-two traps around conducting plates can be settled permanently.

## The pillbox argument

**Planar symmetry** means charge density depends only on the coordinate perpendicular to a plane, call it x, not on position within the plane. An infinite uniform sheet, surface density σ in C/m², is the basic case. By symmetry **E** must be perpendicular to the sheet: a sideways component would pick a preferred direction in the plane, which the setup lacks. Also E can depend only on x, and by reflection symmetry across the sheet, E at distance x on one side is the mirror of E on the other side: equal magnitude, opposite direction, pointing away from the sheet if σ is positive, toward it if σ is negative.

Choose a **Gaussian pillbox**: a short cylinder or box straddling the sheet, with two flat faces of area A parallel to the sheet, one on each side, and a thin side wall. Flux through the side wall is zero because **E** is perpendicular to the sheet and therefore parallel to the side wall, perpendicular to its normal. Flux through the two faces: each face has **E** parallel to its outward normal (for positive σ), magnitude E, so each contributes EA, total 2EA. Enclosed charge is σA. Gauss's law: 2EA = σA/ε₀. Area cancels:

$$ E = σ / (2 ε₀) $$

on each side, directed away from a positive sheet, toward a negative sheet, independent of distance. For σ = 4.0 μC/m², E = 4.0 × 10⁻⁶/(2 × 8.85 × 10⁻¹²) ≈ 2.3 × 10⁵ N/C on each side, at 1 mm or 1 m, in the idealisation. Physically: moving away, each patch of sheet contributes less, but more of the sheet is effectively in view at a useful angle; the two effects cancel exactly for an infinite plane. Real sheets are finite, so the constant field holds only while distance is much smaller than sheet size, exactly the disk result from before: at x/R = 0.10 the field was already 10 percent below σ/(2ε₀). Far from a finite sheet, it looks like a point charge Q = σA and E falls as 1/x². Ratio first, formula second, as with wires.

## Two sheets, conducting plates, and the factor of two

Superposition of sheets is where factors of two are won and lost, so be explicit about what σ means in each sentence. Case one: a single non-conducting sheet, charge σ per area fixed in place. Field each side: σ/(2ε₀). Case two: two parallel sheets, +σ and −σ, the ideal capacitor. Between them fields add: σ/(2ε₀) + σ/(2ε₀) = σ/ε₀, pointing from positive to negative. Outside, fields cancel: E = 0. Case three: two sheets both +σ. Between them fields cancel, E = 0; outside they add to σ/ε₀ pointing away on each side. Case four: a conducting plate. Charge on a conductor sits on its surfaces and moves. An isolated conducting plate with total charge per projected area σ_total splits it equally between its two faces, σ_total/2 each, if nothing else is near. Field outside each face is then (σ_total/2)/ε₀ = σ_total/(2ε₀), using the conductor-surface result of Topic 7, and E = 0 inside the metal. But a capacitor plate facing an opposite plate carries its charge essentially all on the facing surface, density σ, and the field between plates is σ/ε₀. Same words, "charged plate", different σ definitions, factor of two apart. In every problem, state whether σ is per face or total, and whether the other side faces empty space or an opposite plate.

A thick slab of uniform volume charge, density ρ, thickness d, extends the pattern. Inside the slab, at distance x from its midplane, a pillbox enclosing charge ρ × 2x × A gives E = ρx/ε₀, linear in x, zero at midplane. Outside, E = ρd/(2ε₀), constant, matching a sheet with σ = ρd. Linear inside, constant outside: compare solid sphere (linear inside, 1/r² outside) and solid cylinder (linear inside, 1/r outside). The interior linearity is generic for uniform density; the exterior falloff encodes geometry: sphere spreads flux over area growing as r², cylinder as r, plane not at all.

> **Misconception:** "The field of a sheet is σ/ε₀." Sometimes, and sometimes σ/(2ε₀), and the difference is not pedantry, it is which physical object you mean. A single isolated sheet with density σ gives σ/(2ε₀) per side. The region between opposite sheets σ and −σ gives σ/ε₀. A conductor surface with local density σ gives σ/ε₀ just outside that surface. Quoting a formula without naming the configuration is how factor-of-two errors enter design calculations and stay there.

Another misconception: "Constant field with distance violates energy conservation, since a charge could gain energy forever." The infinite sheet has infinite total charge and infinite energy stored; the idealisation breaks before the paradox bites. Any real sheet is finite, its field falls at large distance, and total work to bring a charge from infinity is finite. Idealised infinities are local approximations, valid in a stated regime, not physical objects.

## Worked checks

**Check 1 — single sheet.** σ = +4.0 μC/m². E = σ/(2ε₀) ≈ 2.3 × 10⁵ N/C each side, away from sheet. Flux check with pillbox face A = 0.010 m²: flux out both faces = 2EA = 2 × 2.3 × 10⁵ × 0.010 ≈ 4.5 × 10³ N·m²/C. Enclosed charge σA = 4.0 × 10⁻⁸ C, divided by ε₀: 4.0 × 10⁻⁸/8.85 × 10⁻¹² ≈ 4.5 × 10³. Consistent.

**Check 2 — capacitor pair.** Plates carry σ = ±2.5 μC/m² on facing surfaces. Between: E = σ/ε₀ = 2.5 × 10⁻⁶/8.85 × 10⁻¹² ≈ 2.8 × 10⁵ N/C, from positive to negative plate. Outside, ideal: 0. An electron between plates feels force eE ≈ 1.602 × 10⁻¹⁹ × 2.8 × 10⁵ ≈ 4.5 × 10⁻¹⁴ N toward the positive plate, acceleration eE/m_e ≈ 5.0 × 10¹⁶ m/s². Huge acceleration, tiny mass: the check is that atomic-scale forces are normal here, not a sign of arithmetic error.

**Check 3 — charged slab.** Slab thickness d = 0.040 m, ρ = 5.0 × 10⁻⁷ C/m³. Outside: E = ρd/(2ε₀) = 5.0 × 10⁻⁷ × 0.040/(2 × 8.85 × 10⁻¹²) ≈ 1.13 × 10³ N/C. At x = 0.010 m from midplane inside, half the half-thickness: E = ρx/ε₀ = 5.0 × 10⁻⁷ × 0.010/8.85 × 10⁻¹² ≈ 5.6 × 10² N/C. At the surface x = 0.020 m, interior formula gives 1.13 × 10³ N/C, matching outside: no jump, because there is no surface charge layer, only volume charge ending.

## Calculation exercises

1. A single sheet carries σ = +4.0 μC/m². Find E on each side, magnitude and direction. Repeat for σ = −4.0 μC/m².
2. A single sheet carries σ = −1.5 μC/m². Find E magnitude near the sheet. What σ would give E = 1.0 × 10⁵ N/C for a single sheet?
3. Two large sheets carry +3.0 μC/m² and −3.0 μC/m². Find E between them and outside, idealised.
4. Two large sheets both carry +3.0 μC/m². Find E between them and outside.
5. An isolated conducting plate carries total charge per projected area σ_total = 2.0 μC/m², split equally between faces. Find σ on each face and E just outside each face. Compare with a capacitor plate whose facing surface has σ = 2.0 μC/m²: field between plates?
6. A slab thickness 0.040 m, ρ = 5.0 × 10⁻⁷ C/m³. Find E at the midplane, at x = 0.010 m from midplane, at the surface, and outside.
7. A disk radius 0.15 m, σ = 3.0 μC/m², field on axis at x = 0.015 m was 1.53 × 10⁵ N/C in the previous sprint. Compare with σ/(2ε₀) and explain the difference using x/R.
8. An electron sits near a single sheet σ = +2.0 μC/m². Find E, force on the electron, and its acceleration magnitude and direction.

## Essay prompts

1. Explain why sheet field is constant with distance while line field falls as 1/r and point field as 1/r², in terms of flux spreading. What geometry would give field growing with distance, and why does nature not offer it here?
2. Settle the factor of two for a sceptical colleague: single sheet, capacitor pair, isolated conducting plate. Define σ in each case and show where each factor comes from, pillbox or superposition.
3. A real charged plastic sheet 0.50 m across: at what distances is σ/(2ε₀) a good approximation, when does point-charge behaviour take over, and what happens in between? Give ratio criteria, not just words.

## Solutions

1. E = σ/(2ε₀) = 4.0 × 10⁻⁶/(1.77 × 10⁻¹¹) ≈ 2.3 × 10⁵ N/C, away from sheet on both sides. For σ negative: same magnitude, toward the sheet on both sides.
2. E = 1.5 × 10⁻⁶/(2 × 8.85 × 10⁻¹²) ≈ 8.5 × 10⁴ N/C toward the sheet. For E = 1.0 × 10⁵ N/C single sheet: σ = 2ε₀E = 2 × 8.85 × 10⁻¹² × 1.0 × 10⁵ ≈ 1.77 × 10⁻⁶ C/m² = 1.77 μC/m².
3. Between: fields add, E = σ/ε₀ = 3.0 × 10⁻⁶/8.85 × 10⁻¹² ≈ 3.4 × 10⁵ N/C from + to − sheet. Outside: cancel, E ≈ 0 idealised, fringing at edges ignored.
4. Between: fields oppose, E = 0. Outside each side: fields add, E = σ/ε₀ ≈ 3.4 × 10⁵ N/C pointing away from the pair.
5. Each face σ_face = 1.0 μC/m². E outside each face = σ_face/ε₀ = 1.0 × 10⁻⁶/8.85 × 10⁻¹² ≈ 1.13 × 10⁵ N/C, equivalently σ_total/(2ε₀). Capacitor plate facing σ = 2.0 μC/m²: E between plates = σ/ε₀ ≈ 2.26 × 10⁵ N/C. Factor two from configuration and σ definition, as warned.
6. Midplane x = 0: E = 0. x = 0.010 m: E = ρx/ε₀ ≈ 5.6 × 10² N/C away from midplane. Surface x = 0.020 m: ≈ 1.13 × 10³ N/C. Outside: constant ≈ 1.13 × 10³ N/C, equal to sheet value with σ = ρd = 2.0 × 10⁻⁸ C/m².
7. σ/(2ε₀) = 3.0 × 10⁻⁶/(1.77 × 10⁻¹¹) ≈ 1.69 × 10⁵ N/C. Disk value 1.53 × 10⁵ is 0.90 of that. x/R = 0.10, so finite size already costs 10 percent; sheet formula needs x much smaller than R, and at x comparable to R the disk formula or numerical integration is required.
8. E = σ/(2ε₀) = 2.0 × 10⁻⁶/1.77 × 10⁻¹¹ ≈ 1.13 × 10⁵ N/C away from sheet. Force on electron: F = eE ≈ 1.602 × 10⁻¹⁹ × 1.13 × 10⁵ ≈ 1.8 × 10⁻¹⁴ N toward the sheet. Acceleration a = F/m_e ≈ 1.8 × 10⁻¹⁴/9.11 × 10⁻³¹ ≈ 2.0 × 10¹⁶ m/s² toward the sheet.

## Summary

Planar symmetry and a pillbox give E = σ/(2ε₀) each side of a single sheet, independent of distance in the idealisation; opposite sheets give σ/ε₀ between and zero outside, and conducting plates require care about σ per face versus total. A uniform slab has E linear inside, constant outside. Finite sheets need distance much smaller than sheet size for the constant-field formula. You can now do sheet, plate, capacitor, and slab fields without factor-of-two errors. Forward: Topic 6 turns to conductors in equilibrium, where Gauss's law proves where charge must sit.
