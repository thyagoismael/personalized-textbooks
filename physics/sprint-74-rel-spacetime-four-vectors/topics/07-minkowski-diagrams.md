# Topic 7 — Minkowski Diagrams

A Minkowski diagram is a map of spacetime: one space dimension horizontally, ct vertically. Worldlines, light cones, simultaneity, and moving-frame axes become visible shapes, and effects that feel paradoxical in algebra become obvious as geometry. But the map has a trap: paper distances are not spacetime intervals, and moving axes are not perpendicular on paper. This topic teaches how to draw, calibrate, and read the diagram without being fooled.

## Setting up the diagram

Draw x horizontally and ct vertically at the same scale (1 cm per light-year; 1 cm per year of ct). A light ray, Δx = ±cΔt, is then a line at exactly 45 degrees. A particle at rest is a vertical line; at constant v, a straight line tilted from vertical by an angle with tangent β; accelerating particles have curved worldlines, always tilted less than 45 degrees. Events are points. The future light cone of an event is the 45-degree wedge above it, the past cone the wedge below, the sides spacelike "elsewhere". A horizontal line is one instant of space.

Already this much resolves confusions. A rod at rest is not a line but a **worldsheet** (here a strip): two vertical worldlines for its ends, with horizontal slices giving its length at each instant. A moving rod is a tilted strip. Asking for its length in some frame means slicing the strip with that frame's simultaneity line and measuring the slice — different slices, different lengths, no contradiction, because length was always a slice-dependent quantity.

## Axes of a moving frame

Consider a frame S′ moving at β along x. Its time axis, the ct′ axis, is the worldline of its origin: x = vt, that is x = βct, a line tilted from the ct axis toward the light line by angle α with tan α = β. Its space axis, the x′ axis, is the set of events with t′ = 0, which by the Lorentz transformation satisfies ct = βx: a line tilted from the x axis toward the light line by the same angle α. The two primed axes scissor symmetrically toward the 45-degree light line, and the angle between them on paper is 90° − 2α, not 90°. They are nevertheless Minkowski-orthogonal (Topic 2): the diagram's Euclidean angles simply do not represent spacetime angles. As β → 1, α → 45° and both axes collapse onto the light line — the diagrammatic statement that a light ray has no rest frame.

Lines of constant t′ are parallel to the x′ axis; lines of constant x′ are parallel to the ct′ axis. To find the S′ coordinates of an event, draw through it lines parallel to the primed axes and read where they meet the axes — the same parallelogram construction as for oblique axes in ordinary geometry.

## Calibration: the hyperbola

A unit tick on the ct′ axis is not the same paper length as on the ct axis. Calibration comes from the invariant: events with Δs² = (1 ly)² lie on the hyperbola c²t² − x² = (1 ly)², which crosses the ct axis at ct = 1 ly and the ct′ axis at ct′ = 1 ly. The hyperbola bends away from the origin, so the primed tick lies farther out on paper, by the factor √((1 + β²)/(1 − β²)). For β = 0.60 this is √(1.36/0.64) ≈ 1.46: moving-axis ticks are stretched 46 percent on paper. Forgetting this factor is the commonest source of wrong answers from diagrams. Spacelike calibration uses x² − c²t² = (1 ly)².

With calibration understood, the standard effects are visible. Time dilation: a moving clock's ticks lie on its tilted worldline, spaced by the stretched tick length; projecting two ticks horizontally onto the lab ct axis shows a lab time γ times the proper time. Length contraction: a rod at rest in S′ has ends on lines parallel to the ct′ axis; the lab measures it by a horizontal slice, which cuts the strip in a shorter segment — shorter by exactly γ once calibration is applied to the x′ axis. Relativity of simultaneity: two events on a horizontal line (simultaneous in S) lie on different lines parallel to the x′ axis, hence at different t′.

## Reading causal structure

The diagram makes causality visual. From any event, influence can reach only the future cone; an event outside the cone cannot be affected, whatever any frame says about time order. Worldlines of material objects stay inside their own cones at every point. A hypothetical faster-than-light signal would be a worldline tilted more than 45 degrees from vertical; combining two such signals in different frames draws a closed loop in time — the diagrammatic core of why superluminal signalling implies causality violation, developed in Topic 8.

Diagrams enforce honesty about comparisons: length contraction compares different event pairs (different slices), time dilation one clock with two, the twin effect two worldlines between the same events. Draw first, compute second.

> **Misconception:** A Minkowski diagram is a picture of space at an instant, with time as a label. It is the opposite: the whole page is spacetime, every point is an event, and "space at an instant" is one slice through it. A second misconception: measuring paper distances with a ruler gives intervals. Paper distance is Euclidean, √(Δx² + Δ(ct)²); the interval is √(Δ(ct)² − Δx²) or its spacelike analogue. The calibration hyperbola, not the ruler, transfers units between axes. A moving clock's ticks look farther apart on paper precisely because its proper time runs slow relative to lab coordinate time — the stretch factor and γ conspire to give exactly that.

## Worked examples

**Example 1 — Axes and tick stretch at β = 0.60.** The primed axes tilt by α = arctan(0.60) ≈ 31.0° from the unprimed axes, toward the light line; the angle between ct′ and x′ axes on paper is 90° − 62° = 28°. The tick-stretch factor is √((1 + 0.36)/(1 − 0.36)) = 1.458. A clock at rest in S′ ticks at ct′ = 1, 2, 3 ly along the ct′ axis; on paper these ticks sit at Euclidean distances 1.458, 2.916, 4.374 units from the origin, at lab coordinates (ct, x) = γ(1, β) = (1.25, 0.75) ly, then (2.50, 1.50) ly, then (3.75, 2.25) ly. Lab clocks therefore record 1.25 years between ticks of the moving clock: time dilation by γ = 1.25, read directly off the coordinates.

