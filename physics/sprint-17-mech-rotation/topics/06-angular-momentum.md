# 6. Angular momentum and its conservation

A skater pulls in her arms and spins faster, with no push from anyone. A collapsing star spins up into a pulsar. A bicycle stays upright partly because its wheels resist having their axes tipped. One quantity governs all three: **angular momentum**. It is conserved when no external torque acts, and that conservation law is as fundamental as momentum and energy conservation — it comes from the rotational symmetry of space itself.

## 6.1 Definition: L = Iω, and L = r × p

For a rigid body about a fixed axis, angular momentum is L = Iω, in kg·m²/s. For a point particle, L = r × p, position cross momentum, with magnitude r p sin φ where φ is the angle between r and p. A particle moving in a straight line past a point still has angular momentum about that point, equal to momentum times the perpendicular distance from the point to the line of motion. That distance is called the impact parameter. Nothing needs to be going in circles for L to exist; L measures how much motion "goes around" the chosen point.

Direction follows the right-hand rule, along the axis. L is a vector, and that will matter in Topic 8: changing L's direction requires torque even if its size never changes.

Worked check. A 0.20 kg ball moves at 10 m/s in a straight line passing 0.30 m from a pivot point. L = m v d = 0.20 × 10 × 0.30 = 0.60 kg·m²/s about that point. If instead the ball were glued to a light rod of length 0.30 m rotating about the pivot at the same speed, I = mr² = 0.018, ω = v/r = 33 rad/s, L = Iω = 0.60. Same L. The two definitions agree, as they must.

> **Misconception:** "Angular momentum only applies to things rotating about their own centre." No. L is defined about any chosen point or axis, for any motion. A planet orbiting the Sun, a car rounding a corner, a bullet flying past a post — all carry angular momentum about suitable points, and conservation about those points is a working tool, not a curiosity.

## 6.2 The general law: τ = dL/dt

Net external torque equals the rate of change of angular momentum: τ_net = dL/dt. This is the true rotational Newton's second law. τ = Iα is its special case when I is constant and the axis fixed. When I changes — skater pulling arms in — τ = Iα fails but τ = dL/dt still holds. Internal forces cannot change total L; only external torques can. Gravity acting through a pivot, friction at an axle, a motor's drive torque: these are the agents that change L. Everything else is rearrangement.

Integrating over time, angular impulse ∫τ dt equals ΔL, the twin of linear impulse J = Δp. A brief large torque and a long small one can deliver the same ΔL.

## 6.3 Conservation: no torque, L constant

If net external torque about an axis is zero, L about that axis is constant. For a body changing shape, I₁ω₁ = I₂ω₂. Skater: arms out, I large, ω small; arms in, I drops by a factor of three, ω triples. Rotational kinetic energy, however, is not conserved: K = L²/(2I), so shrinking I at fixed L increases K. The extra energy comes from the skater's muscles doing work pulling arms inward against the outward tendency. Conservation of L plus energy bookkeeping together explain the whole trick, including why it costs effort.

Worked check. A skater with I₁ = 3.0 kg·m² spins at ω₁ = 4.0 rad/s. Pulling in reduces I to 1.0 kg·m². Then ω₂ = I₁ω₁/I₂ = 12 rad/s. K₁ = 0.5 × 3.0 × 16 = 24 J. K₂ = 0.5 × 1.0 × 144 = 72 J. The 48 J increase is muscle work. Check the alternative wrong answer: conserving K would give ω₂ = 6.9 rad/s and L would drop, violating the actual conservation law. Knowing which quantity is conserved is the whole game.

