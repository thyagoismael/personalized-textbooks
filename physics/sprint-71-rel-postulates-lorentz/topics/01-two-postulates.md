# Topic 1 — The Two Postulates and Inertial Frames

A passenger walks toward the front of a train at 2 m/s while the train moves at 30 m/s relative to the platform. Everyone agrees, to excellent accuracy, that the passenger moves at 32 m/s relative to the platform. Now replace the passenger with a pulse of light sent toward the front of the train. Newtonian intuition says the platform observer should measure its speed as c + 30 m/s, where c is the speed of light in vacuum. Special relativity says the platform observer measures exactly c, the same value measured on the train. That single refusal of velocities simply to add forces a rebuilding of the concepts of time, distance, and simultaneity. This sprint derives that rebuilding from two postulates.

## Events, frames, and inertial motion

The basic object of relativity is an **event**: something that happens at a definite place at a definite time, such as a flash being emitted, a clock ticking, or two particles colliding. A **reference frame** is a system for assigning coordinates to events: three spatial coordinates and one time coordinate, measured with rulers and clocks at rest in that frame. It is essential to picture the clocks as spread throughout space, one near each event of interest, all synchronized within that frame. An observer in relativity is therefore not mainly a person watching from one point and receiving delayed signals; an observer is a whole lattice of rulers and clocks that records events locally. Signals arriving at one eye are a separate matter of appearance, corrected for travel time before coordinates are assigned.

An **inertial frame** is one in which a free particle, subject to no net force, moves with constant velocity: equal distances in equal times along a straight line. A laboratory on the surface of a rotating planet is only approximately inertial, because rotation and gravity produce small accelerations, but for many experiments the approximation is superb. A frame moving at constant velocity relative to an inertial frame is also inertial. A frame that accelerates or rotates is not, and the simple form of the laws must be modified or fictitious forces introduced.

We use the standard configuration throughout this sprint. Frame S has coordinates (t, x, y, z). Frame S′ moves at speed v along the +x direction of S, with axes parallel to those of S, and the origins coincide at t = t′ = 0. The speed parameter is written as a fraction of c:

$$ β = v / c $$

and the factor that will recur constantly is

$$ γ = 1 / √(1 − β²) $$

For v = 0, γ = 1. For v = 0.6c, β² = 0.36, so γ = 1/√0.64 = 1.25. For v = 0.8c, γ = 1/√0.36 = 1.667. As v approaches c, γ grows without bound. No material object reaches v = c, so β remains strictly below 1 for frames carried by clocks and rulers.

## The first postulate: the relativity principle

Einstein's first postulate states that **the laws of physics take the same form in every inertial frame**. Mechanics already had this property under Galilean transformations: a sealed laboratory moving uniformly cannot reveal its velocity through falling balls or colliding carts. The radical step was to extend the principle to all physics, including electromagnetism and optics. There is no preferred inertial frame, no absolute rest, and no experiment performed entirely inside a uniformly moving laboratory that detects that uniform motion.

This does not say that every measurement gives the same number in every frame. Two frames assign different coordinates to the same event and may disagree about durations and lengths. It says the *laws* connecting measurements have the same form. If a law holds in S, its primed version holds in S′. Any quantity that all frames agree on is called an **invariant**, and invariants will become central later in this sprint.

## The second postulate: the invariant speed of light

The second postulate states that **light in vacuum travels at speed c in every inertial frame, independent of the motion of the source**. The exact defined value is c = 299,792,458 m/s; in this sprint we usually use c = 3.00 × 10⁸ m/s, which is accurate to better than 0.1 percent. A flash emitted at the common origin spreads as a sphere x² + y² + z² = c²t² in S and also as a sphere x′² + y′² + z′² = c²t′² in S′. Both descriptions are correct in their own coordinates. The transformation between frames must therefore preserve the light sphere, and that requirement, together with linearity and symmetry, leads to the Lorentz transformations of Topic 2.

The postulate is about vacuum. Light in glass travels at c/n, and the material defines a rest frame for itself, though not for the laws of physics. Vacuum provides no medium and no preferred frame.

## Why Galilean transformations fail

Galilean transformations between S and S′ are x′ = x − vt, y′ = y, z′ = z, and t′ = t. They embody absolute time: every frame slices events into the same instants. Differentiating gives the familiar velocity rule u′ = u − v. If u = c, then u′ = c − v, contradicting the second postulate unless v = 0. Something must give. Einstein kept both postulates and surrendered absolute time. The resulting theory still contains Newtonian mechanics as an excellent approximation when all speeds are much smaller than c, which is why everyday experience never noticed the difference: at v = 30 m/s, β = 10⁻⁷ and γ − 1 ≈ 5 × 10⁻¹⁵, far below ordinary measurement.

Historically, the Michelson–Morley experiment of 1887 found no ether-wind fringe shift: with 11 m arms, 550 nm light, and an assumed 30 km/s wind, about 0.4 fringe was expected and none was seen. Modern experiments test Lorentz invariance far more precisely. The postulates summarize measurement, not philosophical preference.

## What the postulates do and do not claim

Special relativity is the theory of flat spacetime: gravity is neglected or weak enough for a global inertial frame. Within its domain it applies to mechanics, electromagnetism, and particle physics, and imposes a causal speed limit: nothing carrying information travels faster than c. Patterns such as a moving shadow can exceed c without carrying information; that violates nothing.

