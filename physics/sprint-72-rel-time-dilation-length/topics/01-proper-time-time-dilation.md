# Topic 1 — Proper Time and Time Dilation

A clock does not measure "time in general." It measures the time between events that happen at the clock itself: its own ticks, which occur at one place in the clock's rest frame. Special relativity begins when we take that sentence seriously. Two identical clocks in relative motion each tick at their normal rate as judged by an observer riding with them, yet each observer, comparing the other's clock against a row of synchronized clocks at rest in their own frame, finds the moving clock ticking slowly. This is **time dilation**, and it is not an illusion, a mechanical defect, or an effect of signal delay. It is what remains after signal delay has been carefully subtracted.

Throughout this sprint, c = 3.00 × 10⁸ m/s, β = v/c is speed as a fraction of light speed, and γ (gamma) is the Lorentz factor defined below. The previous sprint derived the Lorentz transformation from Einstein's two postulates; here we extract its most famous consequences and learn to compute with them.

## The light clock

The cleanest derivation uses an idealized clock: two mirrors facing each other, separated by a distance L, with a light pulse bouncing between them. Each round trip is one tick. In the clock's rest frame the pulse travels straight up and down, a distance 2L at speed c, so the period is Δτ = 2L/c. The symbol τ (tau) is reserved for **proper time**: the time between two events measured in the frame where they occur at the same place.

Now watch the same clock move sideways at speed v, with the mirror separation perpendicular to the motion. Lengths perpendicular to motion are unchanged (Topic 2 justifies this), so the mirrors are still L apart. But during half a tick the clock advances horizontally, so the light pulse follows a diagonal path, longer than L. The pulse still travels at c — that is the second postulate — so the diagonal trip takes longer than the vertical one. In half a period Δt/2, the light travels cΔt/2 along the hypotenuse, the clock moves vΔt/2 horizontally, and the vertical side is L. Pythagoras gives:

$$ (cΔt/2)² = L² + (vΔt/2)² $$

Solving for Δt and using Δτ = 2L/c:

$$ Δt = Δτ / √(1 − v²/c²) = γΔτ, \qquad γ = 1/√(1 − β²) $$

The moving clock's ticks are separated by Δt in the observer's frame, which is longer than the proper period Δτ. The moving clock runs slow by the factor γ, as measured in that frame. Note what the derivation used: only the constancy of c, Pythagoras, and unchanged transverse length. Nothing about the clock's mechanism. That is the point — any clock, atomic, mechanical, biological, must dilate by the same factor, because if two co-moving clocks of different construction disagreed, their disagreement would reveal absolute motion and violate the first postulate. Time dilation is a property of time intervals between events, not of clockwork.

## Proper time and coordinate time

Two kinds of time interval must be kept apart. **Proper time** Δτ is measured by a single clock present at both events; the events happen at the same place in that clock's frame. **Coordinate time** Δt is measured in a frame where the events happen at different places, so it requires two synchronized clocks, one at each location, and a subtraction of their readings. The relation Δt = γΔτ holds when Δτ is the proper time and Δt is the coordinate time in a frame moving at v relative to the clock. Because γ ≥ 1 always, the proper time between two events is the shortest time any inertial frame assigns to them. Every other frame, needing two clocks, gets a longer interval.

This gives a reliable recipe. First ask: is there a clock present at both events? If yes, its reading is Δτ. Then any frame in which that clock moves at speed v measures Δt = γΔτ. Most beginner errors come from applying γ in the wrong direction, which is almost always a failure to identify which interval is proper. The formula is not "moving clocks run slow, so multiply"; it is "the single-clock interval is the short one."

## How big is γ?

γ depends only on β, and it hugs 1 until speeds become a substantial fraction of c:

| β | 0.01 | 0.10 | 0.50 | 0.60 | 0.80 | 0.90 | 0.99 |
|---|---|---|---|---|---|---|---|
| γ | 1.0001 | 1.005 | 1.155 | 1.250 | 1.667 | 2.294 | 7.089 |

For small β, the binomial expansion gives γ ≈ 1 + β²/2, so the fractional slowing is about β²/2. A jet aircraft at 250 m/s has β ≈ 8.3 × 10⁻⁷, so γ − 1 ≈ 3.5 × 10⁻¹³; over a ten-hour flight the accumulated dilation is about 1.25 × 10⁻⁸ s, roughly 12 nanoseconds. Small, but modern atomic clocks resolve far less, and such effects have been measured directly with clocks flown around the world. A satellite in low orbit at 7.66 km/s has γ − 1 ≈ 3.3 × 10⁻¹⁰, accumulating about 28 microseconds per day from motion alone — large enough that satellite navigation must correct for it (Topic 6 and the appendix return to this). At the other extreme, γ grows without bound as β approaches 1: γ = 2 at β = 0.866, γ = 10 at β = 0.995, and no finite γ corresponds to β = 1. A massive clock cannot reach light speed; the formula already hints at the energy barrier treated in the next sprint.

## What "runs slow" means operationally

Imagine a spaceship passing Earth at 0.6c, so γ = 1.25. Earth observers have synchronized clocks along the ship's path. As the ship passes the first clock, both it and the ship's clock read zero. When the ship passes a second Earth clock, that clock reads 10 years; the ship's clock, photographed at that instant, reads 8 years. Nobody's clock malfunctioned, and the comparison is local at each end — photographs of two clock faces side by side. Earth concludes the ship clock ticked slowly. The ship's crew, performing the mirror-image experiment with their own row of synchronized clocks, conclude that Earth clocks tick slowly. Both conclusions are correct, because the two experiments compare different pairs of events, using different notions of simultaneity. Topic 3 untangles this reciprocity; Topic 5 shows what happens when the ship turns around and the two clocks meet again.

