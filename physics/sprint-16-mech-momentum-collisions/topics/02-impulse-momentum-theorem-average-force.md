# 2. The Impulse-Momentum Theorem and Average Force

Drop an egg onto concrete and it breaks; drop it onto a thick foam pad and it may survive. The egg's momentum change is the same in both cases: it arrives with momentum m**v** downward and ends at rest. What changes is the time over which that momentum is removed, and therefore the force. This single idea — same momentum change, longer time, smaller force — explains airbags, seat belts, crumple zones, bent knees on landing, and why a boxer "rides" a punch. It is formalised by the impulse-momentum theorem.

## Derivation from Newton's second law

Newton's second law in its general form says net force equals rate of change of momentum:

**F**_net = d**p**/dt.

For constant mass this reduces to **F** = m**a**, since d(m**v**)/dt = m d**v**/dt. Integrate both sides over a time interval from t₁ to t₂:

∫ **F**_net dt = Δ**p** = **p**₂ − **p**₁.

The left side is the net impulse **J**_net. So:

**J**_net = Δ**p**.

This is the **impulse-momentum theorem**: the net impulse on an object equals its change in momentum. It is not a new law; it is Newton's second law integrated over time, just as the work-energy theorem (previous sprint) is Newton's second law integrated over distance. Time-integration gives momentum; distance-integration gives energy. Choosing the right integration is choosing the right tool: if you know times and forces, use impulse; if you know distances and forces, use work.

Two warnings. First, **J**_net includes every force: gravity, normal force, friction, applied pushes. Forgetting gravity during a bounce is a classic error when contact time is not tiny. Second, Δ**p** is final minus initial, vectorially. A ball bouncing off a wall reverses momentum, so |Δ**p**| is roughly twice the incoming |**p**|, not zero. Direction reversal is a large change.

## Average force

Real collision forces spike and fall. The **average force** over an interval Δt is defined as the constant force that would deliver the same impulse:

**F**_avg = **J**/Δt = Δ**p**/Δt.

Graphically, F_avg is the height of a rectangle with the same area as the actual F–t curve. Peak force is typically 1.5 to 2 times the average for smooth pulses (for a triangular pulse, peak = 2 × average; for a half-sine pulse, peak ≈ 1.57 × average). When a problem asks for "the force" in a collision and gives a contact time, it almost always means average force, because the detailed pulse shape is unknown. Say so explicitly in your answer: "average force, assuming the given Δt."

The practical lever is Δt. For a fixed Δ**p**, doubling contact time halves average force. Crumple zones extend a car's stopping time from perhaps 0.02 s (rigid) to 0.10 s or more; airbags extend the occupant's stopping time further and spread force over area, reducing pressure too. Conversely, a hammer wants the opposite: short contact, huge peak force, to drive a nail. Same theorem, opposite design goals.

## Worked example 1: catching a ball

A 0.15 kg ball arrives horizontally at 30 m/s. A fielder catches it, bringing it to rest in 0.050 s by letting his hands move back. Find the average force on the ball, and compare with a stiff catch in 0.0050 s. Take +x as the ball's initial direction. Δp = 0 − (0.15)(30) = −4.5 kg·m/s. F_avg = Δp/Δt = −4.5/0.050 = −90 N. The minus sign means the force on the ball opposes its motion; magnitude 90 N, about 60 times the ball's weight (1.5 N), spread over the glove. Stiff catch: F_avg = −4.5/0.0050 = −900 N. Same impulse, ten times the force. Check units: (kg·m/s)/s = kg·m/s² = N. Limiting case: as Δt grows, F_avg shrinks toward zero, but the hands must travel farther while decelerating the ball — there is a distance budget, which is why catching technique uses arm and body motion. Impulse thinking and work thinking meet here: longer time usually means longer distance too.

## Worked example 2: bounce with gravity included

A 0.50 kg ball falls, hits the floor at 8.0 m/s downward, and rebounds at 6.0 m/s upward. Contact lasts 0.020 s. Find the average force exerted by the floor. Take upward as positive. p₁ = −4.0 kg·m/s, p₂ = +3.0 kg·m/s, Δp = +7.0 kg·m/s. Net impulse needed: J_net = 7.0 N·s upward. Two forces act during contact: floor normal N upward and weight mg = 4.9 N downward. J_net = (N_avg − mg)Δt, so N_avg = J_net/Δt + mg = 7.0/0.020 + 4.9 = 350 + 4.9 ≈ 355 N. Gravity contributes only about 1.4% here because contact is brief and forces are large. That justifies the common approximation of neglecting weight during short collisions — but it is an approximation to check, not a law. If contact lasted 0.50 s (a soft trampoline), the weight term would matter much more. Also note Δp = 7.0, larger than either |p₁| or |p₂| alone, because of the reversal.

> **Misconception:** "If an object ends at rest, the impulse was small," or "a bounce involves less impulse than a stop because the ball keeps moving." Both wrong. Impulse equals Δ**p**, and reversal makes Δ**p** large. Stopping a ball from 30 m/s needs impulse magnitude 4.5 N·s in Example 1; bouncing it back at 30 m/s would need 9.0 N·s, double. A wall that returns your ball pushes you twice as hard, in impulse terms, as a net that merely stops it. Always compute p₂ − p₁ with signs; never subtract speeds blindly.

