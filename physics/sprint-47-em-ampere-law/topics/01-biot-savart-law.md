# Topic 1 — The Biot–Savart Law

Put a compass beside a wire carrying current from a battery. The needle turns. Reverse the battery and it turns the other way. Move the compass farther away and the deflection shrinks. In the previous sprint (em-magnetic-fields) you learned what a magnetic field **B** does to moving charges and currents. This sprint answers the reverse question: given the currents, what **B** do they create? The most general tool for steady currents is the Biot–Savart law. It is the magnetic analogue of building an electric field by adding contributions from small pieces of charge: cut the circuit into tiny current elements, compute each element's contribution, and add them as vectors.

A **steady current** means the current at each point does not change with time, so charge does not pile up anywhere. In practice that requires a complete closed circuit (or currents fed from far away). A single isolated current element cannot exist on its own in a steady situation — charge would accumulate at its ends — but as a mathematical piece of a real circuit it is perfectly well defined, and summing the pieces gives the field of the whole circuit.

## The law

A **current element** is a short piece of wire of length ds carrying current I, represented by the vector I d**s**, where d**s** points along the conventional current. Its contribution to the magnetic field at a point P, located a distance r from the element, is

$$ dB = (μ₀/4π) × I ds sin θ / r² $$

where θ is the angle between d**s** and the line from the element to P, and **μ₀**, the permeability of free space, is μ₀ ≈ 4π × 10⁻⁷ T·m/A, so μ₀/4π ≈ 1.0 × 10⁻⁷ T·m/A. The direction of d**B** is given by the cross product

$$ dB vector = (μ₀/4π) × I (ds × r̂) / r² $$

where r̂ is the unit vector from the element toward P. Read it as a right-hand rule: point the fingers of your right hand along the current element, curl them toward r̂, and your thumb gives d**B**. Equivalently, d**B** is perpendicular to both d**s** and r̂. That perpendicularity is the first big difference from electrostatics: the field of a charge points along the line to the charge, but the field of a current element points sideways, circulating around the current.

Three features deserve attention. First, the 1/r² falloff: each element's contribution is inverse-square, like Coulomb's law. But when you sum elements along a long wire, the total falls only as 1/r (Topic 2), because more elements contribute as you move away. Do not confuse the element law with the summed result. Second, the sin θ factor: an element produces no field at points on its own line (θ = 0 or 180 degrees) and maximum field at points beside it (θ = 90 degrees). Third, superposition holds: the total **B** is the vector sum (integral) of contributions from every element of every current in the problem. Fields from separate circuits simply add.

Units check: μ₀ has units T·m/A, I ds has A·m, r² has m², so dB has tesla. If a calculation gives anything else, the algebra is wrong before the arithmetic starts.

> **Misconception:** "Biot–Savart is an approximation, like a rule of thumb." For steady currents in vacuum it is exact — it is one of the fundamental laws of magnetostatics, equivalent (with suitable boundary conditions) to Ampère's law in Topic 5. What is approximate is applying it to rapidly changing currents, where displacement current and retardation matter; that correction arrives with Maxwell's equations (em-maxwell-equations).

## Moving charges and other current distributions

Current is moving charge, so the same law can be written for one charge q moving at velocity **v** (slowly compared with light):

$$ B = (μ₀/4π) × q v sin θ / r², direction of v × r̂ $$

This is consistent with I ds corresponding to q**v**: in a wire, the sum of q**v** over the moving carriers in a segment equals I d**s**. Note the sign: for a negative charge the field reverses, because q carries its sign. A beam of electrons produces a field circulating opposite to a conventional current in the same direction of motion.

Currents are not always confined to wires. A **surface current density** K (amperes per metre of width) describes current flowing in a sheet, and a **volume current density** J (amperes per square metre) describes current through a bulk conductor. The Biot–Savart integral then runs over area or volume instead of length, with K dA or J dV replacing I ds. You will not need heavy versions of these integrals in this sprint, but you should recognise the symbols: J appears in the differential form of Ampère's law, and K appears for sheets and for magnetised materials in Topic 8.

## How a Biot–Savart calculation goes

The procedure mirrors continuous charge distributions from PHYS-042. One: draw the geometry and mark the field point. Two: choose a symmetry argument if one exists — often components of d**B** perpendicular to some axis cancel in pairs, leaving one component to integrate. Three: write dB, express r and θ (or sin θ) in terms of one integration variable, and integrate over the source. Four: check the result — units, direction by right-hand rule, and a limiting case. The loop in Topic 4 is the model example: by symmetry only the axial component survives.

When is Biot–Savart the right tool, and when is Ampère's law better? Biot–Savart always works for steady currents but may require a hard integral. Ampère's law (Topic 5) gives the field in one line when symmetry is high — long straight wires, solenoids, toroids — and is nearly useless for finding **B** point by point when symmetry is low, though the law itself remains true. Choosing between them is a skill this sprint trains deliberately.

> **Misconception:** "The field circles the wire, so at a point beside a short segment B must be tangent to a circle around that segment's centre." The total field of a complete circuit does circulate in a loose sense, but each element contributes perpendicular to its own d**s** and to r̂. For a bent or finite circuit the summed field lines are closed curves (Topic 7) that need not be circles, and need not be centred on any one segment.

## Worked checks

