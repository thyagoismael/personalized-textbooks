# 3. Phase Portraits

Plot a pendulum's angle against time and you get a wavy line that tells you little at a glance. Plot its angular velocity against its angle and the whole behaviour appears at once: nested loops for swings, a saddle at the top, wavy lines above for full rotations. That picture is a **phase portrait**, the main visual instrument of nonlinear dynamics. With no figures in this book, you will construct portraits from rules — also how you check any portrait a computer draws.

## The construction rules

For x' = f(x, y), y' = g(x, y), each point (x, y) of the **phase plane** carries a velocity vector (f, g). The collection of vectors is the **vector field**. A trajectory is a curve everywhere tangent to the field, traversed in the direction of the arrows, with speed |velocity|. Four rules do most of the work.

First, **trajectories never cross** in an autonomous system: at a crossing, the field would need two directions at once. (They may approach the same fixed point or limit cycle asymptotically.) Second, **nullclines** organize the field: the x-nullcline f = 0 is where motion is purely vertical; the y-nullcline g = 0 is where motion is purely horizontal; their intersections are the fixed points. Third, sign regions between nullclines fix the direction of motion in each region — often enough to sketch the global flow. Fourth, **separatrices**, trajectories that run into or out of saddles, partition the plane into basins with different long-term fates. Find the saddles and their separatrices and you have the skeleton; everything else fills in between.

A **closed orbit** is a trajectory that returns to its start and repeats: periodic motion. A family of nested closed orbits (undamped pendulum swings) is structurally fragile — any damping collapses it to spirals. An **isolated** closed orbit that neighbours approach or flee is a limit cycle (Topic 5), and it is robust. Distinguishing these two in a portrait is a core skill.

## Worked portrait 1: the undamped pendulum

θ' = ω, ω' = −sin θ (units with g/L = 1). Nullclines: θ' = 0 on the θ-axis (ω = 0); ω' = 0 at θ = 0, ±π, ±2π (vertical lines). Fixed points at (0,0), (±π, 0), (±2π, 0), alternating centres and saddles. Energy E = ω²/2 − cos θ is conserved, so trajectories are level curves of E. For E < 1: closed loops around (0,0), swings that never reach the top. For E = 1: the **separatrix**, curves leaving one saddle and entering the next, passing through (0, ±2). For E > 1: open wavy curves running left-to-right (ω > 0, continuous rotation one way) or right-to-left above/below. Check the separatrix speed at the bottom: E = 1 gives ω²/2 = 1 + cos 0 = 2, ω = 2. Physically: just enough energy to reach the inverted position with zero speed — taking, in the ideal model, infinite time to arrive. Real pendulums with a whisper of damping fall back or go over; the separatrix is the knife-edge between qualitatively different motions, and near it the period grows without bound because the bob lingers near the top. That lingering is measurable and is why separatrix proximity means slow, sensitive behaviour in any system.

Add damping, ω' = −sin θ − 0.2ω: centres become stable spirals, loops become inward spirals, rotations lose energy and drop into a swing basin, ending at some (2kπ, 0). Saddles survive; their separatrices bound basins of "ends hanging after n rotations." Sensitivity near those boundaries seeds Topic 8's chaos once driving is added.

## Worked portrait 2: a system with a limit cycle, by signs

Consider, in polar coordinates, r' = r(1 − r²), θ' = 1. Read it directly: angle increases at constant rate, so motion is always counterclockwise. Radius: r' > 0 for 0 < r < 1 (spiral outward), r' < 0 for r > 1 (spiral inward), r' = 0 at r = 0 and r = 1. So the origin is an unstable fixed point, the unit circle is a closed orbit attracting from both sides — a stable limit cycle — and every trajectory except the origin ends on it. No integration needed; signs did everything. In Cartesian form this is x' = x − y − x(x² + y²), y' = x + y − y(x² + y²), which looks hostile and is the same picture. Moral: choose coordinates that expose the structure before computing anything.

## Worked check: reading rates off a portrait

