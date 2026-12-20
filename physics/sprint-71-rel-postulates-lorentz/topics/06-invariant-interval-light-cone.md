# Topic 6 — The Invariant Interval and the Light Cone

Frames disagree about time differences and space differences separately, but they agree on one combination of the two. That combination, the **invariant interval**, is the closest analogue in relativity to ordinary distance in geometry: just as rotated coordinate axes assign different x and y to a point but the same distance from the origin, boosted frames assign different Δt and Δx to a pair of events but the same interval. This topic defines the interval, classifies event pairs by its sign, and draws the light cone that organizes causality.

## Definition and invariance

For two events separated by Δt, Δx, Δy, Δz in some inertial frame, define

$$ Δs² = c²Δt² − Δx² − Δy² − Δz² $$

Some texts use the opposite sign convention; what matters is consistency within a calculation. Substituting the Lorentz transformation shows Δs² has the same value in every inertial frame. The time part enters with the opposite sign to the space parts, which is why spacetime geometry differs from Euclidean geometry: the "distance" can be positive, negative, or zero for distinct events.

The check for a boost along x is short. With Δx′ = γ(Δx − vΔt) and cΔt′ = γ(cΔt − βΔx), compute c²Δt′² − Δx′² = γ²[(cΔt − βΔx)² − (Δx − βcΔt)²] = γ²(1 − β²)(c²Δt² − Δx²) = c²Δt² − Δx², since γ²(1 − β²) = 1. Transverse separations are unchanged, completing the proof. The Lorentz transformation is precisely the set of linear transformations preserving this quadratic form, just as rotations preserve x² + y² + z².

## Timelike, lightlike, spacelike

The sign of Δs² classifies the separation. If Δs² > 0, the separation is **timelike**: |Δx| < c|Δt| in every frame, a signal slower than c can connect the events, their time order is frame-independent, and there exists a frame in which they occur at the same place. In that frame Δs² = c²Δτ², where Δτ is the proper time between them, so for timelike separations

$$ Δτ = √(Δs²) / c = √(Δt² − Δx²/c² − Δy²/c² − Δz²/c²) $$

Proper time is thus an invariant computed from any frame's coordinates. If Δs² = 0, the separation is **lightlike** (or null): only light connects the events, and Δτ = 0. If Δs² < 0, the separation is **spacelike**: no signal at or below c connects the events, their time order can differ between frames, and there exists a frame in which they are simultaneous. In that frame Δs² = −L₀², where L₀ is the separation in the simultaneity frame, the proper distance.

These are not labels of convenience. They are frame-independent facts about a pair of events, the objective content that remains when coordinate descriptions differ. Two observers may argue about which of two spacelike events came first; they cannot argue about whether the events are spacelike, timelike, or lightlike.

## The light cone

Fix one event, here and now. The events lightlike-separated from it form its **light cone**: in a diagram with ct vertical and x horizontal, two lines at 45° through the event (a cone in three space dimensions). Events inside the future cone are timelike-separated and reachable by signals at or below c; events on the cone are reachable by light exactly; events outside the cone are spacelike-separated and can neither influence nor be influenced by the chosen event. The past cone contains the events that could have influenced it. Everything else is "elsewhere": real events, but causally disconnected from here and now.

A concrete picture helps. At the chosen event, a flash is emitted. One second later, in any frame, the flash forms a sphere of radius one light-second around the emission point in that frame's coordinates, while material objects emitted at the same event lie strictly inside that sphere. Two seconds later the sphere has radius two light-seconds, and so on. The future light cone is the history of that expanding sphere, and the interior is the set of events any slower signal could reach. Different frames draw the sphere centred at different spatial positions at a given coordinate time, because the emission point moves relative to some frames, yet every frame agrees on which events lie on, inside, or outside the cone. That agreement is the geometric content of causality.

The cone structure is the same in every frame — light rays are at 45° in all inertial coordinates when ct and x use the same scale — even though different frames slice the cone with different simultaneity lines. Causality is therefore geometric: a worldline of any material object must everywhere stay inside the local light cone, its tangent more vertical than 45° in such a diagram, which is the statement that its speed is below c.

## Proper time along a path

For a clock moving arbitrarily, proper time accumulates along its worldline. Between nearby events on the path, dτ = √(dt² − dx²/c² − dy²/c² − dz²/c²) = dt√(1 − u²/c²), where u is the clock's instantaneous speed in the chosen frame. Integrating,

$$ Δτ = ∫ √(1 − u(t)²/c²) dt $$

with the integral taken over coordinate time in any one inertial frame. The result is frame-independent. A clock that moves fast accumulates less proper time between two meetings than one that stays inertial, because the integrand is smaller. This integral, not any paradox, is the complete explanation of differential aging: proper time is path-dependent, and the inertial path between two timelike-separated events maximizes it, opposite to Euclidean geometry where the straight path minimizes distance. The minus sign in the interval is responsible for the reversal.

The formula also handles acceleration without new postulates, under the **clock hypothesis**: an accelerating clock's rate at each instant depends only on its instantaneous speed, not on its acceleration. Experiments with muons in storage rings, undergoing enormous centripetal acceleration, confirm this to high precision.

