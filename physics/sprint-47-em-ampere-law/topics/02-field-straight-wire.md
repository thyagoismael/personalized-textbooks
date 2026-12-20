# Topic 2 — Field of a Straight Wire

Every cable in a house, every overhead line, every busbar in a panel is, to first approximation, a straight wire. Its magnetic field is the single most used result in magnetostatics: it sets compass deflections, forces between conductors (Topic 3), interference into nearby signal cables, and the field exposure around power lines. Summing Biot–Savart elements along a straight wire is a clean integral, and its result is simple enough to memorise — provided you also memorise when it stops applying.

## The infinite wire

For a very long straight wire carrying steady current I, the field at perpendicular distance a from the wire is

$$ B = μ₀ I/(2π a) = (2.0 × 10⁻⁷) × I/a  (SI units) $$

The direction is tangent to circles centred on the wire: grasp the wire with your right hand, thumb along the current, and your fingers curl in the direction of **B**. The magnitude depends only on a, not on position along the wire — that is the translational symmetry of an infinite wire. Note the 1/a falloff, slower than the 1/a² of a single element, because as you move away, a longer stretch of wire contributes significantly. The constant μ₀/2π = 2.0 × 10⁻⁷ T·m/A is worth memorising; most wire calculations are one multiplication with it.

How long is "very long"? The infinite formula is accurate when the distance a is small compared with the wire's length and small compared with the distance to either end. A 10 m cable run, measured 5 cm away near its middle, is infinite for all practical purposes. The same cable measured 5 m away is not; then the return conductor and the rest of the circuit matter as much as the cable itself.

## Finite wire

For a straight segment of length L, at a point on its perpendicular bisector at distance a, summing the elements gives

$$ B = (μ₀ I/(2π a)) × (L/2)/√(a² + (L/2)²) $$

