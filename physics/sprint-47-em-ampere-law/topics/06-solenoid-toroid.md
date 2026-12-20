# Topic 6 — Solenoid and Toroid Fields

A solenoid is wire wound in a helix around a cylinder: the relay coil that clicks, the valve that opens, the electromagnet that lifts scrap, the focusing coil in old televisions. A toroid is the same winding bent into a doughnut: the inductor core in power supplies, the confinement geometry of fusion reactors. Both are Ampère's law with the symmetry doing the work, and both teach the same lesson — ampere-turns per metre is the currency that buys magnetic field.

## The ideal solenoid

An **ideal solenoid** is long compared with its radius, wound tightly with n turns per unit length (n = N/L, turns per metre), carrying current I. Approximate the winding as a cylindrical current sheet. Symmetry and Ampère's law then give the standard result: inside, the field is uniform and parallel to the axis,

$$ B_inside = μ₀ n I $$

and outside, B ≈ 0. The derivation uses a rectangular Amperian loop with one long side inside the solenoid parallel to the axis and the other outside: circulation is B × (side length) from the inside segment alone (outside field negligible, end segments perpendicular to B), enclosed current is n × (side length) × I, and the side length cancels, leaving B = μ₀nI. The product nI is ampere-turns per metre; doubling turns per metre or current doubles B. Note that B inside does not depend on the solenoid's radius or length (in the ideal limit) — only on n and I. A fat solenoid and a thin one with the same nI have the same interior field; the fat one stores more energy and needs more wire, which is where radius re-enters the engineering.

Direction: curl fingers in the winding current direction, thumb along interior B. The end the thumb points out of behaves as a north pole.

## Finite solenoids: ends and fringing

Real solenoids have ends. On the axis at the centre of a finite solenoid, B is slightly below μ₀nI, by a factor depending on length-to-radius ratio; for length ten times the radius the deficit is about half a percent, negligible for most work. At the end face on the axis, B is approximately half the central value — a clean result worth remembering: half the winding is missing beyond the end, and the field knows it. Outside near the ends, field lines fringe out and return around the outside, like a bar magnet's. Far away, the whole solenoid is a dipole of moment μ = NIA. A short, fat coil (length comparable to radius) is not well described by μ₀nI anywhere except roughly at its centre; use the loop formula summed, or accept an estimate and say so.

> **Misconception:** "B = μ₀nI holds at every point inside any coil." It is the long-solenoid limit. Near the ends the field drops toward half value and acquires radial components; in a short coil it varies substantially from centre to end. If your relay armature sits at the end of the coil — it usually does — the force available is set by the end field and its gradient, not by the centre value in the catalogue formula.

## The toroid

Wind N turns around a torus (doughnut) of mean radius r. By symmetry **B** circles inside the torus, tangent to circles around the central axis, with magnitude depending only on distance r from that axis. A circular Amperian loop of radius r inside the winding encloses current N × I (each turn threads the loop once), so

$$ B(r) = μ₀ N I/(2π r)  inside the winding;  B = 0 in the central hole and outside (ideal) $$

The field is not uniform across the toroid's cross-section: it is stronger at the inner radius, weaker at the outer, varying as 1/r. For a slim toroid (cross-section small compared with mean radius) the variation is a few percent and B ≈ μ₀NI/(2πr_mean) = μ₀nI with n = N/(2πr_mean) recovers the solenoid formula, as it should — a toroid is a solenoid bent into a circle with its ends joined, which is why the external field vanishes: there are no ends to fringe from. That confinement is the toroid's engineering virtue: an inductor on a toroidal core keeps its field to itself, minimising interference with neighbours, at the price of harder winding.

The idealisations to state: turns tightly and uniformly wound, so the winding approximates a current sheet; real toroids leak a little field because the winding advances helically, equivalent to one extra loop around the central axis. Precision work accounts for it; estimates ignore it.

> **Misconception:** "A toroid's field is uniform because Ampère's law gave a clean formula." The formula contains r. Across a toroid with inner radius 8 cm and outer radius 12 cm, B varies by a factor 12/8 = 1.5 from inner to outer edge. Clean formula, non-uniform field — check which radius your problem means before substituting.

## Ampere-turns as a budget

Both devices run on the same budget: B is bought with ampere-turns per metre of magnetic path. Air-core fields are expensive: B = 1 T in air needs nI = B/μ₀ ≈ 8.0 × 10⁵ ampere-turns per metre — for example 8000 turns per metre at 100 A, with resistive heating to match, which is why strong steady fields use either superconducting windings (no resistance) or iron cores that multiply the field for the same ampere-turns (Topic 8). A bench solenoid at n = 1000/m, I = 2 A gives B = 4π × 10⁻⁷ × 2000 ≈ 2.5 mT, fifty times Earth's field and entirely ordinary. Knowing μ₀nI lets you sanity-check any electromagnet claim in seconds: ask for n and I, multiply, compare.

## Worked checks

**Check 1 — bench solenoid.** n = 1000 turns/m, I = 2.0 A: B = 4π × 10⁻⁷ × 1000 × 2.0 ≈ 2.5 × 10⁻³ T = 2.5 mT inside, near zero outside (away from ends). At the end face on axis: about 1.3 mT. Units: (T·m/A)(1/m)(A) = T.

**Check 2 — stronger coil.** n = 5000/m, I = 3.0 A: B = 4π × 10⁻⁷ × 15,000 ≈ 1.9 × 10⁻² T = 19 mT. Still nowhere near 1 T; air-core tesla fields are serious machines, not bench coils. Magnitude discipline prevents a lot of fantasy engineering.

