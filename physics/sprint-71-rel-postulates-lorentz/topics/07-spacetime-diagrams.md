# Topic 7 — Spacetime Diagrams

A **spacetime diagram** plots events with ct vertical and x horizontal, using the same length scale for both, so that light rays are lines at 45°. Worldlines, simultaneity slices, time dilation, length contraction, and the relativity of simultaneity all become geometry. This topic teaches how to draw the axes of a moving frame on the same diagram, how to calibrate lengths along those axes, and how to read off the effects derived algebraically in earlier topics.

## Worldlines and light lines

An event is a point. The history of an object is a curve, its **worldline**: a particle at rest is a vertical line; a particle moving at constant velocity u is a straight line whose slope, Δ(ct)/Δx = c/u, exceeds 1 in magnitude for u < c; light rays have slope exactly ±1, at 45°. The slope convention is the reciprocal of an ordinary position–time graph, because the axes are swapped. A fast particle's worldline leans far from vertical, approaching but never reaching the 45° light line. An accelerating particle has a curved worldline, everywhere steeper than 45°.

A rod sweeps out a band in the diagram, vertical if at rest, slanted if moving. Measuring its length in a frame means intersecting the band with that frame's simultaneity line — a construction that makes length contraction visible.

## Axes of a moving frame

Frame S′ moves at v = βc along x. Its time axis, x′ = 0, is the worldline of its origin: x = vt, or ct = x/β. On the diagram this is a line through the origin tilted from the ct axis toward the x axis by an angle α with tan α = β. Its space axis, t′ = 0, is the set of events simultaneous with the origin in S′: from t′ = γ(t − vx/c²) = 0, ct = βx, a line tilted from the x axis toward the ct axis by the same angle α, since its slope Δ(ct)/Δx = β = tan α. The two primed axes are symmetric about the 45° light line, scissoring toward it as β increases. At β = 0.60, α = arctan(0.60) = 31.0°. At β = 0.80, α = 38.7°. As β approaches 1, both axes approach the light line, reflecting the impossibility of a rest frame for light.

Lines of constant t′ are parallel to the x′ axis; lines of constant x′ are parallel to the ct′ axis. Coordinates of an event in S′ are read by drawing lines parallel to the primed axes through the event and seeing where they meet the axes — a skewed coordinate grid, exactly as with oblique axes in ordinary geometry.

## Calibration: the hyperbola

Euclidean intuition misleads when measuring lengths along tilted axes. A unit of time along the ct′ axis is not the same drawn length as a unit along the ct axis. Calibration uses the invariant interval: events with c²t² − x² = c²τ² for fixed τ lie on a hyperbola, and every frame's clock at its origin ticks when its worldline crosses the hyperbola for τ = 1 s, 2 s, and so on. For β = 0.60, the S′ clock's 1 s tick is at t = γ × 1 s = 1.25 s, x = vt = 0.75 light-seconds in S coordinates. Its drawn distance from the origin is √(1.25² + 0.75²) = 1.46 units, longer than the 1 unit marking 1 s on the ct axis. The factor is √(γ² + (γβ)²) = γ√(1 + β²) = 1.25 × 1.166 = 1.46. Similarly, the unit of length on the x′ axis is stretched by the same factor. This stretching is exactly what makes time dilation and length contraction come out right when read from the diagram: the moving clock's ticks are drawn farther apart along its worldline, yet each tick is one second of its own time, and the hyperbola certifies the calibration invariantly.

## Reading the effects from the diagram

**Relativity of simultaneity** is the tilt of the x′ axis: events on a horizontal line (simultaneous in S) lie on different lines parallel to x′ (not simultaneous in S′), with the front event at smaller t′. **Time dilation**: the S′ clock's ticks lie on its tilted worldline; projecting horizontally to the ct axis gives S times γ, 2γ, …, spaced wider than the tick interval. **Length contraction**: a rod at rest in S′ has ends on lines parallel to ct′ separated by L₀ along x′; intersecting that band with a horizontal line (constant t) gives a segment of length L₀/γ in S coordinates — shorter despite the stretched calibration, because the intersection events are not the ones defining L₀. **The twin scenario** is a triangular worldline versus a vertical one; proper time along each is computed by the interval, and the diagram shows the traveller's simultaneity lines swinging at turnaround, sweeping across a large span of the stay-at-home twin's worldline. That swing, not any mystery during coasting, accounts for the age difference in the traveller's accounting.

Diagrams also police causality: a signal's worldline must be steeper than 45° everywhere, and events outside each other's light cones cannot be so joined. Three habits prevent errors: equal scales for ct and x, so light is at 45°; label whose simultaneity lines are drawn; and remember page length is not interval — the hyperbola, not the ruler, calibrates the diagram.

> **Misconception:** A spacetime diagram is a picture of what an observer sees. It is a map of coordinates assigned by a frame's clock lattice, including events far away and in the past and future. Nothing on the diagram is "seen" from the origin except the past light cone. A second misconception is measuring lengths on the page with a ruler and concluding the moving clock's second is "really" longer. Page length is Euclidean; the physical calibration is the invariant hyperbola, and each frame's units are equally valid.

## Worked examples