The bracket is a correction factor below 1. When a is much smaller than L/2, the factor approaches 1 and the infinite result returns. When a is much larger than L, the factor approaches L/(2a), giving B ≈ μ₀ I L/(4π a²) — the single-element form with ds replaced by L, as it must: from far away the segment looks like one element (though a real circuit's other parts then dominate, because an isolated segment is not a steady current). For a point not on the bisector, the factor involves the angles subtended by the two ends; the bisector case covers most estimates, and the pattern — correction factor set by geometry ratios — is the transferable skill.

> **Misconception:** "B = μ₀I/(2πa) works for any wire as long as I measure a correctly." It fails near ends, for short segments, and whenever a is comparable to the distance to the return path. A go-and-return pair (live and neutral in one cable) produces fields that nearly cancel at distances large compared with the pair's separation, falling roughly as 1/a² there, not 1/a. That cancellation is why twisting or bundling go and return conductors reduces stray field and interference.

## Inside a solid wire

Current also flows inside the conductor. For a long solid cylindrical wire of radius R carrying total current I distributed uniformly over its cross-section, symmetry plus Ampère's law (proved in Topic 5, stated here for use) gives

$$ B = μ₀ I r/(2π R²) for r < R;   B = μ₀ I/(2π r) for r > R $$

Inside, B grows linearly with r because the enclosed current grows as r² while the circumference grows as r. At the surface r = R both formulas agree: B = μ₀I/(2πR), the maximum. At the centre B = 0. For alternating current the distribution is not uniform — the skin effect crowds current toward the surface — so the interior formula is a DC (or low-frequency) result. The exterior formula, by contrast, depends only on total I and holds regardless of how current is distributed inside, as long as the distribution is cylindrically symmetric.

A hollow tube or coaxial cable is the extreme case: inside the hollow region B = 0 (no enclosed current), and outside a coaxial cable with equal go and return currents B = 0 as well. That is the design point of coax: the signal's field is confined between inner conductor and shield, neither leaking out nor (by the same token) letting external fields in easily.

## Superposition of wires

With several wires, compute each wire's field vector at the point and add. Directions come from the right-hand rule for each wire separately. Two common configurations: currents in the same direction produce fields that cancel at the midpoint between identical wires and reinforce outside; currents in opposite directions reinforce between the wires and partly cancel outside. Draw the circles, mark the tangent direction at your point for each wire, then add with signs. This is exactly the superposition discipline of PHYS-042, with tangent directions replacing radial ones.

> **Misconception:** "A wire's field points away from the wire like an electric field from a charged line." It does not. The electric field of a charged line is radial; the magnetic field of a current is azimuthal — tangent to circles around the wire. A compass beside a vertical wire points horizontally, perpendicular to the line joining it to the wire, not toward or away from the wire. Confusing these two geometries is the most common direction error in this sprint.

## Worked checks

**Check 1 — bench wire.** I = 10 A, a = 0.020 m. B = 2.0 × 10⁻⁷ × 10/0.020 = 1.0 × 10⁻⁴ T = 100 μT, about twice Earth's field. A compass 2 cm from a 10 A lead is dominated by the lead. Units: (T·m/A)(A)/(m) = T. Scaling: at a = 0.20 m, B = 10 μT, a tenth as much — 1/a, not 1/a².

**Check 2 — household circuit.** A 20 A circuit, field point 0.10 m from a single conductor (return far away): B = 2.0 × 10⁻⁷ × 20/0.10 = 4.0 × 10⁻⁵ T = 40 μT, comparable to Earth's field. With the return conductor 1 cm away in the same cable, at 0.10 m the pair's field is roughly the difference of two nearly equal 1/a fields, of order B × (separation/a) ≈ 40 μT × 0.1 = 4 μT. Geometry of the return path is a design variable, not a detail.

**Check 3 — finite correction.** L = 1.0 m, a = 0.10 m, I = 10 A. Infinite formula: 20 μT. Correction factor: 0.50/√(0.010 + 0.25) = 0.50/0.510 = 0.98. B ≈ 19.6 μT. The infinite formula errs by 2% here. Move to a = 0.50 m: factor 0.50/√(0.25 + 0.25) = 0.71, and the infinite formula overestimates by about 40%. Ratio a/L decides, every time.

## Calculation exercises

1. A long wire carries 5.0 A. Find B at a = 0.050 m, and state the direction relative to the wire and the current.
2. What current in a long wire produces B = 50 μT at a = 0.030 m?
3. Two long parallel wires 0.10 m apart carry 10 A each, in opposite directions. Find B at the midpoint. Repeat for currents in the same direction.
4. A solid wire of radius R = 2.0 mm carries I = 20 A uniformly. Find B at r = 1.0 mm and at the surface.
5. A segment L = 0.40 m carries I = 10 A. Find B on its perpendicular bisector at a = 0.10 m, and compare with the infinite-wire value.
6. A long wire's field is 80 μT at some distance. What is it at twice the distance? At half the distance? Contrast with a point charge's field.
7. A go-and-return pair, separation d = 0.010 m, carries I = 10 A. Estimate B at a = 1.0 m using B ≈ μ₀ I d/(2π a²), and compare with a single wire's field at 1.0 m.
8. A cable of radius 5.0 mm carries 100 A. Find B at its surface. A steel tool nearby is attracted — is this field large or small compared with a typical fridge magnet's surface field of a few millitesla?

## Essay prompts

1. Explain physically why the summed field of a long wire falls as 1/a even though each element contributes 1/r². Where does the "extra" contribution come from as a grows?
2. A clamp meter measures current by sensing B around a cable. Why must it clamp around one conductor only, and what does it read if clamped around a whole two-core cable carrying 10 A to a load? Connect to the go-and-return cancellation.
3. "Inside a wire carrying current there is no magnetic field, because the wire is neutral." Refute this, distinguishing electric neutrality from magnetic field, and state where B inside a solid wire is largest.

## Solutions

1. B = 2.0 × 10⁻⁷ × 5.0/0.050 = 2.0 × 10⁻⁵ T = 20 μT, tangent to the circle around the wire, direction by right-hand rule: thumb along I, fingers curl along B.
2. I = B a/(2.0 × 10⁻⁷) = (50 × 10⁻⁶)(0.030)/(2.0 × 10⁻⁷) = 7.5 A.
3. Opposite currents: each wire gives B = 2.0 × 10⁻⁷ × 10/0.050 = 40 μT at the midpoint, and the directions agree (both into the page if left wire current is up and right wire current is down), so B = 80 μT. Same direction: the two 40 μT fields oppose and cancel; B = 0 at the midpoint.
4. Inside: B = μ₀ I r/(2π R²) = 2.0 × 10⁻⁷ × 20 × 0.0010/(0.0020)² = 2.0 × 10⁻⁷ × 20 × 250 = 1.0 × 10⁻³ T = 1.0 mT. Surface: B = 2.0 × 10⁻⁷ × 20/0.0020 = 2.0 × 10⁻³ T = 2.0 mT. Half the radius, half the field, as the linear law requires.
5. Infinite value: 2.0 × 10⁻⁷ × 10/0.10 = 20 μT. Correction: 0.20/√(0.010 + 0.040) = 0.20/0.224 = 0.894. B ≈ 17.9 μT, about 11% below the infinite value.
6. Twice the distance: 40 μT. Half: 160 μT. A point charge's E would fall to a quarter at twice the distance; the wire's B falls only to a half, because more wire contributes.
7. B ≈ 2.0 × 10⁻⁷ × 10 × 0.010/(1.0)² = 2.0 × 10⁻⁸ T = 0.020 μT. A single wire would give 2.0 × 10⁻⁷ × 10/1.0 = 2.0 μT. The pair is a hundred times weaker at this distance; cancellation, not shielding, does it.
8. B = 2.0 × 10⁻⁷ × 100/0.0050 = 4.0 × 10⁻³ T = 4.0 mT, the same order as a fridge magnet's surface field. Large currents make respectable magnets; that is why busbar forces (next topic) cannot be ignored.

## Summary

A long straight wire produces B = μ₀I/(2πa), circling the wire by the right-hand rule, with a finite-length correction factor (L/2)/√(a² + (L/2)²) on the bisector, linear growth inside a solid wire, and cancellation for go-and-return pairs at large distance. You can now compute wire fields, superpose several wires, and judge the infinite-wire approximation by the ratio a/L. Forward: Topic 3 puts a second wire in this field — the force between parallel conductors, once the very definition of the ampere.