> **Misconception:** Time dilation is just the Doppler effect, or an artifact of light taking time to reach the observer. It is neither. The Doppler shift depends on whether the source approaches or recedes and vanishes for transverse motion; time dilation depends only on speed and persists at closest approach. And the operational definition above uses local clock comparisons — photographs taken where the clocks meet — so no signal travel time enters at all. A related error is to say the moving clock "really" runs slow in some absolute sense. There is no such sense: each inertial frame's measurement is equally valid, and only when clocks separate and reunite (Topic 5) is there a frame-independent fact about which accumulated less time.

## Worked examples

**Example 1 — A light clock's period.** A light clock has mirror separation L = 1.5 m. Its proper period is Δτ = 2L/c = 3.0/(3.00 × 10⁸) = 1.0 × 10⁻⁸ s = 10 ns. Moving at 0.8c (γ = 1.667), an observer it passes measures a period Δt = 1.667 × 10 ns ≈ 16.7 ns. In that time the clock advances vΔt = 0.8c × 16.7 ns ≈ 4.0 m, and the light travels cΔt ≈ 5.0 m along its zigzag — consistent with the 3-4-5 triangle hidden in the derivation (vertical 3.0 m over the full period, horizontal 4.0 m, path 5.0 m).

**Example 2 — The 0.6c voyage.** A ship travels at 0.6c to a star 3 light-years away (Earth frame). Earth measures the trip duration Δt = 3/0.6 = 5 years. The ship's clock is present at departure and arrival, so it measures proper time Δτ = Δt/γ = 5/1.25 = 4 years. The crew ages 4 years during a trip Earth clocks say took 5. Equivalently, in the ship frame the distance is contracted (Topic 2) to 3/1.25 = 2.4 light-years, covered at 0.6c in 4 years — the same answer by the other route.

**Example 3 — Speed for a given dilation.** How fast must a clock move for γ = 2, so it ticks at half rate? From γ = 1/√(1 − β²), β = √(1 − 1/γ²) = √(1 − 1/4) = √0.75 ≈ 0.866. So 0.866c. For γ = 10, β = √(1 − 0.01) ≈ 0.995. Notice the diminishing returns: doubling γ from 5 to 10 requires β to climb from 0.980 to 0.995, and each further doubling squeezes β ever closer to 1 without reaching it.

## Exercises

1. Compute γ for β = 0.2, 0.4, and 0.95.
2. A clock moves at 0.8c past a row of synchronized clocks. Between two encounters the stationary clocks advance 15 years. How much does the moving clock advance? What if instead the moving clock advances 15 years — how much do the stationary clocks advance between the same encounters?
3. An unstable particle at rest lives 2.2 μs on average. Moving at 0.99c through a laboratory, what is its mean lifetime in the laboratory frame, and how far does it travel on average before decaying?
4. Using γ ≈ 1 + β²/2, estimate the fractional slowing of a clock on a train at 300 km/h, and the accumulated difference over one year of continuous travel.
5. A ship's clock and Earth's clocks are compared as in the text, but the ship moves at 0.5c and Earth's clocks advance 20 years between encounters. Find the ship clock's advance, and the distance between the two Earth clocks.
6. Show that γ ≥ 1 for all β < 1, and find the speed at which a moving clock ticks at 99 percent of the stationary rate (γ = 1/0.99).

### Solutions

1. β = 0.2: γ = 1/√(1 − 0.04) = 1/√0.96 ≈ 1.021. β = 0.4: γ = 1/√0.84 ≈ 1.091. β = 0.95: γ = 1/√(1 − 0.9025) = 1/√0.0975 ≈ 3.20.
2. The moving clock measures proper time: Δτ = 15/1.667 = 9.0 years. In the second case the stationary clocks measure coordinate time Δt = γΔτ = 1.667 × 15 = 25 years. The proper interval is always the shorter one.
3. γ(0.99) ≈ 7.09, so the laboratory lifetime is 7.09 × 2.2 μs ≈ 15.6 μs. Mean travel distance ≈ 0.99c × 15.6 μs ≈ 4.6 km. (This is the muon of Topic 4.)
4. 300 km/h = 83.3 m/s, β = 2.78 × 10⁻⁷, γ − 1 ≈ β²/2 ≈ 3.9 × 10⁻¹⁴. Over one year (3.16 × 10⁷ s) the difference is about 1.2 × 10⁻⁶ s, roughly a microsecond.
5. γ(0.5) ≈ 1.155, so the ship clock advances 20/1.155 ≈ 17.3 years. The Earth clocks are separated by vΔt = 0.5c × 20 years = 10 light-years.
6. β² < 1 makes √(1 − β²) < 1, so its reciprocal exceeds 1. For γ = 1.0101, β = √(1 − 1/γ²) = √(1 − 0.9801) = √0.0199 ≈ 0.141. Even a 1 percent dilation needs 0.14c, about 42,000 km/s.

## Essay prompts

1. The light-clock derivation assumes transverse lengths are unchanged and that c is the same in both frames. Explain why the result must then apply to every kind of clock, including biological aging, and what would go wrong with the first postulate if it did not.
2. "The moving clock runs slow" is incomplete as a statement. Explain what operational procedure gives it meaning, why the reciprocal statement is also true, and why this is not a contradiction.