Near a stable spiral with eigenvalues −0.2 ± 3.13i (Topic 2's pendulum), each loop takes period 2π/3.13 ≈ 2.01 s and the radius shrinks by factor e^(−0.2×2.01) = e^(−0.40) ≈ 0.67 per loop. After 5 loops, amplitude factor 0.67⁵ ≈ 0.13. So a portrait's spiral pitch is quantitative data: tight spiral, heavy damping; nearly closed loops, light damping. Similarly, trajectories bunching toward a curve signal an attractor; trajectories fleeing a curve signal a repeller or separatrix. When you simulate (Topic 12's numerical methods, earlier sprint), plot the phase portrait first and the time series second: the portrait shows the fate, the time series only shows one history.

## Index and forbidden configurations

One constraint worth knowing: a closed orbit must enclose fixed points whose **indices** sum to +1 (node/spiral/centre +1, saddle −1). So a limit cycle cannot exist in a region with no fixed point; it can enclose one stable spiral (Topic 5) or two nodes and a saddle. A portrait violating this is wrong — a cheap global check on sketches and simulations.

> **Misconception:** "Trajectories in a phase portrait are paths through physical space." No: the axes are state variables (angle and angular velocity, position and momentum, prey and predators). A loop in phase space is periodic motion, not circular motion in the workshop. The pendulum bob moves along an arc; its phase trajectory loops around a point. Confusing the two spaces produces nonsense readings of otherwise correct pictures.

A second misconception: "If two simulated trajectories cross, the system must be chaotic." In an autonomous plane system, crossing is impossible; apparent crossings mean numerical error, a projected higher-dimensional system, or a driven (non-autonomous) system where the field itself changes with time. Chaos in continuous time needs at least three dimensions — which is why the driven pendulum (θ, ω, plus drive phase) can be chaotic and the free pendulum cannot.

## Exercises

1. For x' = x − x³, y' = −y: find nullclines, fixed points, and classify each. Describe the portrait in words: where does a trajectory starting at (0.5, 2) end? At (−2, −1)? At (0, 5)?
2. Undamped pendulum, g/L = 1: compute E and classify motion (swing, separatrix, rotation) for starts (θ, ω) = (0, 1.5), (0, 2.0), (0, 2.5), (π/2, 0).
3. For the polar system r' = r(2 − r), θ' = −1: describe direction of rotation, fixed point, limit cycle radius, and fate of r₀ = 0.5 and r₀ = 5.
4. A stable spiral has eigenvalues −0.5 ± 4i. Period per loop? Amplitude factor per loop? Loops to fall to 1% of initial amplitude?
5. Sketch in words the portrait of x' = y, y' = −x − 0.1y (lightly damped oscillator): nullclines, fixed point type, trajectory shape, direction of traversal. Verify direction at point (1, 0).
6. A claimed portrait shows a limit cycle enclosing exactly one saddle and nothing else. Use the index rule to reject it. What minimal fixed-point content would make it legal?
7. Damped pendulum ω' = −sin θ − 0.2ω starts at (0, 3). Explain, without simulating, why it must eventually hang at some (2kπ, 0), and what determines k. Why is k sensitive to the exact start near certain values?
8. Convert x' = x(1 − x) − xy, y' = −y + xy (predator–prey variant) — find all fixed points and the nullclines. Do not classify; just locate.

## Solutions

1. x-nullcline: x = 0, ±1 (vertical lines). y-nullcline: y = 0. Fixed points (0,0) saddle (eigenvalues 1, −1), (±1, 0) stable nodes (eigenvalues −2, −1). (0.5, 2): x grows toward 1, y decays to 0, ends at (1,0). (−2,−1): ends at (−1,0). (0,5): x stays 0 (basin boundary, the y-axis), y decays, ends at the saddle (0,0) — in practice any noise tips it to a side.
2. E = ω²/2 − cos θ. (0,1.5): E = 1.125 − 1 = 0.125 < 1, swing. (0,2.0): E = 2 − 1 = 1, separatrix. (0,2.5): E = 3.125 − 1 = 2.125 > 1, rotation. (π/2, 0): E = 0 − 0 = 0 < 1, swing with amplitude π/2.
3. θ' = −1: clockwise. r' = 0 at r = 0 (unstable) and r = 2: stable limit cycle of radius 2. r₀ = 0.5 spirals outward to r = 2; r₀ = 5 spirals inward to r = 2. Both end on the same cycle, clockwise, period 2π.
4. Period 2π/4 = 1.57. Factor per loop e^(−0.5×1.57) = e^(−0.785) ≈ 0.456. Need 0.456ⁿ = 0.01: n = ln 0.01 / ln 0.456 ≈ 5.9, so about 6 loops.
5. x-nullcline: y = 0. y-nullcline: y = −10x. Fixed point origin only; Jacobian [[0,1],[−1,−0.1]], τ = −0.1, Δ = 1: stable spiral, eigenvalues −0.05 ± 0.999i. Trajectories spiral inward, nearly elliptical loops. At (1,0): x' = 0, y' = −1, motion straight down — clockwise in the (x, y) plane.
6. Index of a saddle is −1, but a closed orbit needs enclosed index +1. Illegal as drawn. Minimal legal contents: one node/spiral/centre (+1), or two such plus one saddle, etc.
7. Damping removes energy whenever ω ≠ 0, so rotations cannot continue forever; energy falls below the separatrix value and the motion becomes a swing about whichever hanging position it is then near, spiralling in. k counts completed rotations before capture. Near a separatrix crossing, tiny changes in start add or remove one full rotation before capture — hence sensitivity of k, the precursor of chaotic scattering.
8. x' = x(1 − x − y) = 0: x = 0 or y = 1 − x. y' = y(x − 1) = 0: y = 0 or x = 1. Intersections: (0,0) and (1,0). (x = 1 with y = 1 − x gives y = 0, same point.) Nullclines as stated.

## Essay prompts

1. Explain to a shopkeeper what a phase portrait of his hanging sign would show — axes, spiral, centre point — and why the spiral picture tells him more than a video of one swing.
2. "The simulation shows trajectories crossing, so the system is chaotic." Dismantle this: list the possible explanations in order of likelihood for an autonomous plane system, and state what extra ingredient chaos actually requires.
3. Why is the separatrix the most important curve in the pendulum portrait, practically? Connect period growth near it, sensitivity of final state, and one engineering situation where operating near a separatrix is dangerous.

## Summary

A phase portrait shows the vector field and its trajectories in state space: nullclines locate fixed points, sign regions give flow direction, separatrices from saddles partition basins, closed orbits are periodic motion, and spiral pitch encodes damping rates quantitatively. Trajectories of an autonomous system never cross, closed orbits enclose index +1, and chaos needs three or more dimensions. The undamped pendulum's separatrix at E = 1 divides swings from rotations.

What you can now do: construct a portrait from nullclines and signs, classify pendulum motion by energy, read damping from spiral geometry, and audit a claimed portrait with the non-crossing and index rules.

Forward link: Topic 4 varies a parameter and watches portraits change character; Topic 5 studies isolated closed orbits; the driven pendulum's three-dimensional portrait returns in Topic 8.
