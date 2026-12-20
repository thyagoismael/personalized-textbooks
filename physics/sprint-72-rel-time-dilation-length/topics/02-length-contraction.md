# Topic 2 — Length Contraction and Proper Length

If moving clocks tick slowly, moving rods must measure short — not as a separate hypothesis, but as a consequence. A spaceship crew that ages 4 years crossing 3 light-years at 0.6c (Topic 1) must, in their own frame, have crossed a shorter distance, because in their frame they are at rest and the star approaches them at 0.6c for 4 years. The distance they measure is 2.4 light-years. This is **length contraction**: the length of an object measured in a frame where it moves is shorter, along the direction of motion, than its length in its rest frame.

## Proper length

The **proper length** L₀ of an object is its length measured in the frame where it is at rest. In any frame where it moves at speed v along its length, its measured length is:

$$ L = L₀/γ = L₀√(1 − β²) $$

Proper length is the maximum length any inertial frame assigns; every other frame measures less. This mirrors proper time being the minimum time. The asymmetry is worth memorizing: proper time is shortest, proper length is longest.

The word "measured" carries weight. To measure the length of a moving rod, you must record the positions of its two ends **at the same instant in your frame** — two simultaneous events, one at each end — and subtract. If you record the front end now and the back end a second later, the rod has moved and you get nonsense. Length measurement is therefore inseparable from simultaneity, and simultaneity is frame-dependent. That is the deep reason length contraction and the relativity of simultaneity are the same phenomenon seen from two sides, and why each frame can consistently measure the other's rods as contracted: the two measurements slice spacetime with different simultaneity surfaces.

## Deriving contraction from dilation

