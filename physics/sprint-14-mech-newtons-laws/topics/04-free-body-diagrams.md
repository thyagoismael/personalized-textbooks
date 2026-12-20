# 4. Free-Body Diagrams

Most errors in dynamics are not algebra errors. They are inventory errors: a force forgotten, a force invented, a force drawn on the wrong object, a direction guessed from the motion instead of from the interaction. The **free-body diagram** (FBD) is the discipline that prevents this. It is a drawing of one chosen object, isolated, with arrows for every force exerted *on it* by other objects, and nothing else.

Engineers do the same thing at larger scale: isolate a beam, a joint, a vehicle, list every load on it, and only then write equations. The diagram is not decoration. It is where the physics is decided; the algebra afterward is bookkeeping.

## The procedure

1. **Choose the system.** One object, or a group treated as one. Draw it as a box or a dot. Everything else is "the environment."
2. **List interactions.** For each thing touching or acting at a distance on the system, name the force in "X on Y" form: Earth on crate (gravity), floor on crate (normal and possibly friction), rope on crate (tension), hand on crate (push), air on crate (drag). If you cannot name X, do not draw the arrow.
3. **Draw arrows from the object**, in the direction of each force, roughly to scale. Label each with a symbol: mg, N, T, f, F.
4. **Choose axes** and mark them. Align one axis with the acceleration if you know it. On a slope, axes along and perpendicular to the slope usually win.
5. **Write component equations**: ΣFx = max and ΣFy = may, reading signs off the diagram. Then solve.

Two rules protect you. First, never draw forces the object exerts on others; those belong on other diagrams (Topic 3). Second, never draw "ma" or "the force of motion" as an arrow. Acceleration is the result, written beside the diagram, not a force in it.

> **Misconception:** "A moving object must have a force arrow in its direction of motion, and a thrown ball carries an upward force that runs out at the top." A ball in flight (ignoring air) has exactly one force on it: gravity, downward, the whole way up, at the top, and down. It moves up initially because it was thrown with upward velocity, not because an upward force sustains it. Drawing a "motion force" invents an interaction with no agent, and every equation after that is wrong. If the arrow has no X in "X on Y", erase it.

## A catalog of forces you will meet

| Force | Agent | Direction |
|---|---|---|
| Weight mg | Earth | Straight down |
| Normal N | Surface | Perpendicular to surface, pushing |
| Friction f | Surface | Parallel to surface, opposing slipping or its tendency |
| Tension T | Rope/cable | Along rope, away from object |
| Push/pull F | Hand, engine via contact, spring | As applied |
| Drag D | Air/fluid | Opposite velocity through fluid |

That table, plus gravity, covers this sprint. Later sprints add spring forces, buoyancy, and electromagnetic forces, but the procedure does not change.

## Worked example 1: crate pulled at an angle

A 15 kg crate on a floor is pulled by a rope at 30° above horizontal with tension 90 N. Friction is 25 N. Draw the FBD in words and write the equations.

System: crate. Interactions: Earth (weight 147 N down), floor (normal N up, friction 25 N backward), rope (90 N at 30°). Axes: x horizontal forward, y vertical up. Components: Tx = 90 cos 30° ≈ 78 N, Ty = 90 sin 30° = 45 N.

ΣFx = 78 − 25 = 53 N = m ax, so ax = 53/15 ≈ 3.5 m/s².
ΣFy = N + 45 − 147 = 0 (ay = 0, crate stays on floor), so N = 102 N.

Check: N is less than the weight because the rope lifts partly, as in Topic 2. If the rope angle were 90° (lifting straight up with 90 N), N would be 57 N and ax would be friction-only backward if it were sliding — the diagram would show that immediately, which is the point of drawing before computing.

## Worked example 2: hanging sign, two cables

A shop sign of mass 12 kg hangs from two cables, each making 45° with the horizontal, symmetric. Find the tension in each cable.

System: sign. Forces: weight 118 N down, two tensions T at 45° up-left and up-right. By symmetry the horizontal components cancel; the sign is at rest, so ΣF = 0. Vertically: 2T sin 45° = 118 N, so T = 118/(2 × 0.707) ≈ 83 N. Check the limiting case: if the cables were nearly horizontal, sin of a small angle is tiny and T explodes — a cable cannot hold a load sideways without enormous tension. This is why clotheslines sag and why crane cables are kept steep. The diagram plus ΣFy = 0 contains the whole story.

## Worked example 3: block on a slope, axes along the slope

A 5.0 kg block rests on a 30° slope. It is on the verge of sliding but still at rest. Find the normal force and friction force.

Choose x down the slope, y perpendicular out of the slope. Weight mg = 49 N straight down resolves into components: along slope, mg sin 30° = 24.5 N (pulling it down); into slope, mg cos 30° ≈ 42 N. The block does not accelerate perpendicular to the slope, so ΣFy = 0 gives N = 42 N. It is at rest along the slope too, so ΣFx = 0 gives friction f = 24.5 N up the slope. Check: N is less than mg, as it must be on a slope; at 0° slope, N = mg and f = 0, correct; at 90° (a wall), N = 0 and the block free-falls, correct. Note the geometry identity worth memorizing: weight component along slope is mg sin θ, into slope is mg cos θ. Mixing up sin and cos here is the most common slope error; the limiting cases θ = 0 and θ = 90° catch it every time.