Coordinate measurements must not be confused with visual appearance: a photograph of a fast rod records light that left different parts at different times, so it is not a direct picture of length in any frame. Coordinates come first, from synchronized clocks; appearance is computed afterwards.

> **Misconception:** "Everything is relative, so any observer's opinion is as good as any other and nothing is absolute." Special relativity says almost the opposite. Coordinates of an event are frame-dependent, but the laws, the speed c, the causal order of events that can influence each other, and quantities such as the invariant interval are absolute. The theory replaces absolute space and absolute time with absolute spacetime structure. A related error is to say that a moving observer "sees" time slow down because signals take time to arrive. Signal delay is real but separate; after correcting for it, using local synchronized clocks, the frame-dependent effects remain.

## Worked examples

**Example 1 — Size of γ at everyday and relativistic speeds.** A jet aircraft moves at 250 m/s. Then β = 250/(3.00 × 10⁸) = 8.33 × 10⁻⁷. For small β, γ ≈ 1 + β²/2 = 1 + 3.47 × 10⁻¹³. Relativistic corrections are utterly negligible for navigation by Newtonian mechanics, though precise clocks can still register accumulated effects. Contrast a particle at 0.99c: β² = 0.9801, 1 − β² = 0.0199, √0.0199 = 0.141, and γ = 7.09. The same formula spans both regimes; nothing switches on at a threshold.

**Example 2 — Galilean prediction versus postulate.** A spacecraft moves at 0.50c relative to a station and fires a light pulse forward. Galilean addition predicts 1.50c for the station; backward emission would give −0.50c, meaning light drifting backward at half light speed relative to the station. The second postulate predicts +c forward and −c backward in the station frame, and also +c and −c in the spacecraft frame. In 2.0 s of station time, the forward pulse travels 6.0 × 10⁸ m from the emission event in station coordinates, regardless of the spacecraft's motion after emission.

**Example 3 — Light-travel time and coordinates.** The mean distance from a star to a planet is 1.50 × 10¹¹ m. Light takes Δt = Δx/c = (1.50 × 10¹¹)/(3.00 × 10⁸) = 500 s, about 8.33 minutes, in the frame where that distance is measured. If an event on the star and an event on the planet are assigned the same coordinate time in that frame, a local observer on the planet nevertheless learns about the star event 500 s later. Coordinate simultaneity and arrival of news are different concepts, a distinction Topic 3 develops.

## Exercises

1. Compute β and γ for v = 3.0 × 10⁷ m/s, using c = 3.00 × 10⁸ m/s.
2. A frame moves at 0.80c. Compute γ, and state the speed of a forward light pulse measured in both the laboratory frame and the moving frame.
3. Using the small-β approximation γ ≈ 1 + β²/2, estimate γ − 1 for a satellite moving at 7.8 km/s. Express the result in parts per billion.
4. A light pulse travels 9.0 × 10⁸ m in vacuum in one inertial frame. How long does the trip take in that frame? What distance does it travel in 0.50 s?
5. In Galilean physics, a source moving at 0.20c emits light backward. What velocity does the laboratory assign? What does special relativity assign? By how many metres per second do the predictions differ?
6. An interferometer has arms of length 10 m and uses light of wavelength 500 nm. Estimate the Michelson–Morley fringe shift expected in an ether theory for an ether wind of 30 km/s, using ΔN ≈ 2Lβ²/λ. Comment on detectability.

### Solutions

1. β = (3.0 × 10⁷)/(3.00 × 10⁸) = 0.10. γ = 1/√(1 − 0.01) = 1/√0.99 = 1.005. The correction over Newtonian physics is about half a percent in γ.
2. γ = 1/√(1 − 0.64) = 1/0.60 = 1.667. The pulse speed is c = 3.00 × 10⁸ m/s in both frames; the motion of the source does not add to it.
3. β = 7800/(3.00 × 10⁸) = 2.60 × 10⁻⁵. γ − 1 ≈ β²/2 = (6.76 × 10⁻¹⁰)/2 = 3.38 × 10⁻¹⁰, about 0.34 parts per billion. Small, but atomic clocks measure far below this level.
4. Δt = (9.0 × 10⁸)/(3.00 × 10⁸) = 3.0 s. In 0.50 s the pulse travels cΔt = 1.5 × 10⁸ m.
5. Galilean: u = −c + 0.20c = −0.80c = −2.40 × 10⁸ m/s. Relativity: u = −c = −3.00 × 10⁸ m/s. The predictions differ by 0.60 × 10⁸ m/s = 6.0 × 10⁷ m/s.
6. β = 3.0 × 10⁴/3.00 × 10⁸ = 1.0 × 10⁻⁴, so β² = 1.0 × 10⁻⁸. ΔN ≈ 2(10)(1.0 × 10⁻⁸)/(5.00 × 10⁻⁷) = 0.40 fringes. A shift of four-tenths of a fringe is readily detectable in a careful interferometer, so the historical null result was a serious problem for simple ether theories.

## Essay prompts

1. State the two postulates precisely and explain why together they are incompatible with Galilean transformations. Which Newtonian assumption is surrendered, and why is that surrender not contradicted by everyday experience with trains, aircraft, and thrown balls?
2. "An observer" in relativity means a lattice of synchronized clocks, not a person receiving light signals. Explain why this definition matters, using an example in which visual appearance and coordinate assignment give different answers, and describe how the observer corrects for signal travel time.