> **Misconception:** The interval is just a mathematical trick with no physical meaning. In fact its square root, divided by c, is the time a clock travelling between the events actually records, and its sign decides whether cause and effect can be connected at all. A second misconception is that spacelike-separated events are somehow unreal or simultaneous in an absolute sense. They are perfectly real events; different frames merely order them differently, and no signal passes between them, so no contradiction arises.

## Worked examples

**Example 1 — Classifying separations.** Use light-seconds for distance, so c = 1. Pair A: Δt = 10 s, Δx = 6 light-seconds. Δs² = 100 − 36 = 64 (light-seconds)², timelike; Δτ = 8.0 s. A clock travelling at 0.60c between the events records 8.0 s while the laboratory assigns 10 s, matching γ = 1.25. Pair B: Δt = 3 s, Δx = 5 light-seconds. Δs² = 9 − 25 = −16, spacelike; proper distance is 4.0 light-seconds, and some frame sees the events simultaneous, 4.0 light-seconds apart. Pair C: Δt = 5 s, Δx = 5 light-seconds. Δs² = 0, lightlike; only a light pulse connects them.

**Example 2 — Finding the simultaneity frame.** For pair B above, find the frame velocity v in which the events are simultaneous. Setting Δt′ = γ(Δt − vΔx/c²) = 0 gives v = c²Δt/Δx = c × (3/5) = 0.60c. In that frame Δx′ = γ(Δx − vΔt) with γ = 1.25: Δx′ = 1.25(5 − 0.60 × 3) = 1.25 × 3.2 = 4.0 light-seconds, the proper distance found from the interval. The interval method and the transformation method agree, as they must.

**Example 3 — Proper time on a two-leg journey.** A traveller goes out at 0.80c for 5.0 years of laboratory time, covering 4.0 light-years, then returns at 0.80c for another 5.0 laboratory years. On each leg the integrand √(1 − 0.64) = 0.60, so proper time per leg is 0.60 × 5.0 = 3.0 years, totalling 6.0 years. The stay-at-home clock, with u = 0, accumulates the full 10 years. The integral makes the asymmetry explicit: the traveller's path has u ≠ 0 throughout, so less proper time elapses along it.

## Exercises

1. Events have Δt = 5.0 s and Δx = 4.0 light-seconds (Δy = Δz = 0). Compute Δs², classify the separation, and find Δτ or the proper distance as appropriate.
2. Events have Δt = 2.0 s, Δx = 3.0 light-seconds, Δy = 4.0 light-seconds. Compute Δs² and classify. Could a signal connect them?
3. A clock moves at constant 0.60c for 10 years of laboratory time. How much proper time does it accumulate? How far does it travel in laboratory coordinates?
4. For spacelike events with Δt = 1.0 s and Δx = 2.0 light-seconds, find the frame speed in which they are simultaneous, and their separation in that frame.
5. A particle travels 10 m in the laboratory at 0.99c (γ = 7.09). Find the laboratory travel time and the proper time elapsed on the particle.
6. Two events are timelike with Δτ = 6.0 s. In a frame where Δt = 10 s, what is |Δx| in light-seconds? What is the speed of a clock travelling between them in that frame?

### Solutions

1. Δs² = 25 − 16 = 9, positive, so timelike. Δτ = √9 = 3.0 s. A clock at 0.80c connects them, recording 3.0 s against the laboratory's 5.0 s.
2. Δs² = 4 − 9 − 16 = −21, spacelike. The spatial distance is 5.0 light-seconds while light covers only 2.0 light-seconds in the time available, so no signal at or below c connects them.
3. Δτ = 10 × √(1 − 0.36) = 10 × 0.80 = 8.0 years. Laboratory distance = 0.60c × 10 years = 6.0 light-years.
4. v = c²Δt/Δx = c × (1.0/2.0) = 0.50c. Proper distance = √(Δx² − c²Δt²) = √(4 − 1) = √3 = 1.73 light-seconds. Check: γ = 1.155, Δx′ = 1.155(2.0 − 0.50 × 1.0) = 1.155 × 1.5 = 1.73 light-seconds.
5. Laboratory time = 10/(0.99 × 3.00 × 10⁸) = 3.37 × 10⁻⁸ s = 33.7 ns. Proper time = 33.7/7.09 = 4.75 ns. The particle ages less than 5 ns on a trip the laboratory times at nearly 34 ns.
6. c²Δτ² = c²Δt² − Δx² gives Δx² = 100 − 36 = 64, so |Δx| = 8.0 light-seconds. The connecting clock's speed is 8.0/10 = 0.80c, and indeed γ = 10/6.0 = 1.667 at 0.80c, consistent.

## Essay prompts

1. Define the invariant interval, prove its invariance under a boost along x, and explain the physical meaning of timelike, lightlike, and spacelike separation. Why is the sign of the interval an absolute fact while Δt and Δx separately are not?
2. Proper time is path-dependent and the inertial path maximizes it between two events. Explain this with the integral formula, contrast it with Euclidean distance, and use it to resolve the twin scenario without invoking any paradox.
