# 6. Friction: Static and Kinetic

Try to slide a heavy wardrobe across a wooden floor. You push gently: nothing. Push harder: still nothing, and the wardrobe pushes back exactly as hard as you push. Push harder still: it breaks free with a jerk, and once moving it takes noticeably less force to keep it sliding than it took to start. That whole story — a force that matches you up to a limit, then drops to a smaller steady value — is friction, and it is the force that makes walking, driving, braking, and holding a pen possible.

## Two regimes

**Static friction** acts between surfaces that are not sliding relative to each other. It adjusts to prevent slipping, taking any value from zero up to a maximum:

f_s ≤ μ_s N

where N is the normal force and **μ_s**, the coefficient of static friction, is a dimensionless number depending on the pair of surfaces (roughly 0.1 for ice on steel, 0.5 for wood on wood, up to about 1 for rubber on dry asphalt). The inequality is the whole point: static friction is usually *less* than μ_s N, equal only at the verge of slipping. Its direction opposes the *tendency* to slip: push the wardrobe right, friction points left; a block on a slope tends to slide down, friction points up; a car's driven tires tend to spin backward against the road, so friction points forward and drives the car.

**Kinetic friction** acts while surfaces slide. Its magnitude is approximately constant:

f_k = μ_k N

with μ_k, the coefficient of kinetic friction, typically smaller than μ_s for the same surfaces. Direction opposes the actual sliding. The drop from μ_s to μ_k is why the wardrobe jerks free and why a locked, skidding tire brakes worse than a rolling tire at the edge of slipping — the fact ABS brakes exploit by preventing lockup.

> **Misconception:** "Friction always equals μN and always opposes motion." Both halves are wrong. Static friction equals μ_s N only at the point of slipping; below that it equals whatever is needed to prevent slipping, including zero. And friction opposes *relative slipping at the contact*, not motion of the object: friction from the road is what accelerates a car forward and what accelerates a walker forward. A crate on an accelerating truck bed is carried forward by static friction. If friction simply opposed motion, none of that could happen.

These are empirical rules, not exact laws. Real friction depends on temperature, contamination, wear, and speed in complicated ways, and μ values are measured, not derived. Within this sprint, treat μ_s and μ_k as given constants and the two formulas above as the model. Note also what the model says friction does *not* depend on: contact area (a wide tire and narrow tire with the same N and μ have the same limiting friction in this model; real tires deviate) and, for kinetic friction, sliding speed.

## Worked example 1: will it move?

A 30 kg crate sits on a floor, μ_s = 0.40, μ_k = 0.30. A horizontal push of 100 N is applied. Then the push is increased to 150 N. Analyze both.

N = mg = 294 N. Maximum static friction: μ_s N = 0.40 × 294 ≈ 118 N. A 100 N push is below the limit, so the crate does not move; static friction is exactly 100 N, acceleration zero. Check: friction is not 118 N here — the inequality matters.

With 150 N, the push exceeds 118 N, so the crate slips. Now kinetic friction applies: f_k = 0.30 × 294 ≈ 88 N. Net force = 150 − 88 = 62 N, acceleration = 62/30 ≈ 2.1 m/s². Note the jump: just before slipping, net force was zero; just after, with the same push barely above the limit, friction drops to 88 N and the crate accelerates noticeably. That discontinuity is the jerk you feel.

## Worked example 2: braking distance

A car travels at 20 m/s (72 km/h) on dry asphalt, μ_s = 0.70 between tires and road. Braking at the limit of static friction (wheels rolling, not locked), find the maximum deceleration and the stopping distance. Repeat for a wet road, μ_s = 0.35.

Maximum friction force = μ_s N = μ_s mg, so maximum deceleration a = μ_s g, independent of the car's mass. Dry: a = 0.70 × 9.8 ≈ 6.9 m/s². Stopping distance from v² = 2aΔx: Δx = 400/(2 × 6.9) ≈ 29 m. Wet: a ≈ 3.4 m/s², Δx ≈ 58 m — double. Check the scaling: distance goes as v², so at 40 m/s the dry distance would be about 116 m, four times, not two. Speed is expensive in braking distance, and mass cancels: a loaded truck and a small car with the same tires and road have, in this model, the same limiting deceleration. Real trucks brake worse for other reasons (brake heating, load distribution), not because friction "cannot hold" their mass.

## Worked example 3: angle of repose

A block rests on a slope that is slowly tilted until the block slips at angle θ. Show that tan θ = μ_s, and find θ for μ_s = 0.50.

From Topic 4: along the slope, friction balances mg sin θ; perpendicular, N = mg cos θ. At the verge of slipping, f_s = μ_s N, so mg sin θ = μ_s mg cos θ, giving tan θ = μ_s. For μ_s = 0.50, θ = arctan 0.50 ≈ 27°. This **angle of repose** is how μ_s is measured for piles of sand, grain, and gravel: the steepest slope the pile holds. Check limits: μ_s = 0 gives θ = 0 (any tilt slides), large μ_s gives θ near 90°, both sensible.

## Rolling, and a warning about direction

A rolling wheel's contact point is instantaneously at rest relative to the road, so the relevant friction is static, and ideally small energy is lost. **Rolling resistance** — from tire deformation and surface give — is a separate, smaller effect, modeled as its own coefficient. Keep the categories straight: static (no slipping, f ≤ μ_s N, direction against slip tendency), kinetic (sliding, f = μ_k N, direction against sliding), rolling resistance (small drag-like loss). Most errors come from applying f = μN where the inequality case holds, or pointing friction against velocity when the contact is not slipping that way.