**Example 2 — Simultaneity offset.** Two lightning strikes hit the ends of a train, simultaneous in the lab, at Δx = 1.00 light-year apart (a very long train, for clean numbers), Δt = 0. In the train frame moving at β = 0.60, Δt′ = γ(Δt − vΔx/c²) = −γβΔx/c = −1.25 × 0.60 × 1.00 year = −0.75 year. The strike at the front (positive x) happens 0.75 year earlier in the train frame. On the diagram, the two events lie on one horizontal line but on different lines parallel to the x′ axis, separated along the ct′ direction by 0.75 calibrated units. The interval check: Δs² = −(1 ly)² in the lab; in the train frame Δx′ = γΔx = 1.25 ly and cΔt′ = −0.75 ly, giving Δs² = 0.5625 − 1.5625 = −1.00 ly².

**Example 3 — Length contraction as a slice.** A rod of rest length 5.00 m moves at β = 0.60. Its worldsheet is a strip bounded by worldlines parallel to the ct′ axis, with ends separated along the x′ axis by 5.00 calibrated units. The lab slices the strip horizontally (constant t). The slice endpoints differ by Δx = L₀/γ = 5.00/1.25 = 4.00 m. In the rod frame those same two marking events have Δx′ = γΔx = 5.00 m but Δt′ = −γβΔx/c ≠ 0: they are not simultaneous in the rod frame, so 5.00 m is not "the length the rod frame assigns to the lab's measurement" — it is just the spatial separation of two non-simultaneous events. The diagram shows both facts at once: one strip, two slices, two lengths, no contradiction.

## Exercises

1. For β = 0.80, find the axis tilt angle α, the angle between the primed axes on paper, and the tick-stretch factor.
2. An event has lab coordinates ct = 5 ly, x = 3 ly. Find its coordinates in a frame moving at β = 0.60, and describe where it sits relative to the primed axes. Verify the interval.
3. Two events are simultaneous in S′ (β = 0.80) and 3.00 ly apart in S′. What are Δt and Δx in the lab?
4. A clock moves at β = 0.80 and ticks every 1.00 s of proper time. On a diagram with 1 unit = c × 1 s, where (ct, x) do its first three ticks sit in the lab? What lab time separates ticks?
5. Draw (describe) the worldlines for: a particle at rest; a particle moving at 0.50c then stopping; a light pulse emitted, reflected from a mirror at x = 2 ly, and returning. Where does the pulse return, in ct?
6. A rod of rest length 10 m moves at β = 0.80. Find its lab length, and the time offset in the rod frame between the lab-simultaneous marking events at its ends.

### Solutions

1. α = arctan(0.80) = 38.7°. Angle between primed axes: 90° − 2 × 38.7° = 12.6°. Tick stretch: √((1 + 0.64)/(1 − 0.64)) = √(1.64/0.36) = √4.556 = 2.13.
2. γ = 1.25. ct′ = γ(ct − βx) = 1.25(5 − 1.8) = 4.0 ly. x′ = γ(x − βct) = 1.25(3 − 3) = 0. The event lies on the ct′ axis, 4 calibrated units up it. Interval: 25 − 9 = 16 ly²; primed: 16 − 0 = 16 ly².
3. In S′: Δt′ = 0, Δx′ = 3.00 ly, γ = 1.667. Boosting back (β → −β): cΔt = γ(cΔt′ + βΔx′) = 1.667 × 0.80 × 3.00 = 4.00 ly, so Δt = 4.00 years; Δx = γ(Δx′ + βcΔt′) = 1.667 × 3.00 = 5.00 ly. Check interval: 16 − 25 = −9 ly² = −(3 ly)². In the lab the events are 5 ly apart and 4 years apart in time.
4. γ = 1.667. Ticks at proper times 1, 2, 3 s sit at (ct, x) = γ(cτ, βcτ) in units of c·s: (1.667, 1.333), (3.333, 2.667), (5.000, 4.000). Lab time between ticks is 1.667 s = γ × 1.00 s.
5. Rest: vertical line x = constant. Moving then stopping: line tilted at arctan(0.50) ≈ 26.6° from vertical, then vertical, with a kink at the stopping event. Light pulse: 45° line from origin to (ct, x) = (2, 2) ly, then a line at −45° (slope Δct/Δx = −1) returning to x = 0 at ct = 4 ly. Round trip takes 4 years of lab time, as it must for a mirror 2 ly away.
6. γ = 1.667, lab length L = 10/1.667 = 6.00 m. Marking events: Δx = 6.00 m, Δt = 0 in the lab. In the rod frame Δt′ = −γβΔx/c = −1.667 × 0.80 × 6.00/c = −8.00/c metres of ct′, i.e. Δt′ = −26.7 ns. The front-end marking happens 26.7 ns earlier in the rod frame.

## Essay prompts

1. Explain how a Minkowski diagram represents simultaneity, time dilation, and length contraction as statements about slices and worldlines, and why calibration by hyperbola is essential to reading the diagram quantitatively.
2. "The moving axes are not perpendicular, so the diagram is distorted and cannot be trusted." Respond: what does the diagram preserve exactly, what does it distort, and how does a careful reader extract exact results from it?
