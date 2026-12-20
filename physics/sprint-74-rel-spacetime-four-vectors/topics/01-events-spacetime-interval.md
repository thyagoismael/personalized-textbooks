# Topic 1 — Events and the Spacetime Interval

This sprint reorganises special relativity into geometry. Space and time are not two separate arenas but one four-dimensional arena, **spacetime**, and different inertial observers slice it into "space at an instant" in different ways. What they disagree about — durations, lengths, simultaneity — is the slicing. What they agree about is the geometry, expressed by one invariant quantity: the **spacetime interval**.

## Events and worldlines

An **event** is a point in spacetime: something that happens at a definite place at a definite time. A flash of light at a street corner at noon is an event. A particle detector clicking is an event. An event has four coordinates in any inertial frame,

$$ x^{μ} = (ct, x, y, z) $$

where μ runs over 0, 1, 2, 3. Multiplying time by c gives all four coordinates units of length: one microsecond corresponds to 300 m of ct. Measuring time in metres, at exchange rate c, lets space and time sit in one geometric object.

An object moving through spacetime traces a curve of events, its **worldline**. A particle at rest has a vertical worldline if ct is plotted upward and x horizontally. A particle at constant velocity has a straight worldline tilted from vertical, with slope Δ(ct)/Δx = c/v. A light pulse sits at exactly 45 degrees, because Δx = c Δt. Nothing material can tilt more than 45 degrees from vertical: that would require v > c. The speed limit is a statement about which directions a worldline may point.

Given events A and B, form the differences Δt, Δx, Δy, Δz. Observers in relative motion measure different values for them. What combination is the same for all observers?

## The interval

The **spacetime interval** between two events is defined by

$$ Δs² = c²Δt² − Δx² − Δy² − Δz² $$

Note the minus signs. In ordinary space the squared distance Δx² + Δy² + Δz² is invariant under rotations. In spacetime the invariant combination has one plus sign and three minus signs, and is invariant under Lorentz transformations — the spacetime analogue of rotations. This sign pattern is the **signature**, written (+, −, −, −) throughout this sprint. Some books use the opposite overall sign; the physics is identical, but formulas must not be mixed between conventions.

That Δs² really is invariant can be checked directly. For a boost at speed v along x, with β = v/c and γ = 1/√(1 − β²), the Lorentz transformation gives cΔt′ = γ(cΔt − βΔx) and Δx′ = γ(Δx − βcΔt), while Δy′ = Δy and Δz′ = Δz. Substituting,

$$ c²Δt′² − Δx′² = γ²[(cΔt − βΔx)² − (Δx − βcΔt)²] = γ²(1 − β²)(c²Δt² − Δx²) = c²Δt² − Δx² $$

since γ²(1 − β²) = 1. The cross terms cancel exactly. This is the algebraic heart of relativity: the Lorentz transformation is precisely the transformation that preserves this quadratic form, just as a rotation is precisely the transformation that preserves Δx² + Δy².

## Three kinds of separation

Because of the minus signs, Δs² can be positive, negative, or zero, and each case means something physically distinct.

If Δs² > 0, the separation is **timelike**. The time difference dominates: |Δx| < c|Δt| in every frame, so a signal travelling slower than light can connect the events, and all observers agree on which event happened first. There is a frame in which the two events happen at the same place (Δx′ = 0), and in that frame Δs = cΔt′, so Δs/c is the time measured by a clock present at both events — the **proper time** Δτ between them:

$$ Δτ = Δs / c = √(Δt² − Δx²/c² − Δy²/c² − Δz²/c²) $$

Proper time is what a wristwatch travelling from A to B actually reads. It is invariant, and in any other frame Δt = γΔτ with γ ≥ 1, so the proper time is the *shortest* coordinate time between the events. The moving clock, present at both events, records less elapsed time than the synchronised clocks it passes. That is time dilation, derived in one line from the interval.

If Δs² < 0, the separation is **spacelike**: no signal at or below c can connect the events, and observers disagree about their time order. In the frame where they are simultaneous (Δt′ = 0), √(−Δs²) is their spatial distance, the **proper distance**. If Δs² = 0, the separation is **lightlike** (null): only light connects the events, and every observer measures |Δx| = c|Δt| — the constancy of c restated geometrically.

## Why this is more than bookkeeping

The interval turns relativity from a list of correction factors into a geometry with a conserved quantity. Time dilation, length contraction, and simultaneity are three readings of one equation: set Δx′ = 0 for time dilation, Δt′ = 0 for the simultaneity slice that defines a length. The sign of Δs² settles causal questions — can A influence B? — without choosing a frame. And the pattern generalises: whenever quantities transform as (ct, x, y, z) does, the same quadratic combination is invariant. That observation produces four-vectors, and with them the cleanest route to relativistic energy and momentum.

> **Misconception:** The interval is a kind of distance, so it should behave like one — in particular, the straight worldline between two timelike events should be the shortest path, as a straight line is in space. In spacetime the minus signs reverse this: the inertial (straight) worldline between two timelike events *maximises* the proper time. A traveller who goes out and back along a bent worldline ages less than the twin who stayed inertial, not more. A related error is treating Δs itself as a length in all cases: for spacelike separation Δs² is negative and Δs is imaginary; the meaningful quantity is √(−Δs²), the proper distance. Always work with Δs² and its sign first.

## Worked examples

