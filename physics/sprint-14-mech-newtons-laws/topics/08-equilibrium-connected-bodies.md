# 8. Equilibrium and Non-Equilibrium Problem Solving

Everything so far now combines. Real problems have slopes, ropes over pulleys, blocks tied together, friction in one place and tension in another. The method does not change: one free-body diagram per object, component equations per diagram, plus constraint equations linking the accelerations. What changes is the bookkeeping, and bookkeeping is where marks are won and lost. This topic is the sprint's workshop: a reliable procedure, then the three standard machines — incline, Atwood pulley, connected blocks.

## Equilibrium versus non-equilibrium

**Equilibrium** means acceleration zero: ΣFx = 0 and ΣFy = 0 for each object. The object may be at rest or moving at constant velocity; the equations are the same. **Non-equilibrium** means ΣF = ma with a nonzero, and the direction of a must be stated or assumed. Many problems are secretly one or the other: "slides at constant speed" is equilibrium; "on the verge of slipping" is equilibrium with f_s = μ_s N; "released from rest, find acceleration" is non-equilibrium.

## The procedure

1. Draw one FBD per object. Label every force with agent and symbol.
2. Choose axes per object, ideally along each object's acceleration. Different objects may need different axes (one horizontal, one vertical, one along a slope).
3. Write ΣF = ma in components for each object.
4. Write constraints: inextensible rope means equal acceleration magnitudes along the rope; objects in contact share acceleration components; a block on a fixed slope accelerates parallel to the slope.
5. Count equations and unknowns. Solve symbolically first, numbers last. Symbolic answers reveal structure (mass ratios, g factors) and let you check limits.
6. Check: units, limiting cases (μ = 0, equal masses, θ = 0), sign interpretation, and whether assumptions (rope taut, block not slipping, staying on surface) survived the answer.

> **Misconception:** "Connected objects have the same forces on them because the rope connects them." Connected objects share a constraint on *acceleration* (same magnitude along an inextensible rope), not on forces. Tension is the same at both ends of an ideal rope, but each object also has its own weight, normal force, and friction, so their net forces and masses differ while accelerations match in magnitude. The Atwood machine below has one tension, two different net forces, and one shared acceleration magnitude. Confusing shared acceleration with shared force collapses every such problem.

## Worked example 1: block sliding down an incline with friction

A block slides down a slope of angle θ with kinetic friction coefficient μ_k. Find its acceleration. Then evaluate for θ = 30°, μ_k = 0.20.

Axes: x down the slope, y perpendicular out. FBD: weight mg (components mg sin θ along x, mg cos θ into slope), normal N along y, friction f_k = μ_k N up the slope.
ΣFy = N − mg cos θ = 0, so N = mg cos θ.
ΣFx = mg sin θ − μ_k mg cos θ = ma, so a = g(sin θ − μ_k cos θ).

Mass cancels — a heavy and light block with the same μ_k slide together. Numbers: a = 9.8 × (0.50 − 0.20 × 0.866) = 9.8 × 0.327 ≈ 3.2 m/s². Checks: μ_k = 0 gives a = g sin θ, the frictionless result; θ = 0 gives a = −μ_k g, meaning a block sliding on flat ground decelerates at μ_k g (sign says opposite the assumed down-slope direction, correct); sliding requires tan θ above μ_k, else the formula's negative sign warns the block would stop and static friction would take over. That last check — does the assumed regime hold? — is part of every friction problem.

## Worked example 2: Atwood machine

Two masses m1 and m2 hang from an ideal rope over an ideal pulley. Find acceleration and tension. Evaluate for m1 = 3.0 kg, m2 = 5.0 kg.

Assume m2 descends, m1 rises, shared acceleration magnitude a, one tension T.
For m2 (down positive): m2 g − T = m2 a.
For m1 (up positive): T − m1 g = m1 a.
Add the equations; T cancels: (m2 − m1)g = (m1 + m2)a, so a = (m2 − m1)/(m1 + m2) × g. Numbers: a = (2.0/8.0) × 9.8 ≈ 2.5 m/s². Tension from m1's equation: T = m1(g + a) = 3.0 × 12.3 ≈ 37 N. (Equivalently T = 2 m1 m2 g/(m1 + m2).)

Checks: equal masses give a = 0 and T = mg, equilibrium, correct. If m1 = 0, a = g and T = 0, free fall, correct. Tension 37 N lies between the two weights (29 N and 49 N): greater than the rising mass's weight (it must accelerate it up), less than the descending mass's weight (it must let it accelerate down). That bracketing is a fast sanity check for any pulley answer. Note the system view: treating both masses plus rope as one system, internal tension cancels and the net external force (m2 − m1)g accelerates total mass (m1 + m2) — the same result in one line, but it hides T, which you get afterward from one object's diagram.