Consider a rod at rest in frame S, proper length L₀, and a clock moving along it at speed v, passing first one end, then the other. In S, the transit takes Δt = L₀/v. The moving clock is present at both passing events, so it measures proper time Δτ = Δt/γ = L₀/(γv). Now view from the clock's frame S′: the clock is at rest, the rod moves at speed v, and the time between the rod's ends passing the clock is Δτ (the clock's own reading). In S′ the rod's length L satisfies Δτ = L/v, so L = vΔτ = L₀/γ. Length contraction follows from time dilation plus the definition of length measurement; neither effect is more fundamental than the other, and both follow from the Lorentz transformation.

The same result comes directly from the transformation. A rod at rest in S′ has ends at fixed x′₁ and x′₂ with L₀ = x′₂ − x′₁. In S, the ends are located simultaneously, Δt = 0, and the Lorentz transformation Δx′ = γ(Δx − vΔt) reduces to L₀ = γL. Every route gives the same factor.

## Only along the motion

Contraction acts only on the component of length parallel to the velocity. Transverse dimensions are unchanged. One argument: two identical rings approaching each other along their common axis must either pass through each other or collide, a frame-independent fact; if transverse sizes contracted, each frame would predict a different outcome. More formally, the Lorentz transformation leaves y and z untouched. A moving sphere is therefore measured as an oblate ellipsoid, flattened along its motion: at 0.99c, Earth (diameter 12,742 km) would be measured by a passing observer as 12,742 km across but only 12,742/7.09 ≈ 1,800 km thick along the direction of relative motion. A rod at an angle contracts only in its parallel component, so it also appears rotated: a 10 m rod at 60° to its velocity at 0.8c has parallel component 5 m, contracting to 3 m, while the perpendicular component stays 8.66 m; the measured length is √(3² + 8.66²) ≈ 9.17 m at an angle of about 70.9° to the velocity. It appears swung away from the direction of motion.

A caution about "appears": length contraction describes measurement with synchronized clocks, not visual appearance. What a camera records is distorted by light travel time from different parts of the object, and a fast-moving sphere's photograph, remarkably, still shows a circular outline (Terrell rotation). Measurement and appearance are different questions; this sprint is about measurement.

## The barn and the pole

The classic test of understanding: a pole of proper length 15 m moves at 0.8c toward a barn of proper length 10 m (door to back wall). In the barn frame the pole contracts to 15/1.667 = 9 m, so at one instant the whole pole is inside the barn; both doors could in principle be shut simultaneously with the pole enclosed. In the pole's frame the barn contracts to 10/1.667 = 6 m, and the 15 m pole never fits. Contradiction? No: "both doors shut at the same instant" is frame-dependent. In the pole frame, the front door shuts (and reopens) before the back door shuts; the pole's tail is still outside when the front door closes, and by the time the tail enters, the front door has reopened and the pole's head has passed through. No frame sees the pole crushed, and no door ever strikes it, provided the doors reopen promptly. The paradox dissolves the moment simultaneity is treated as frame-relative rather than absolute. Any account of length contraction that omits simultaneity will eventually manufacture such a paradox.

## Magnitudes

Contraction, like dilation, is negligible at everyday speeds and dramatic near c. A 100 m spaceship at 0.8c measures 60 m; at 0.99c, about 14.1 m. A 1 percent contraction requires γ = 1/0.99, i.e. β ≈ 0.141 — the same speed as a 1 percent time dilation, since both are governed by γ. At aircraft speeds the contraction of a 70 m airliner at 250 m/s is about 70 × 3.5 × 10⁻¹³ m, far smaller than an atomic nucleus. Length contraction has never been measured directly on a macroscopic rod — no rod moves fast enough — but it is confirmed indirectly wherever time dilation is, since the two are locked together, and most vividly by muons reaching the ground (Topic 4), where the atmosphere's thickness is contracted in the muon's frame.

> **Misconception:** Length contraction is a physical squeezing, like compressing a spring, caused by forces on the moving object. In the object's own rest frame nothing happens to it at all: no stress, no strain, no internal change. Contraction is a relation between the object and a measuring frame's simultaneity convention, not a deformation. If the object accelerates, real stresses can occur during the acceleration, but a rod coasting inertially at 0.99c is in exactly the same internal state as the same rod at rest. A second error: contraction applies to distances between objects, not just solid rods. The distance between two stars, between Earth and a destination, between detector and target — any spatial separation along the motion contracts in a frame where the endpoints move, which is exactly how the ship crew of Topic 1 measured 2.4 light-years.

## Worked examples

**Example 1 — The contracted spaceship.** A ship of proper length 100 m flies at 0.8c. Earth measures L = 100/1.667 = 60 m. The ship takes L/v = 60/(0.8 × 3.00 × 10⁸) = 2.5 × 10⁻⁷ s = 250 ns to pass a fixed point on Earth. In the ship frame, that point sweeps along the 100 m hull at 0.8c, taking 100/(0.8c) ≈ 417 ns of ship time — and 417/1.667 = 250 ns, consistent with Earth's clocks running slow as judged from the ship... carefully: the passing events happen at different places in the ship frame, so 417 ns is coordinate time there, while the Earth point's clock measures the proper time 250 ns. Both frames agree on all local readings.

**Example 2 — Distance to a star.** A star is 10 light-years away in Earth's frame. A ship travels there at 0.99c (γ ≈ 7.09). In the ship frame the distance is 10/7.09 ≈ 1.41 light-years, so the trip takes 1.41/0.99 ≈ 1.42 years of ship time. Earth measures 10/0.99 ≈ 10.1 years, and 10.1/7.09 ≈ 1.42 years of proper time for the crew. Same answer, two routes — always check a relativity calculation by both routes when you can.

**Example 3 — Angled rod.** A rod of proper length 20 m lies at 30° to its velocity, moving at 0.6c (γ = 1.25). Parallel component: 20 cos 30° = 17.32 m, contracting to 17.32/1.25 = 13.86 m. Perpendicular component: 20 sin 30° = 10 m, unchanged. Measured length: √(13.86² + 10²) = √(192 + 100) = √292 ≈ 17.1 m. Measured angle: arctan(10/13.86) ≈ 35.8°, rotated away from the direction of motion, as expected.

## Exercises

1. A rod of proper length 50 m moves at 0.6c along its length. What length is measured in the laboratory? At what speed would it measure 25 m?
2. Two stars are 6 light-years apart in their rest frame. A ship flies between them at 0.8c. Find the distance in the ship frame and the ship-frame travel time; check against time dilation in the stars' frame.
3. A square plate of side 2 m moves at 0.8c in its own plane, parallel to one edge. What are its measured dimensions and area in the laboratory?
4. Using L ≈ L₀(1 − β²/2), estimate the contraction of Earth's diameter (12,742 km) as measured by an observer moving at 30 km/s relative to Earth (Earth's orbital speed).
5. In the barn-and-pole example, redo the numbers with pole proper length 12 m, barn 10 m, speed 0.6c. Does the pole fit in the barn frame? What does the pole frame say about the barn's length?
6. A muon travels at 0.995c (γ ≈ 10.0) toward the ground from 10 km altitude. What is the altitude in the muon's frame? (Topic 4 develops this.)

### Solutions

1. L = 50/1.25 = 40 m. For L = 25 m, γ = 2, so β = √(1 − 1/4) ≈ 0.866.
2. Ship frame distance: 6/1.667 = 3.6 light-years; travel time 3.6/0.8 = 4.5 years. Stars' frame: travel time 6/0.8 = 7.5 years, proper time for the ship 7.5/1.667 = 4.5 years. Agreement.
3. The edge parallel to motion contracts to 2/1.667 = 1.2 m; the transverse edge stays 2 m. Measured area = 2.4 m², down from 4 m² by the factor 1/γ.
4. β = 30/300,000 = 1.0 × 10⁻⁴, so β²/2 = 5 × 10⁻⁹. Contraction ≈ 12,742 km × 5 × 10⁻⁹ ≈ 6.4 × 10⁻⁵ km ≈ 6.4 cm. Real, but hopeless to measure directly on a planet.
5. Pole in barn frame: 12/1.25 = 9.6 m < 10 m, so it fits at one barn-frame instant. Barn in pole frame: 10/1.25 = 8 m; the 12 m pole never fits at one pole-frame instant. The door-shutting events are simultaneous only in the barn frame.
6. Altitude in muon frame: 10 km/10.0 = 1.0 km. The ground rushes up at 0.995c and arrives in about 3.4 μs of muon time.

## Essay prompts

1. Explain why measuring the length of a moving object requires a simultaneity convention, and how this resolves the barn-and-pole paradox without any physical compression.
2. Proper time is the shortest time interval and proper length the longest length between the same endpoints. Explain both facts from the definitions, and why the asymmetry is not a contradiction.