## Signs, and what "negative" means

A negative answer is information, not failure. If you assumed friction acts up the slope and solve f = −10 N, friction actually acts down the slope with magnitude 10 N — your assumed direction was wrong, the physics is fine. The same holds for acceleration and tension (negative tension means a rope would have to push, which it cannot; the rope goes slack and the model changes). State the interpretation in words; do not just report the number.

## Exercises

For each: name the system, list forces in "X on Y" form, choose axes, write ΣFx = max and ΣFy = may, then solve. Use g = 9.8 m/s².

1. A 8.0 kg box sits on a flat floor. A horizontal push of 20 N is applied and the box does not move. List all forces, find N and the friction force, and state the acceleration.
2. A 3.0 kg lamp hangs from a single vertical cable, at rest. Find the tension. Then the lamp is raised at constant velocity; does the tension change? Then it accelerates upward at 1.5 m/s²; find the tension now.
3. A 10 kg sled is pulled horizontally with 60 N; friction is 20 N. Write both component equations and find a and N.
4. A 6.0 kg block on a 37° slope (sin 37° ≈ 0.60, cos 37° ≈ 0.80) slides down with friction 15 N up the slope. Using slope axes, find N and the acceleration down the slope.
5. A picture of mass 2.0 kg hangs from a wire over a nail, the two wire segments each at 60° from horizontal. Find the tension in the wire.
6. A 50 kg crate is pushed across a floor at constant velocity by a 150 N horizontal push. Find friction and N. Then the push increases to 250 N while friction stays 150 N; find the acceleration.
7. A ball of mass 0.20 kg is thrown upward; ignore air. Draw (describe) its FBD at three moments: rising, at the top, falling. Find its acceleration at each moment.
8. A 4.0 kg block is pressed against a vertical wall by a horizontal push of 100 N and stays at rest. Friction from the wall acts upward. List forces, find N (horizontal) and friction, and state what friction must at least be able to provide.

## Solutions

1. Forces: Earth on box (78 N down), floor on box (N up, friction horizontal), hand on box (20 N). ΣFy = 0 gives N = 78 N. ΣFx = 0 (at rest) gives friction = 20 N opposing the push. a = 0. Static friction matches the push, up to its limit (Topic 6).
2. At rest: T − mg = 0, T = 29 N. Constant velocity: still ΣF = 0, T = 29 N unchanged. Accelerating up: T − 29 = 3.0 × 1.5 = 4.5, so T = 34 N. Tension exceeds weight only when accelerating upward.
3. ΣFx = 60 − 20 = 40 = 10a, so a = 4.0 m/s². ΣFy = N − 98 = 0, N = 98 N.
4. Weight 59 N. Into slope: mg cos 37° = 47 N, so N = 47 N. Along slope: mg sin 37° − 15 = 35 − 15 = 20 N = 6.0a, so a ≈ 3.4 m/s² down the slope. Check: without friction a would be g sin 37° = 5.9 m/s²; friction reduces it, sane.
5. Weight 20 N. Vertically: 2T sin 60° = 20, T = 20/(2 × 0.866) ≈ 11 N. Steeper wire, less tension than the 45° sign example, as expected.
6. Constant velocity: ΣF = 0, friction = 150 N, N = 490 N. With 250 N push: ΣFx = 100 N, a = 100/50 = 2.0 m/s².
7. Identical FBD all three times: one arrow, gravity 2.0 N down. Acceleration 9.8 m/s² down at rising, top, and falling. Velocity changes sign; force and acceleration do not.
8. Forces: Earth on block (39 N down), hand on block (100 N into wall), wall on block (N outward, friction up). ΣFx = 0 gives N = 100 N. ΣFy = 0 gives friction = 39 N up. Static friction must be able to reach 39 N given N = 100 N, i.e. the surfaces need a friction coefficient of at least 0.39 (Topic 6).

## Essay prompts

1. Explain why the free-body diagram must be drawn before equations, using one error that algebra alone would not catch. What does "if you cannot name the agent, erase the arrow" protect against?
2. On a slope, why are axes along and perpendicular to the slope usually better than horizontal/vertical? When would horizontal/vertical be better? Answer in terms of which quantities become zero or simple.
3. A negative friction or tension comes out of your equations. Explain what each means physically, and why reporting the bare negative number without interpretation is incomplete work.

## Summary

Isolate one system, list every force on it by agent, draw arrows, choose axes (often along the acceleration or the slope), then write ΣFx = max and ΣFy = may. Weight resolves on a slope as mg sin θ along and mg cos θ into the surface. No agent, no arrow; no "ma" arrow ever.

**What you can now do:** build a correct FBD for pushes, pulls, hanging loads, slopes, and wall-pressed blocks; write component equations from the diagram; interpret negative results.

**Forward link:** Topics 5–7 fill in the force catalog (normal, tension, friction, drag) with rules for each arrow's magnitude. Topic 8 chains several FBDs together for connected bodies.