## Worked example 3: block on table tied to hanging mass

A 4.0 kg block on a horizontal table (μ_k = 0.25) is tied by a rope over a pulley at the table's edge to a hanging 6.0 kg mass. Released from rest, find acceleration and tension.

Block (x toward pulley): T − f_k = m_block a, with N = m_block g, f_k = 0.25 × 39 = 9.8 N.
Hanging mass (down positive): m_h g − T = m_h a, i.e. 59 − T = 6.0a.
Add: 59 − 9.8 = (4.0 + 6.0)a, so a ≈ 4.9 m/s². Tension: T = 4.0 × 4.9 + 9.8 ≈ 29 N. Check from the hanging side: T = 59 − 6.0 × 4.9 = 59 − 29 = 29 N, consistent. Limiting case: no friction gives a = 59/10 = 5.9 m/s²; friction reduces it, sane. Also verify the regime: is the hanging weight enough to overcome maximum static friction and start motion? If μ_s were, say, 0.30, f_s,max = 12 N, far below 59 N, so yes, it starts. Always ask that question before using kinetic friction.

## Worked example 4: equilibrium with friction, two blocks

A 10 kg block on a 30° slope is tied by a rope parallel to the slope, over a pulley at the top, to a hanging 4.0 kg mass. μ_s = 0.40 between block and slope. Does the system stay at rest? If so, find friction force and direction.

Tension equals hanging weight if at rest: T = 39 N, pulling the block up the slope. Block along slope: component of weight down the slope mg sin 30° = 49 N; tension up 39 N; so friction must supply 10 N up the slope for equilibrium. Maximum static friction: μ_s N = 0.40 × mg cos 30° = 0.40 × 85 = 34 N. Required 10 N is below the maximum, so the system stays, friction 10 N up the slope. Check the direction logic: without friction the block would slide down (49 above 39), so friction acts up, opposing the tendency. If the hanging mass were 8.0 kg (T = 78 N), the tendency reverses, friction would act down the slope, and required friction 78 − 49 = 29 N, still below 34 N, so it would still hold — barely. Equilibrium problems with friction always have two steps: find required friction from ΣF = 0, then verify it does not exceed μ_s N.

## Exercises

Use g = 9.8 m/s². Solve symbolically where practical, then numerically, and state regime checks.

1. A block slides down a frictionless 37° slope (sin 37° ≈ 0.60). Find a. With μ_k = 0.30, find a again. What μ_k would make it slide at constant velocity?
2. Atwood machine with m1 = 2.0 kg and m2 = 6.0 kg. Find a and T, and verify T lies between the two weights.
3. A 5.0 kg block on a frictionless table is tied to a hanging 5.0 kg mass. Find a and T. Then add table friction μ_k = 0.20 and repeat.
4. A 20 kg crate on a flat floor (μ_s = 0.45, μ_k = 0.35) is pulled by a horizontal rope with tension 100 N. Does it move? If the tension is 120 N, find the acceleration.
5. Two blocks, 3.0 kg and 7.0 kg, sit on a frictionless floor tied together by a rope; a horizontal force of 50 N pulls the 7.0 kg block forward (rope behind it pulling the 3.0 kg block). Find the shared acceleration and the rope tension. Then reverse: pull the 3.0 kg block with 50 N, rope pulling the 7.0 kg block; find tension now and explain the difference.
6. A 6.0 kg block on a 30° slope (μ_k = 0.10) is tied over a pulley at the top to a hanging 6.0 kg mass; rope parallel to slope. The block slides up the slope. Find a and T. (Decide signs from the diagram; state which way friction points.)
7. A 12 kg sign hangs from two cables at 60° and 30° from horizontal on left and right (asymmetric). Write the equilibrium equations and solve for both tensions.
8. A 1,000 kg elevator cab plus load is raised by a cable; counterweight 800 kg hangs on the other side of the pulley. Ignore friction. Find acceleration if released, and cable tension. Why do real elevators use counterweights near the cab's typical loaded mass?

## Solutions