**Check 1 — one element.** I = 10 A, ds = 0.020 m, field point r = 0.050 m away at θ = 90 degrees. dB = 10⁻⁷ × 10 × 0.020/(0.050)² = 10⁻⁷ × 0.20/0.0025 = 8.0 × 10⁻⁶ T = 8.0 μT. Compare Earth's field, roughly 25–65 μT depending on location: one 2 cm piece of a 10 A wire, 5 cm away, already contributes a noticeable fraction of Earth's field. The rest of the circuit contributes too; this is one term of the sum, not the total.

**Check 2 — angle matters.** Same element, but the point is at θ = 30 degrees. sin 30 degrees = 0.50, so dB halves to 4.0 μT. At θ = 0, on the line of the element itself, dB = 0. Limiting-case check: a compass placed exactly on the extension of a straight segment feels no field from that segment — though other parts of the circuit still act on it.

**Check 3 — a moving proton.** q = +1.602 × 10⁻¹⁹ C, v = 1.0 × 10⁶ m/s, point r = 1.0 × 10⁻⁹ m away at θ = 90 degrees. B = 10⁻⁷ × 1.602 × 10⁻¹⁹ × 10⁶/(10⁻⁹)² = 10⁻⁷ × 1.602 × 10⁻¹³/10⁻¹⁸ = 1.6 × 10⁻² T = 16 mT. Small charge, but the distance is atomic, so r² is tiny. Magnitude lesson: magnetic fields from single charges are negligible at bench distances and significant at atomic ones, which is why magnetism in matter (Topic 8) is an atomic-scale story summed over Avogadro-scale numbers.

## Calculation exercises

1. A current element I = 5.0 A, ds = 0.030 m. Find dB at r = 0.040 m, θ = 90 degrees.
2. I = 12 A, ds = 0.010 m, r = 0.020 m, θ = 30 degrees. Find dB.
3. The same element as Exercise 2, but the field point lies on the line of the element, ahead of it. Find dB and explain in one sentence.
4. A charge q = +2.0 μC moves at v = 3.0 × 10⁵ m/s. Find B at r = 0.10 m, θ = 90 degrees. What changes if q = −2.0 μC?
5. An element's current doubles and the field point moves to three times the distance, same θ. By what factor does dB change?
6. Two identical elements each contribute 4.0 μT at a point. Find the total if the contributions point (a) the same way, (b) opposite ways, (c) at right angles to each other.
7. A current element points in the +x direction. State the direction of d**B** at a point displaced from the element in (a) the +y direction, (b) the −y direction, (c) the +z direction. Use d**s** × r̂.
8. Estimate dB from a 0.10 m element carrying 100 A at r = 0.20 m, θ = 90 degrees, and compare with Earth's field of about 50 μT. Why is this not the field of a real 100 A circuit?

## Essay prompts

1. Coulomb's law and Biot–Savart both have 1/r². Explain why the field of a long wire falls as 1/r while the field of a long charged line also falls as 1/r, and why a point charge and a current element are not parallel concepts (one can exist alone, the other cannot).
2. "Since dB is perpendicular to the current, magnetic field lines can never point along a wire." Is that true for a solenoid, where the field inside points along the axis? Reconcile using superposition of elements.
3. A student computes the field beside a battery lead using one 1 cm element and gets 2 μT, then measures 80 μT. Explain what went wrong and what the correct calculation must include.

## Solutions

1. dB = 10⁻⁷ × 5.0 × 0.030/(0.040)² = 10⁻⁷ × 0.15/0.0016 ≈ 9.4 × 10⁻⁶ T = 9.4 μT, perpendicular to both element and r̂.
2. dB = 10⁻⁷ × 12 × 0.010 × 0.50/(0.020)² = 10⁻⁷ × 0.060/0.00040 = 1.5 × 10⁻⁵ T = 15 μT.
3. dB = 0, because sin 0 degrees = 0: an element produces no field on its own line. Other parts of the circuit may still contribute.
4. B = 10⁻⁷ × (2.0 × 10⁻⁶)(3.0 × 10⁵)/(0.10)² = 10⁻⁷ × 0.60/0.010 = 6.0 × 10⁻⁶ T = 6.0 μT. For negative q the magnitude is the same and the direction reverses.
5. dB scales as I/r², so the factor is 2/3² = 2/9 ≈ 0.22.
6. (a) 8.0 μT. (b) 0. (c) √(4.0² + 4.0²) ≈ 5.7 μT, at 45 degrees between them. Vector addition, never magnitude addition unless directions match.
7. d**s** along +x. (a) x̂ × ŷ = +z, out of the page if x is right and y is up. (b) x̂ × (−ŷ) = −z, into the page. (c) x̂ × ẑ = −y. In each case d**B** is perpendicular to both vectors.
8. dB = 10⁻⁷ × 100 × 0.10/(0.20)² = 10⁻⁷ × 10/0.040 = 2.5 × 10⁻⁵ T = 25 μT, about half Earth's field. A real circuit is a closed loop; every other element also contributes, and the return conductor's field partly cancels or adds depending on geometry. The single-element number is one term of an integral.

## Summary

The Biot–Savart law, dB = (μ₀/4π) I ds sin θ/r² with direction d**s** × r̂, gives the field contribution of each current element; the total field is the vector sum over the whole circuit. You can now compute element contributions, state directions with the right-hand rule, handle moving charges, and judge when this integral tool is needed versus when symmetry will let Ampère's law do the work. Forward: Topic 2 sums the elements along a straight wire — the most common geometry in every installation you will ever wire.