**Example 1 — A timelike pair and its rest frame.** Two flashes occur Δt = 5.0 μs apart and Δx = 900 m apart (Δy = Δz = 0). Then cΔt = 1500 m and Δs² = 1500² − 900² = 2,250,000 − 810,000 = 1,440,000 m², so Δs = 1200 m and the proper time is Δτ = 1200/c = 4.0 μs. The separation is timelike. A clock present at both flashes moves at v = Δx/Δt = 900/(5.0 × 10⁻⁶) = 1.80 × 10⁸ m/s = 0.60c, so β = 0.60 and γ = 1.25. Check the boost to that clock's frame: cΔt′ = γ(cΔt − βΔx) = 1.25(1500 − 540) = 1200 m, giving Δt′ = 4.0 μs, and Δx′ = γ(Δx − βcΔt) = 1.25(900 − 900) = 0, as required. The interval, 1200 m, is recovered exactly.

**Example 2 — A spacelike pair and simultaneity.** Two flashes occur Δt = 2.0 μs apart and Δx = 900 m apart. Now cΔt = 600 m and Δs² = 600² − 900² = 360,000 − 810,000 = −450,000 m²: spacelike, with proper distance √450,000 ≈ 671 m. No signal can connect them, since that would need speed 900/(2.0 × 10⁻⁶) = 4.50 × 10⁸ m/s = 1.50c. The frame where they are simultaneous moves at β = cΔt/Δx = 600/900 = 0.667, with γ = 1/√(1 − 0.444) = 1.342. In that frame Δx′ = γ(Δx − βcΔt) = 1.342(900 − 400) = 671 m, matching the proper distance, and Δt′ = 0 by construction. A faster frame, β > 0.667, would reverse the time order.

**Example 3 — A lightlike pair.** A laser pulse is emitted at one end of a 3.00 km baseline and detected at the other end 10.0 μs later. Then cΔt = 3.00 × 10⁸ × 10.0 × 10⁻⁶ = 3000 m = Δx, so Δs² = 3000² − 3000² = 0. Every inertial observer, whatever Δt′ and Δx′ they measure, must find Δx′ = cΔt′ for this pair. There is no frame in which emission and detection happen at the same place, and none in which they are simultaneous; the null character is absolute.

## Exercises

1. Two events are separated by Δt = 10 μs and Δx = 1800 m. Compute Δs², classify the separation, and find the proper time or proper distance as appropriate.
2. Two events have Δs² = −(500 m)² and, in the lab, Δx = 1300 m. Find cΔt in the lab. Is the time order of the events absolute?
3. A muon is created 6000 m above the ground and travels downward at 0.99c, decaying on reaching the ground. Compute the proper time between creation and decay, and compare with the lab time. (γ for β = 0.99 is about 7.09.)
4. Show from the interval that a clock moving at speed v through the lab, present at two events separated by lab time Δt, records Δτ = Δt√(1 − β²).
5. Events A and B have Δt = 4.0 μs, Δx = 1500 m. Find the boost β that makes them simultaneous, or state why none exists. Repeat for Δt = 6.0 μs, Δx = 1500 m, finding the boost that makes them co-located.
6. A rod of rest length 2.00 m moves at 0.80c along its length. Its ends are marked simultaneously in the lab. Compute Δs² for the two marking events. Does √(−Δs²) equal the rest length? Explain.

### Solutions

1. cΔt = 3000 m. Δs² = 3000² − 1800² = 9,000,000 − 3,240,000 = 5,760,000 m² > 0, timelike. Δs = 2400 m, proper time Δτ = 2400/c = 8.0 μs.
2. Δs² = c²Δt² − Δx² gives c²Δt² = 1300² − 500² = 1,690,000 − 250,000 = 1,440,000, so cΔt = 1200 m and Δt = 4.0 μs. The separation is spacelike, so the time order is not absolute; a frame with β > cΔt/Δx = 1200/1300 ≈ 0.923 reverses it.
3. Lab time Δt = 6000/(0.99c) = 20.2 μs, and cΔt = 6000/0.99 ≈ 6061 m. Δs² = 6061² − 6000² ≈ 36,730,000 − 36,000,000 = 730,000 m², so Δs ≈ 854 m and Δτ ≈ 2.85 μs. Equivalently Δτ = Δt/γ = 20.2/7.09 ≈ 2.85 μs. The muon's own clock records far less than the lab clocks.
4. The clock is present at both events, so in the lab Δx = vΔt. Then c²Δτ² = Δs² = c²Δt² − v²Δt² = c²Δt²(1 − β²), hence Δτ = Δt√(1 − β²) = Δt/γ.
5. Simultaneity needs β = cΔt/Δx = 1200/1500 = 0.80, which is allowed since the separation is spacelike (Δs² = 1200² − 1500² < 0). For Δt = 6.0 μs, cΔt = 1800 m > Δx, timelike; co-location needs β = Δx/(cΔt) = 1500/1800 = 0.833, γ = 1.81, and Δτ = Δs/c with Δs = √(1800² − 1500²) = √990,000 ≈ 995 m, so Δτ ≈ 3.32 μs.
6. Lab length is L = L₀/γ with γ = 1/√(1 − 0.64) = 1.667, so Δx = 2.00/1.667 = 1.20 m and Δt = 0. Δs² = −1.20² = −1.44 m², √(−Δs²) = 1.20 m. This is not the rest length — the marking events are simultaneous in the lab, not in the rod frame. In the rod frame Δt′ = −γβΔx/c ≠ 0, and Δx′ = γΔx = 2.00 m. The invariant proper distance between these particular events is 1.20 m; the rest length is the spatial separation of a *different* pair of events, simultaneous in the rod frame. Length contraction is about which events you choose.

## Essay prompts

1. "Relativity says everything is relative." Using the interval, argue the opposite: identify what is absolute in special relativity, what is frame-dependent, and why the theory is better named after its invariants than its relativities.
2. Explain how time dilation and length contraction both follow from the single equation Δs² = c²Δt² − Δx² − Δy² − Δz², being careful about which pairs of events each effect compares.