## Choosing impulse vs work-energy

A quick decision rule. Given force and time, or asking for force from a stopping time: impulse-momentum. Given force and distance, or asking for stopping distance: work-energy. Given neither time nor distance but a collision between free objects: conservation of momentum (Topic 3). Many real problems chain them: use momentum conservation to find speed just after a crash, then work-energy (friction distance) to find skid length, as accident reconstruction does.

Also note what average force hides: injury and material failure often depend on peak force and on pressure (force per area), not only on average force. A seat belt and an airbag can deliver similar impulse with very different peak pressures on the chest. Report average force as average; do not pretend it is the maximum.

## Exercises

1. A 2.0 kg cart moving at 5.0 m/s is stopped by a constant force in 0.25 s. Find impulse and average force.
2. A 60 kg person lands from a jump with downward speed 4.0 m/s and stops in 0.10 s (bent knees) versus 0.020 s (stiff legs). Find average net force in each case, and average floor force including weight (g = 9.8 m/s²).
3. A 0.20 kg puck slides at 12 m/s, hits a wall, rebounds at 9.0 m/s. Contact 0.010 s. Find Δp and average wall force.
4. A force acts on a 3.0 kg object initially at rest: F = 30 N for 0.20 s, then F = −10 N for 0.30 s (one dimension). Find final momentum and speed.
5. A 1000 kg car at 15 m/s stops in a crash. Compare average force for stopping times 0.050 s and 0.15 s. Express each as a multiple of the car's weight.
6. A tennis ball, 0.058 kg, approaches at 25 m/s and leaves at 35 m/s in the opposite direction after racket contact of 0.0050 s. Find impulse magnitude and average force.
7. A 5.0 kg box slides at 4.0 m/s; friction force 10 N opposes motion. How long until it stops, using impulse reasoning? Check with acceleration.
8. Rain falls at 9.0 m/s onto a roof at a rate of 0.50 kg/s and stops (no splash upward). What average force does the rain exert on the roof? (Think: momentum delivered per second.)

## Solutions

1. Δp = 0 − 10 = −10 N·s. F_avg = −10/0.25 = −40 N; magnitude 40 N opposing motion.
2. Δp = 0 − (60)(−4.0) with upward positive: p₁ = −240, Δp = +240 N·s. Bent: F_net,avg = 240/0.10 = 2400 N up; floor force = 2400 + mg = 2400 + 588 ≈ 2990 N, about 5.1 times weight. Stiff: F_net,avg = 240/0.020 = 12,000 N; floor ≈ 12,588 N, about 21 times weight. Knees are force reducers.
3. Take rebound direction positive: p₁ = −2.4, p₂ = +1.8, Δp = +4.2 N·s. F_avg = 4.2/0.010 = 420 N.
4. J = 30(0.20) + (−10)(0.30) = 6 − 3 = 3.0 N·s. Final p = 3.0 kg·m/s, v = 1.0 m/s in the first force's direction.
5. Δp magnitude = 15,000 N·s. At 0.050 s: F_avg = 300,000 N; weight = 9800 N; ratio ≈ 31. At 0.15 s: F_avg = 100,000 N; ratio ≈ 10. Tripling time cuts force by three. Occupant restraints then manage the occupant's own Δp over the longest available time and distance.
6. Δp magnitude = 0.058 × (35 + 25) = 0.058 × 60 = 3.48 N·s. F_avg = 3.48/0.0050 = 696 N ≈ 700 N.
7. Initial p = 20 kg·m/s. Friction impulse rate 10 N·s per second, so t = 20/10 = 2.0 s. Check: a = F/m = 2.0 m/s², Δv = 4.0 m/s needs 2.0 s. Same answer, as it must be.
8. Each second, 0.50 kg arrives with momentum 0.50 × 9.0 = 4.5 kg·m/s downward and leaves with zero vertical momentum, so Δp per second is 4.5 N·s upward on the rain; by Newton's third law the rain pushes down on the roof with average force 4.5 N. This "momentum flux" idea returns with rockets and fluid jets in Topic 8.

## Essay prompts

1. Explain crumple zones and airbags to a sceptical driver who says "a stronger, stiffer car must be safer." Use Δp, Δt, and peak versus average force.
2. Why does bouncing a ball off a wall require more impulse than catching it at the same incoming speed? What would a wall that absorbs the ball and drops it at its base do, impulse-wise?
3. A problem gives you a stopping force and asks for stopping distance; another gives stopping time and asks for force. Explain which theorem you use in each case and why the other theorem cannot answer directly.

## Summary

Net impulse equals momentum change: ∫**F**_net dt = Δ**p**. Average force is Δ**p**/Δt; for fixed Δ**p**, longer contact time means smaller force. Include all forces, respect signs, and remember reversal doubles the change.

**What you can now do:** find average collision forces from times, design reasoning for padding and crumple zones, and choose between impulse and work-energy methods.

**Forward:** Topic 3 removes external impulse entirely and gets conservation of momentum, the workhorse for collisions; impulse flux returns in rockets (Topic 8).