1. Frictionless: a = g sin 37° ≈ 5.9 m/s². With friction: a = g(sin 37° − μ_k cos 37°) = 9.8 × (0.60 − 0.30 × 0.80) = 9.8 × 0.36 ≈ 3.5 m/s². Constant velocity needs μ_k = tan 37° ≈ 0.75.
2. a = (6.0 − 2.0)/(8.0) × 9.8 = 4.9 m/s². T = m1(g + a) = 2.0 × 14.7 = 29 N, between weights 20 N and 59 N. Check via T = 2m1m2g/(m1+m2) = 2 × 12 × 9.8/8 = 29 N.
3. Frictionless: a = m_h g/(m_block + m_h) = 49/10 = 4.9 m/s²; T = m_block a = 25 N. With friction f_k = 0.20 × 49 = 9.8 N: a = (49 − 9.8)/10 ≈ 3.9 m/s²; T = 5.0 × 3.9 + 9.8 ≈ 29 N. Friction raises tension here because the block needs more pull to accelerate against friction, while the hanging mass accelerates less.
4. N = 196 N; f_s,max = 0.45 × 196 = 88 N. Tension 100 N exceeds it, so it moves: f_k = 0.35 × 196 = 69 N; net = 31 N; a ≈ 1.6 m/s². At 120 N: net = 51 N, a ≈ 2.6 m/s². (First part's trap: 100 N looks modest but already exceeds the static limit.)
5. Shared a = 50/10 = 5.0 m/s² either way (system view). Pulling the 7 kg block: tension accelerates only the 3 kg block, T = 3.0 × 5.0 = 15 N. Pulling the 3 kg block: tension accelerates the 7 kg block, T = 7.0 × 5.0 = 35 N. Same total force and acceleration, different internal tension — why towing arrangements and train coupling order matter for rope loads.
6. Block up-slope positive: T − mg sin 30° − f_k = ma. N = mg cos 30° = 51 N; f_k = 0.10 × 51 = 5.1 N, pointing down-slope (opposing upward slide). Hanging mass down positive: mg − T = ma, i.e. 59 − T = 6.0a. Block: T − 29 − 5.1 = 6.0a. Add: 59 − 34 = 12a, a ≈ 2.1 m/s². T = 59 − 6.0 × 2.1 ≈ 47 N. Check block side: 47 − 34 = 13 ≈ 6.0 × 2.1, consistent.
7. Weight 118 N. Let T1 be the 60° cable, T2 the 30° cable. Horizontal: T1 cos 60° = T2 cos 30°, so 0.50 T1 = 0.866 T2. Vertical: T1 sin 60° + T2 sin 30° = 118, i.e. 0.866 T1 + 0.50 T2 = 118. From the first, T1 = 1.73 T2. Substituting: 0.866 × 1.73 T2 + 0.50 T2 = 1.50 T2 + 0.50 T2 = 2.0 T2 = 118, so T2 = 59 N and T1 = 102 N. The steeper cable carries more, as intuition suggests.
8. Net external force = (1,000 − 800)g = 1,960 N; total mass 1,800 kg; a ≈ 1.1 m/s² (cab descending if released, since cab side is heavier; motor normally controls this). Tension: from counterweight side, T = 800 × (g + a) if counterweight rises... carefully: cab descends accelerating down, counterweight rises accelerating up, T = m_cw(g + a) = 800 × 10.9 ≈ 8,700 N. Counterweights balance most of the cab's weight so the motor only supplies the difference plus acceleration forces, saving energy and motor size; sizing near typical load keeps the imbalance small in both directions.

## Essay prompts

1. Describe your full procedure for a two-object problem with a pulley, in order, and mark the two steps where most errors enter. Why solve symbolically before substituting numbers?
2. "The tension is the same throughout the rope, so both objects feel the same net force." Refute with the Atwood machine numbers, distinguishing tension, net force, and shared acceleration.
3. Equilibrium with static friction requires a two-step check (required friction, then comparison with μ_s N). Give a practical structure or machine where skipping the second step would be dangerous, and explain the failure that follows.

## Summary

One FBD per object, component equations per object, constraint equations between objects, symbolic solution, then checks: units, limits, signs, and regime (slipping or not, rope taut or slack). Incline acceleration is g(sin θ − μ_k cos θ); Atwood acceleration is (m2 − m1)g/(m1 + m2) with tension between the two weights; connected blocks share acceleration magnitude, not net force.

**What you can now do:** solve incline, Atwood, table-and-hanging-mass, and towed-block problems; test equilibrium with friction in two steps; use system view and single-object view together and know what each hides.

**Forward link:** mech-work-energy (next sprint) repackages these force problems into energy accounting, often shorter; mech-momentum-collisions does the same for impacts. The FBD discipline here is the foundation both stand on.