**Check 3 — toroid.** N = 500 turns, I = 2.0 A, mean radius 0.10 m: B = μ₀NI/(2πr) = 4π × 10⁻⁷ × 1000/(2π × 0.10) = 2.0 × 10⁻³ T = 2.0 mT at the mean radius. At inner radius 0.080 m: 2.5 mT. At outer radius 0.12 m: 1.7 mT. Same ampere-turns, 1/r spread, exactly as the formula warns.

## Calculation exercises

1. A solenoid has n = 2000 turns/m and carries I = 1.5 A. Find B inside (ideal) and estimate B at the end face on the axis.
2. A solenoid of length 0.20 m has N = 400 turns and carries 3.0 A. Find n and B inside.
3. What nI product is needed for B = 0.10 T in an air-core solenoid? If n = 10,000 turns/m, what current is required?
4. A toroid N = 800 turns, I = 1.0 A, inner radius 0.060 m, outer radius 0.10 m. Find B at the inner edge, outer edge, and mean radius.
5. A toroid mean radius 0.050 m, N = 300, must produce B = 5.0 mT at the mean radius. Find the required current.
6. Two solenoids have the same n and I; one has twice the radius of the other. Compare interior B, dipole moment (same length), and wire length per turn. Which stores more magnetic energy, qualitatively?
7. A solenoid n = 1500/m, I = 2.0 A, radius 0.020 m, length 0.30 m. Find B inside and its dipole moment μ = NIA. Estimate B on the axis 0.30 m from the centre using the dipole formula, and state whether the dipole approximation is justified.
8. An air-core solenoid must reach 1.0 T. A vendor offers n = 20,000 turns/m wound with wire rated 10 A. Is the claim credible? Compute the maximum B and the shortfall factor.

## Essay prompts

1. Why does bending a solenoid into a toroid eliminate the external field, and what practical price is paid for that confinement in manufacturing and in adding a second winding?
2. "Ampere-turns per metre" is a budget. Explain, using B = μ₀nI and resistive heating, why strong steady magnets are either superconducting or iron-cored, and why pulsed magnets can briefly exceed steady limits.
3. A relay coil's armature sits at the coil's end. Using the half-field-at-the-end result and field gradient, explain why the armature is pulled in, why it holds much more firmly once the gap closes, and why relay datasheets specify pull-in and drop-out currents separately.

## Solutions

1. B = μ₀nI = 4π × 10⁻⁷ × 2000 × 1.5 ≈ 3.8 × 10⁻³ T = 3.8 mT. End face: about half, 1.9 mT.
2. n = 400/0.20 = 2000/m. B = 4π × 10⁻⁷ × 2000 × 3.0 ≈ 7.5 × 10⁻³ T = 7.5 mT.
3. nI = B/μ₀ = 0.10/(4π × 10⁻⁷) ≈ 8.0 × 10⁴ ampere-turns/m. At n = 10,000/m, I ≈ 8.0 A.
4. B(r) = μ₀NI/(2πr) = 2.0 × 10⁻⁷ × 800/r. Inner r = 0.060: B ≈ 2.7 mT. Outer r = 0.10: B = 1.6 mT. Mean r = 0.080: B = 2.0 mT.
5. I = B × 2πr/(μ₀N) = 0.0050 × 2π × 0.050/(4π × 10⁻⁷ × 300) = 0.00157/(3.77 × 10⁻⁴) ≈ 4.2 A.
6. Interior B = μ₀nI is the same. Dipole moment μ = NIA scales with area: the fatter solenoid has four times the area, so four times μ. Wire per turn scales with circumference: twice as much wire, hence roughly twice the resistance for the same wire gauge and turns. Energy stored scales with field energy density (same B) times volume (four times), so the fatter solenoid stores about four times the energy — and costs more copper and more power to run.
7. B = 4π × 10⁻⁷ × 1500 × 2.0 ≈ 3.8 mT. N = nL = 450 turns; A = π(0.020)² ≈ 1.26 × 10⁻³ m²; μ = 450 × 2.0 × 1.26 × 10⁻³ ≈ 1.13 A·m². Dipole estimate at x = 0.30 m: B ≈ 10⁻⁷ × 2 × 1.13/(0.30)³ ≈ 8.4 × 10⁻⁶ T = 8.4 μT. Distance equals solenoid length, so the dipole approximation is rough — order-of-magnitude only; a better estimate sums loops or uses the finite-solenoid axis formula.
8. Maximum nI = 20,000 × 10 = 2.0 × 10⁵ ampere-turns/m, giving B = μ₀ × 2.0 × 10⁵ ≈ 0.25 T. The 1.0 T claim needs four times the ampere-turns per metre; not credible with that wire at its rating. (Iron core or superconductors would change the conversation — Topic 8.)

## Summary

The ideal solenoid gives uniform B = μ₀nI inside and near-zero outside, halving at the end face; the toroid gives B = μ₀NI/(2πr) confined inside its winding, varying as 1/r across the cross-section. Both run on ampere-turns per metre, and air-core tesla fields demand of order 8 × 10⁵ ampere-turns per metre. You can now compute coil and toroid fields, apply end and 1/r corrections, and audit electromagnet claims. Forward: Topic 7 defines magnetic flux and Gauss's law for magnetism — why field lines never end, and the quantity Faraday's law will put to work.
