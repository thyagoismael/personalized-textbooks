# Topic 5 — Ampère's Law

Biot–Savart always works and sometimes hurts: the integral for a solenoid wound with a thousand turns is not something you want to do element by element. Ampère's law is the shortcut that symmetry buys you. It relates the circulation of **B** around a closed loop to the current passing through that loop, and when the geometry forces **B** to have constant magnitude along a well-chosen loop, the field falls out in one line. It is the magnetic counterpart of Gauss's law for **E** (em-gauss-law), with the same moral: the law is always true, but it only *solves* for the field when symmetry cooperates.

## The law

For steady currents, the line integral of **B** around any closed path C equals μ₀ times the net current passing through any surface bounded by C:

$$ ∫_C B · ds = μ₀ I_enc $$

Read the left side as **circulation**: walk around the closed path, at each step take the component of **B** along your walking direction, multiply by the step length, and add. The right side counts current through the loop with a sign set by the right-hand rule: curl your fingers in the walking direction, your thumb defines positive current direction; currents along the thumb count positive, against it negative. I_enc is the **enclosed current** — net current threading the loop, not current near it, not current inside the material of the path (the path is imaginary; you may draw it anywhere, including through empty space or through conductors).

The differential form, from Stokes' theorem (vector-calculus sprint), is curl **B** = μ₀ **J** for steady currents: at each point, the curl of **B** is μ₀ times the current density there. Where J = 0, curl **B** = 0 — but **B** itself need not be zero, a distinction the misconception box below insists on. The full Maxwell version adds a displacement-current term for changing electric fields; that is em-maxwell-equations, and it is what makes electromagnetic waves possible. Here, steady currents only.

> **Misconception:** "If I_enc = 0 for my loop, then B = 0 on the loop." False. The law constrains the circulation, not the local field. Draw a loop beside a long wire that does not enclose it: circulation is zero — B·ds contributions cancel around the loop — while B is plainly nonzero at every point of the loop. Gauss's law has the same trap: zero enclosed charge does not mean zero E. The law is a global constraint; symmetry is what turns it into a local value.

## Using it: the symmetry recipe

One: identify the symmetry — cylindrical (long wire, solenoid approximated as current sheet), planar (sheet current), toroidal. Two: argue from symmetry what direction **B** must point and what it can depend on. Three: choose an **Amperian loop** (the closed path C) along which B·ds is either constant × length or zero, segment by segment. Four: compute I_enc with signs. Five: solve, then check direction and a limiting case.

Worked pattern, the long wire re-derived: symmetry says **B** circles the wire with magnitude depending only on radius a. Choose C as a circle of radius a centred on the wire. B is tangent everywhere, constant in magnitude, so ∫_C B·ds = B × 2πa. I_enc = I. Hence B = μ₀I/(2πa) — Topic 2's result in three lines instead of an integral. That is the entire value proposition.

Second pattern, an infinite sheet of current: current flows in a plane with surface density K (amperes per metre of width, perpendicular to flow). Symmetry says **B** is parallel to the sheet, perpendicular to the current, opposite on the two sides, magnitude independent of distance. A rectangular Amperian loop straddling the sheet, long sides of length L parallel to **B**, gives circulation 2BL (both long sides contribute equally; short sides contribute nothing since B is perpendicular to ds there). Enclosed current: K × L. So B = μ₀K/2 on each side, independent of distance — the magnetic analogue of the charged sheet's constant E = σ/(2ε₀), with the same "infinite sheet" domain warning: real sheets are finite, and near edges the field fringes and falls.

> **Misconception:** "Ampère's law only applies to loops I can draw around a wire." It applies to every closed path in every steady-current situation, including paths through the middle of nowhere and paths threading no current. What varies is usefulness. If symmetry does not make B constant (or zero) along your path, the law gives one equation linking many unknown field values — true, but not a solution. Then Biot–Savart, or numerical methods, do the work.

## Sign discipline and enclosed current

Most Ampère errors are sign and counting errors, not concept errors. Fix the walking direction first; the thumb then fixes positive current. A loop threaded by 10 A one way and 4 A the other has I_enc = 6 A in the thumb direction. A loop around a whole two-core cable carrying 10 A out and 10 A back has I_enc = 0, hence zero circulation — consistent with the near-cancellation of Topic 2, and the reason a clamp meter around the whole cable reads zero. A loop inside a solid wire at radius r encloses only the fraction of current within r, which is exactly how the linear interior field of Topic 2 is derived: I_enc = I r²/R², circulation B × 2πr, so B = μ₀Ir/(2πR²).

Also note what I_enc does not include: currents that pass through the loop twice in opposite directions cancel; currents outside the loop contribute to **B** on the loop but not to its circulation. That last fact surprises people, and it is worth sitting with: an external wire strongly affects the field at every point of your loop, yet its net contribution to the circulation is exactly zero. The law is a statement about the whole loop, not about any point.

## Worked checks

**Check 1 — circulation numbers.** Long wire, I = 10 A, circular loop a = 0.050 m around it. B = 2.0 × 10⁻⁷ × 10/0.050 = 40 μT. Circulation: B × 2πa = 40 × 10⁻⁶ × 0.314 ≈ 1.26 × 10⁻⁵ T·m. Right side: μ₀I = 4π × 10⁻⁷ × 10 ≈ 1.26 × 10⁻⁵ T·m. Agreement, as required. Units: T·m on both sides.