The same law runs astrophysics. A star core collapsing from radius 10,000 km to 10 km shrinks I by a factor near (1,000)² = 10⁶, so ω grows by that factor: slow stellar rotation becomes a pulsar spinning hundreds of times per second. Planets sweep equal areas in equal times (Kepler's second law) because gravity points at the Sun, exerts no torque about the Sun, and L is conserved. Topic 18, gravitation, cashes this in.

## 6.4 Collisions and coupling: L conserved, K not

When two rotating bodies couple — a clutch engaging, a dropped disc landing on a spinning turntable — angular momentum about the axis is conserved if axle friction is negligible during the brief coupling, but kinetic energy generally drops, converted to heat and sound in the slipping interface. This mirrors inelastic linear collisions exactly: momentum conserved, energy not.

Worked check. A turntable I₁ = 0.40 kg·m² spins at 20 rad/s. A stationary disc I₂ = 0.10 kg·m² is dropped on it and sticks. L = 0.40 × 20 = 8.0. Final ω = 8.0/(0.40 + 0.10) = 16 rad/s. K before: 0.5 × 0.40 × 400 = 80 J. K after: 0.5 × 0.50 × 256 = 64 J. Sixteen joules became heat during the brief slip. If a problem asks for final ω, use L. If it asks where energy went, do this audit. Using energy conservation to find ω would give 17.9 rad/s and would be wrong.

A related practical case: a person walking on a rotating platform, or a cat twisting in free fall to land on its feet. Total L stays zero or constant while parts move against each other. Spacecraft use reaction wheels the same way: spin a wheel one way, the craft rotates the other, total L unchanged, no fuel spent. Attitude control of satellites is angular momentum accounting with hardware.

## Exercises — calculation

1. Find L for I = 1.5 kg·m² at ω = 20 rad/s. What torque, applied for 2.0 s, would stop it?
2. A 0.50 kg mass moves at 8.0 m/s, passing 0.25 m from a point. Find L about that point.
3. A skater I₁ = 2.4 kg·m² at ω₁ = 5.0 rad/s pulls in to I₂ = 0.80 kg·m². Find ω₂ and the change in K.
4. A disc I = 0.30 kg·m² spinning at 30 rad/s couples to a stationary disc I = 0.20 kg·m². Find final ω and energy lost.
5. A child runs tangentially and jumps onto a stationary merry-go-round. Child m = 30 kg at v = 4.0 m/s at rim R = 2.0 m; platform I = 300 kg·m². Find final ω. (Child's L about centre: mvR; child's I after landing: mR².)
6. A star core, treated crudely as I ∝ R², collapses from R = 5,000 km spinning once per day to R = 10 km. Estimate the final spin period.
7. A reaction wheel I = 0.050 kg·m² spins up to 200 rad/s inside a satellite of I = 50 kg·m² initially at rest. Find the satellite's resulting ω, opposite direction.
8. A torque of 6.0 N·m acts for 0.50 s on a wheel I = 0.75 kg·m² initially at 10 rad/s, in the direction of spin. Find ΔL and final ω.

## Exercises — essay

1. The skater gains kinetic energy with no external torque. Where does the energy come from, and why does this not violate conservation of energy or of angular momentum?
2. Explain why Kepler's equal-areas law is angular momentum conservation in disguise. What property of gravity makes the torque about the Sun zero?
3. A clutch engagement conserves L but not K. Compare with a perfectly inelastic linear collision, point by point, and say where the missing energy goes in each.

## Solutions

1. L = 30 kg·m²/s. Stopping needs ΔL = −30, so τ = −30/2.0 = −15 N·m for 2.0 s.
2. L = mvd = 0.50 × 8.0 × 0.25 = 1.0 kg·m²/s.
3. ω₂ = 2.4 × 5.0/0.80 = 15 rad/s. K₁ = 0.5 × 2.4 × 25 = 30 J; K₂ = 0.5 × 0.80 × 225 = 90 J; gain 60 J from muscle work.
4. L = 9.0; ω = 9.0/0.50 = 18 rad/s. K before 135 J, after 0.5 × 0.50 × 324 = 81 J; lost 54 J.
5. Child L = 30 × 4.0 × 2.0 = 240. Total I = 300 + 30 × 4.0 = 420. ω = 240/420 ≈ 0.57 rad/s.
6. I ratio = (10/5,000)² = 4.0 × 10⁻⁶, so ω grows by 250,000. Period shrinks from 86,400 s to about 0.35 s. Real pulsars spin this fast or faster; the crude model lands in the right territory.
7. Wheel L = 0.050 × 200 = 10. Satellite ω = 10/50 = 0.20 rad/s opposite. Slow but fuel-free, and reversible.
8. ΔL = τΔt = 3.0 kg·m²/s. Initial L = 7.5, final 10.5, ω = 10.5/0.75 = 14 rad/s.

## Summary

Angular momentum L = Iω for rigid rotation, L = r × p for a particle. Net torque is its rate of change, τ = dL/dt. With zero external torque, L is conserved: shape changes trade I against ω, couplings conserve L while losing K, and orbits obey Kepler's second law for the same reason.

**What you can now do:** decide whether L, K, or neither is conserved in a given process, and compute spin-up, coupling, and reaction-wheel outcomes with energy audits.

**Forward:** Topic 7 combines translation and rotation in rolling. Topic 8 uses L as a vector to explain gyroscopes. Both feed directly into mech-rotation applications and later orbital mechanics.