## Exercises

Use g = 9.8 m/s².

1. A 10 kg box on a floor, μ_s = 0.50, μ_k = 0.35. Find the maximum static friction and the kinetic friction. A push of 30 N is applied; does it move, and what is friction? A push of 60 N; find the acceleration.
2. A 1,500 kg car brakes at the static-friction limit on a road with μ_s = 0.60, from 25 m/s. Find the deceleration, stopping distance, and stopping time. How do the answers change if the car's mass doubles?
3. A block on a slope slips when the slope reaches 20°. Find μ_s. If μ_k = 0.25, find the block's acceleration sliding down a 30° slope.
4. A 20 kg crate is pulled by a rope at 30° above horizontal with tension 100 N; μ_k = 0.30 and it is already sliding. Find N, friction, and acceleration. Compare with a horizontal pull of 100 N.
5. A 5.0 kg block is pressed against a vertical wall with a horizontal push of 120 N; μ_s = 0.50. Does it stay? What is the actual friction force? What minimum push would hold it?
6. A truck bed carries a 40 kg crate, μ_s = 0.40 between crate and bed. What is the truck's maximum acceleration before the crate slides? Which direction does friction on the crate point while the truck accelerates forward, and what does friction do to the crate?
7. A hockey puck (μ_k = 0.10 on ice) slides at 12 m/s. Find its deceleration, stopping distance, and stopping time.
8. A 2.0 kg book is held against a wall by a hand pushing horizontally; μ_s = 0.60. The hand pushes with 50 N. Find friction and state whether the book slips. A student says friction must be μ_s N = 30 N; correct the student.

## Solutions

1. N = 98 N. f_s,max = 49 N; f_k = 34 N. A 30 N push does not move it; friction = 30 N. A 60 N push exceeds 49 N, so it slides: net = 60 − 34 = 26 N, a = 2.6 m/s².
2. a = μ_s g = 5.9 m/s². Distance = 625/(2 × 5.9) ≈ 53 m. Time = 25/5.9 ≈ 4.2 s. Doubling mass changes nothing in this model: friction force doubles with N, and so does the mass it must decelerate.
3. μ_s = tan 20° ≈ 0.36. On 30°: a = g(sin 30° − μ_k cos 30°) = 9.8 × (0.50 − 0.25 × 0.866) = 9.8 × 0.283 ≈ 2.8 m/s² down the slope.
4. Ty = 50 N lifts: N = 196 − 50 = 146 N. Friction = 0.30 × 146 ≈ 44 N. Tx = 87 N; net = 87 − 44 = 43 N; a ≈ 2.2 m/s². Horizontal pull: N = 196 N, friction = 59 N, net = 41 N, a ≈ 2.0 m/s². The angled pull wins slightly here because reducing friction outweighs losing forward component — but only slightly, and the balance depends on μ_k and angle.
5. N = 120 N (horizontal). f_s,max = 0.50 × 120 = 60 N, which exceeds weight 49 N, so it stays; actual friction = 49 N upward, matching weight. Minimum push: need μ_s N = 49, so N = 98 N of push.
6. Friction must accelerate the crate with the truck: f = ma, with f ≤ μ_s mg, so a_max = μ_s g = 3.9 m/s². Friction on the crate points forward, in the direction of the truck's acceleration; it is the force that accelerates the crate. The crate tends to slip backward relative to the bed, and friction opposes that tendency.
7. a = μ_k g = 0.98 m/s². Distance = 144/(2 × 0.98) ≈ 73 m. Time = 12/0.98 ≈ 12 s. Low μ_k means long slides; that is the game of hockey in one line.
8. N = 50 N; f_s,max = 30 N, exceeding weight 20 N, so the book stays and friction = 20 N upward. The student used the maximum where the actual value is set by equilibrium: static friction takes only what is needed, up to μ_s N.

## Essay prompts

1. Explain to a new driver why braking distance quadruples when speed doubles, why wet roads double it again, and why ABS (preventing wheel lockup) shortens stops. Use μ_s, μ_k, and v² explicitly.
2. "Friction opposes motion and wastes energy, so a frictionless world would be better." Give three everyday actions that become impossible without friction, and explain the direction of friction in each.
3. The friction model says limiting friction is independent of contact area. Racing tires are wide anyway. Reconcile: what does the simple model leave out, and when is it still good enough for engineering estimates?

## Summary

Static friction adjusts up to f_s ≤ μ_s N, opposing slip tendency; kinetic friction is f_k = μ_k N, opposing sliding, usually with μ_k below μ_s. Maximum braking or driving acceleration on a flat road is μ_s g, independent of mass. A block slips on a slope when tan θ = μ_s. Always find N first; friction is proportional to it, not automatically to weight.

**What you can now do:** decide whether an object slips; compute friction in both regimes; estimate braking distances; find μ_s from a slip angle; point friction correctly for driven wheels and carried loads.

**Forward link:** Topic 7 adds the other great resistive force, drag, which unlike friction grows with speed. Topic 8 combines friction with inclines and pulleys. Later, mech-work-energy counts friction's energy cost.