**Check 2 — sheet.** K = 100 A/m. B = μ₀K/2 = 4π × 10⁻⁷ × 100/2 ≈ 6.3 × 10⁻⁵ T = 63 μT on each side, opposite directions, independent of distance (ideal sheet). A solenoid's winding is approximately such a sheet rolled into a cylinder — Topic 6 cashes this in.

**Check 3 — zero enclosed, nonzero field.** Two wires, 10 A up and 10 A down, 0.10 m apart. A large loop enclosing both: I_enc = 0, circulation zero. Yet at the midpoint between the wires B = 80 μT (Topic 2, Exercise 3). Both statements are true simultaneously; if that feels contradictory, re-read the misconception box.

## Calculation exercises

1. A circular Amperian loop of radius 0.10 m around a long wire has circulation ∫_C B·ds = 2.5 × 10⁻⁵ T·m. Find the enclosed current and B on the loop.
2. A loop is threaded by currents 12 A and 5.0 A in one direction and 9.0 A in the opposite direction. Find I_enc with sign relative to the first direction, and the circulation.
3. An infinite sheet carries K = 250 A/m. Find B on each side and state directions relative to the current.
4. A solid wire R = 3.0 mm carries I = 30 A uniformly. Use Ampère's law to find B at r = 1.5 mm, showing I_enc explicitly.
5. A coaxial cable: inner conductor carries 8.0 A one way, outer shield carries 8.0 A back. Find B (a) between inner conductor and shield at radius a, as a formula, (b) outside the cable. Explain with I_enc.
6. A rectangular Amperian loop near a long wire does not enclose the wire. What is its circulation? Is B zero on the loop? Explain in two sentences.
7. A solenoid is approximated as a current sheet with K = nI where n = 2000 turns/m and I = 1.5 A. Estimate B inside using the sheet result doubled (explain the doubling in your solution), and B outside.
8. A loop encloses a wire carrying 20 A, but the loop is not circular and B varies along it. What can you still state exactly? What can you not state?

## Essay prompts

1. Gauss's law and Ampère's law are both "always true, sometimes useful." Compare what each constrains (flux versus circulation), what source each counts (charge versus current), and give one geometry where each solves the field in one line and one where it does not.
2. "An external current cannot affect the circulation, so it cannot affect the field on my loop." Refute the inference, with the two-wire midpoint as your example.
3. Why does Ampère's law in the form given here fail for a charging capacitor, and what must be added? (You are not expected to derive it; state what goes wrong with "the current through the loop" when the loop's surface can be chosen two ways.)

## Solutions

1. I_enc = circulation/μ₀ = 2.5 × 10⁻⁵/(4π × 10⁻⁷) ≈ 19.9 A ≈ 20 A. B = circulation/(2πa) = 2.5 × 10⁻⁵/0.628 ≈ 4.0 × 10⁻⁵ T = 40 μT, tangent to the loop.
2. I_enc = 12 + 5.0 − 9.0 = +8.0 A. Circulation = μ₀ × 8.0 ≈ 1.0 × 10⁻⁵ T·m, sign positive for walking direction whose thumb matches the first direction.
3. B = μ₀K/2 = 4π × 10⁻⁷ × 250/2 ≈ 1.57 × 10⁻⁴ T = 157 μT on each side, parallel to the sheet and perpendicular to the current, opposite directions on the two sides (right-hand rule: fingers along current, thumb... precisely, B direction is given by K direction cross sheet normal).
4. I_enc = I r²/R² = 30 × (1.5/3.0)² = 7.5 A. Circulation B × 2πr = μ₀I_enc, so B = μ₀ × 7.5/(2π × 0.0015) = 2.0 × 10⁻⁷ × 7.5/0.0015 = 1.0 × 10⁻³ T = 1.0 mT, circling the axis.
5. (a) A circular loop between conductor and shield encloses only the inner 8.0 A: B = μ₀ × 8.0/(2πa), circling the axis. (b) Outside, I_enc = 8.0 − 8.0 = 0 and by cylindrical symmetry B is constant on a circular loop, so B × 2πa = 0 gives B = 0. Note the logic needs symmetry plus the law; I_enc = 0 alone would not suffice.
6. Circulation is zero because I_enc = 0. B is not zero on the loop; the wire's field exists at every point of the loop, and its tangential components cancel in the sum around the closed path.
7. A solenoid's winding is a cylindrical sheet; inside, the sheet's field contributions add to B = μ₀K = μ₀nI (the factor of two relative to a flat sheet comes because the "other side" of the cylinder contributes in the same direction inside, while outside the two sides cancel). B_inside ≈ 4π × 10⁻⁷ × 2000 × 1.5 ≈ 3.8 × 10⁻³ T = 3.8 mT along the axis; B_outside ≈ 0 for the ideal long solenoid. Topic 6 does this properly.
8. Exactly: ∫_C B·ds = μ₀ × 20 A ≈ 2.5 × 10⁻⁵ T·m. Not stateable: B at any particular point of the loop, without symmetry or further information. One integral constraint does not determine a function.

## Summary

Ampère's law, ∫_C B·ds = μ₀I_enc with right-hand-rule signs, constrains the circulation of B around any closed path; with cylindrical, planar, or toroidal symmetry it yields B in one line, as for the wire, the sheet (B = μ₀K/2), and the interior of a conductor. You can now choose Amperian loops, count enclosed current with signs, and distinguish "circulation zero" from "field zero". Forward: Topic 6 applies the law to the two geometries that run the electrical world — the solenoid and the toroid.