**Example 1 — Axes and tick marks at β = 0.80.** The tilt angle is α = arctan(0.80) = 38.7° for both primed axes toward the light line. γ = 1.667. The S′ clock's 3.0 s tick sits at S coordinates t = γ × 3.0 = 5.0 s, x = 0.80c × 5.0 s = 4.0 light-seconds. Check the interval: c²t² − x² = 25 − 16 = 9, so τ = 3.0 s, correct. The drawn distance from the origin is √(25 + 16) = 6.40 units, while 3.0 s on the ct axis is drawn as 3.0 units; the calibration stretch factor is 6.40/3.0 = 2.13, matching γ√(1 + β²) = 1.667 × 1.281 = 2.13.

**Example 2 — Length contraction by intersection.** A rod rests in S′ with proper length L₀ = 5.0 light-seconds (ends at x′ = 0 and x′ = 5.0), and β = 0.60, γ = 1.25. The front end's worldline is x′ = 5.0, i.e. in S coordinates the events satisfying γ(x − vt) = 5.0 light-seconds. At t = 0, x = 5.0/γ = 4.0 light-seconds. The rear end at t = 0 is at x = 0. So the S length, measured on the horizontal simultaneity line t = 0, is 4.0 light-seconds = L₀/γ. On the diagram, the rod's slanted band is cut by a horizontal line, giving a shorter segment than the separation along the tilted x′ axis, whose calibration is stretched by 1.46.

**Example 3 — Simultaneity swing at turnaround.** The travelling twin of Topic 4 turns around at laboratory coordinates t = 5.0 years, x = 4.0 light-years, moving at 0.80c before and −0.80c after. Just before turnaround, the traveller's simultaneity line through the turnaround event satisfies t′ = constant with slope Δ(ct)/Δx = β = 0.80; extended back to the stay-at-home twin's worldline (x = 0), it meets it at ct = 5.0 − 0.80 × 4.0 = 1.8 years. Just after turnaround, β = −0.80, and the simultaneity line meets x = 0 at ct = 5.0 + 0.80 × 4.0 = 8.2 years. In the traveller's accounting, the home twin ages from 1.8 to 8.2 years during the turnaround — a jump of 6.4 years in assigned simultaneity, not in anyone's local experience. Adding the coasting phases, where the home clock is dilated by γ = 1.667 relative to the traveller's 3.0 years per leg (1.8 years per leg), the total is 1.8 + 6.4 + 1.8 = 10 years, matching the laboratory accounting.

## Exercises

1. For β = 0.50, compute the tilt angle α of the primed axes and γ. Where, in S coordinates, is the S′ clock's 2.0 s tick?
2. An event has S coordinates ct = 5.0 light-seconds, x = 3.0 light-seconds. With β = 0.60, find t′ and x′ and verify the interval.
3. A rod of proper length 10 m moves at 0.80c. Using the intersection construction, find its laboratory length and the S coordinates of the front-end event simultaneous (in S) with the rear end at the origin.
4. On a diagram with equal scales, a worldline passes through (ct, x) = (0, 0) and (10, 6) in light-second units. Find the particle's speed and the proper time between the events.
5. Two events are at (ct, x) = (0, −4) and (0, +4) light-seconds. In a frame with β = 0.60, which event is earlier, and by how much? Use the simultaneity-line tilt or the transformation.
6. Compute the calibration stretch factor γ√(1 + β²) for β = 0.80 and verify it against Example 1's numbers.

### Solutions

1. α = arctan(0.50) = 26.6°. γ = 1.155. The tick is at t = γ × 2.0 = 2.31 s, x = vt = 0.50c × 2.31 s = 1.15 light-seconds. Interval check: 2.31² − 1.15² = 5.33 − 1.33 = 4.0, so τ = 2.0 s.
2. t′ = γ(t − βx/c) = 1.25(5.0 − 0.60 × 3.0) = 1.25 × 3.2 = 4.0 s. x′ = γ(x − βct) = 1.25(3.0 − 0.60 × 5.0) = 0. The event lies on the ct′ axis, as expected since x/(ct) = 0.60 = β. Interval: 25 − 9 = 16 in S; 16 − 0 = 16 in S′.
3. L = L₀/γ = 10/1.667 = 6.0 m. The front-end event simultaneous in S with the rear at the origin is at t = 0, x = 6.0 m. Its x′ coordinate is γ(x − 0) = 1.667 × 6.0 = 10 m, the proper length, confirming the construction.
4. Speed u = Δx/Δt = 6/10 c = 0.60c. Proper time Δτ = √(100 − 36) = 8.0 s. The worldline slope Δ(ct)/Δx = 10/6 = 1.67, steeper than the 45° light line, as required.
5. Δt = 0, Δx = 8 light-seconds from the first event to the second. Δt′ = γ(0 − βΔx/c) = 1.25 × (−0.60 × 8) = −6.0 s. The event at x = +4 (front) is earlier in S′ by 6.0 s. On the diagram, the tilted simultaneity lines through the two events meet the ct′ axis at different heights.
6. γ√(1 + β²) = 1.667 × √1.64 = 1.667 × 1.281 = 2.13. Example 1 found drawn distance 6.40 units for a 3.0 s tick, and 6.40/3.0 = 2.13, confirming the calibration factor.

## Essay prompts

1. Explain how the axes of a moving frame are constructed on a spacetime diagram, why both axes tilt by the same angle toward the light line, and how the invariant hyperbola calibrates units along the tilted axes. Why does Euclidean page length mislead?
2. Use a spacetime diagram to account for the twin scenario from both twins' points of view, including the simultaneity swing at turnaround. Where exactly does the asymmetry between the twins reside?
