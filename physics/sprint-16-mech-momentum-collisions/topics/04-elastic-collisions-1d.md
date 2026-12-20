# 4. Elastic Collisions in One Dimension

Click two billiard balls together, or two steel ball bearings on a track. They bounce apart with nearly the same total kinetic energy they brought in; little is lost to sound or deformation. That near-perfect bounce is an **elastic collision**. Real macroscopic collisions are never perfectly elastic, but hard, springy objects at modest speeds come close, and the elastic model is the clean limiting case against which real collisions are measured. It is also solvable completely: two conservation laws, momentum and kinetic energy, determine both final velocities.

## Definitions

A collision is **elastic** if total kinetic energy is the same after as before, in addition to momentum conservation (which holds whenever external impulse is negligible). Internal forces may store energy temporarily as elastic potential energy during compression, but return it all by separation. If some kinetic energy becomes heat, sound, or permanent deformation, the collision is **inelastic** (Topic 5). Note the definition is about kinetic energy of the objects, not total energy, which is always conserved when all forms are counted.

Setup for one dimension: masses m₁, m₂; initial velocities v₁ᵢ, v₂ᵢ (signed); final v₁f, v₂f. Equations:

Momentum: m₁v₁ᵢ + m₂v₂ᵢ = m₁v₁f + m₂v₂f.
Energy: (1/2)m₁v₁ᵢ² + (1/2)m₂v₂ᵢ² = (1/2)m₁v₁f² + (1/2)m₂v₂f².

Two equations, two unknowns. Solving directly gives formulas worth knowing, but there is a shortcut relation hiding inside. Rearrange momentum: m₁(v₁ᵢ − v₁f) = m₂(v₂f − v₂ᵢ). Rearrange energy, factorising differences of squares: m₁(v₁ᵢ − v₁f)(v₁ᵢ + v₁f) = m₂(v₂f − v₂ᵢ)(v₂f + v₂ᵢ). Divide the second by the first (assuming a real collision, so the changes are nonzero):

v₁ᵢ + v₁f = v₂f + v₂ᵢ, or equivalently v₂f − v₁f = −(v₂ᵢ − v₁ᵢ).

In words: **relative velocity reverses**. The speed of approach before equals the speed of separation after, in an elastic collision. This linear relation plus momentum conservation is far easier to solve than the quadratic energy equation, and it is the form engineers generalise with the coefficient of restitution (Topic 5).

## Solution formulas and special cases

Solving the linear system gives:

v₁f = [(m₁ − m₂)v₁ᵢ + 2m₂v₂ᵢ] / (m₁ + m₂)
v₂f = [2m₁v₁ᵢ + (m₂ − m₁)v₂ᵢ] / (m₁ + m₂)

Do not memorise blindly; derive or check with special cases, which also build intuition:

- **Equal masses** (m₁ = m₂): v₁f = v₂ᵢ, v₂f = v₁ᵢ. They exchange velocities. Newton's cradle and billiard head-on shots show this. If the target was at rest, the incoming ball stops dead and the target leaves with its full velocity.
- **Heavy hits light, target at rest** (m₁ much larger than m₂): v₁f ≈ v₁ᵢ, v₂f ≈ 2v₁ᵢ. A truck barely slows; a light ball in front of a moving wall leaves at up to twice the wall's speed. This is how a bat can send a ball faster than the bat swings, and how gravitational slingshots work in the moving-frame picture.
- **Light hits heavy, target at rest** (m₁ much smaller than m₂): v₁f ≈ −v₁ᵢ, v₂f ≈ 0. A ball bounces off a wall; the wall (Earth) takes momentum but negligible energy and speed.

Check each formula against these limits before trusting arithmetic. If your computed v₂f for a light target exceeds 2v₁ᵢ with target initially at rest, you have made an error; energy forbids it.

## Worked example 1: unequal masses

A 2.0 kg cart at 6.0 m/s hits a stationary 1.0 kg cart elastically. Find final velocities. Use relative-velocity reversal plus momentum, or formulas. Formulas: v₁f = [(2−1)(6) + 0]/3 = 2.0 m/s. v₂f = [2(2)(6) + 0]/3 = 8.0 m/s. Check momentum: before 12; after 2×2 + 1×8 = 12. Check energy: before (1/2)(2)(36) = 36 J; after (1/2)(2)(4) + (1/2)(1)(64) = 4 + 32 = 36 J. Check relative speed: approach 6, separation 8 − 2 = 6. All three audits pass. Note the light cart leaves faster than the incoming cart arrived, 8 > 6, yet energy is fine because it is lighter.

## Worked example 2: both moving

A 1.0 kg ball at +8.0 m/s collides elastically with a 3.0 kg ball at −2.0 m/s (approaching). Find finals. Momentum: P = 8 − 6 = 2 kg·m/s. Relative velocity: v₂ − v₁ initially −10, so finally v₂f − v₁f = +10. Also v₁f + 3v₂f = 2. Substitute v₂f = v₁f + 10: v₁f + 3v₁f + 30 = 2, 4v₁f = −28, v₁f = −7.0 m/s, v₂f = +3.0 m/s. Check energy: before (1/2)(64) + (1/2)(3)(4) = 32 + 6 = 38 J; after (1/2)(49) + (1/2)(3)(9) = 24.5 + 13.5 = 38 J. The light ball rebounds fast; the heavy ball reverses to move right at 3 m/s. In the centre-of-mass frame this is trivial — both velocities simply reverse — a preview of Topic 7's power.

> **Misconception:** "Elastic means the objects bounce, inelastic means they stick." Bouncing is neither necessary nor sufficient as a definition. A superball bouncing to 90% of drop height is inelastic (kinetic energy lost) despite bouncing; the defining test is kinetic energy before versus after. Also, "elastic" does not mean forces are small or gentle; steel balls exert enormous brief forces. It means the deformation energy is returned rather than dissipated. Judge by the energy ledger, not by appearances.

## When the elastic model applies

Gas molecules, atomic and subatomic scattering, hard balls at low speed, and springs designed to return energy are well modelled as elastic. Car crashes, clay, and most sports-ball impacts are not. A useful diagnostic: compute kinetic energy before and after from measured velocities; the fractional loss tells you how far from elastic reality sits. Topic 5 packages this into the coefficient of restitution e, with e = 1 elastic and e = 0 perfectly inelastic, so this topic is the e = 1 end of a spectrum.

Also note the trivial solution hiding in the equations: v₁f = v₁ᵢ, v₂f = v₂ᵢ satisfies both conservation laws, corresponding to no collision at all (objects miss or pass through each other). The algebra offers it; physics discards it when a collision actually occurs. In two dimensions (Topic 6) this ambiguity becomes a family of scattering angles.

## Exercises

1. Equal masses, one at rest at 0, other incoming at 5.0 m/s, elastic. Final velocities? State the general rule.
2. A 3.0 kg cart at 4.0 m/s hits a stationary 1.0 kg cart elastically. Find finals; verify momentum and energy.
3. A 1.0 kg cart at 4.0 m/s hits a stationary 3.0 kg cart elastically. Find finals; verify.
4. A 0.50 kg ball at 10 m/s hits a stationary 0.50 kg ball, but not head-on — ignore that; assume 1D elastic. Then explain why a real billiard shot often differs.
5. A heavy cart, 100 kg at 2.0 m/s, elastically hits a stationary 1.0 kg cart. Estimate finals using formulas, and compare with the heavy-limit approximation.
6. Two identical carts approach at +6.0 and −6.0 m/s, elastic collision. Finals? What if they instead stuck together (Topic 5 preview)?
7. A 2.0 kg object at 9.0 m/s elastically collides with a stationary object; afterwards the 2.0 kg object moves at 3.0 m/s in the same direction. Find the other mass and its velocity.
8. Neutron moderation: a neutron (mass 1 unit) at speed v elastically hits a stationary proton (mass 1 unit), then separately a stationary carbon nucleus (mass 12 units), head-on. In each case what fraction of neutron kinetic energy is transferred?

## Solutions

1. Incoming stops, target leaves at 5.0 m/s. Equal masses exchange velocities.
2. v₁f = [(3−1)4]/4 = 2.0 m/s; v₂f = [2(3)(4)]/4 = 6.0 m/s. Momentum: 12 = 6 + 6. Energy: 24 J = 6 + 18 J. Separation speed 4 = approach speed.
3. v₁f = [(1−3)4]/4 = −2.0 m/s; v₂f = [2(1)(4)]/4 = 2.0 m/s. Momentum: 4 = −2 + 6. Energy: 8 J = 2 + 6 J.
4. Exchange: incoming stops, target leaves at 10 m/s. Real shots are 2D with spin and friction; off-centre hits send both balls moving at angles (Topic 6), and cloth friction and imperfect elasticity take energy.
5. v₁f = [(99)(2)]/101 ≈ 1.96 m/s; v₂f = [2(100)(2)]/101 ≈ 3.96 m/s. Heavy-limit approximation: 2.0 and 4.0 m/s. Close, as expected at mass ratio 100.
6. Exchange velocities: +6 cart leaves at −6, and vice versa; indistinguishable from bouncing. If stuck: total momentum 0, final velocity 0, all kinetic energy lost.
7. Momentum: 18 = 2×3 + m v₂, so m v₂ = 12. Relative reversal: v₂ − 3 = 9 − 0 = 9, so v₂ = 12 m/s. Then m = 12/12 = 1.0 kg. Check energy: before 81 J; after 9 + 72 = 81 J.
8. Equal mass: neutron stops, transfers 100% (head-on). Carbon: v₁f = [(1−12)/13]v = −(11/13)v; neutron keeps (11/13)² ≈ 0.716 of its energy, transfers about 28%. Hence hydrogen-rich materials (water, paraffin) moderate neutrons far better than carbon per collision — real reactor physics from this topic's formulas.

## Essay prompts

1. Derive the relative-velocity reversal rule in your own words and explain why it is equivalent to kinetic energy conservation given momentum conservation, not an extra assumption.
2. A bat swings at 30 m/s and the ball leaves at 45 m/s. Explain, using the heavy-hits-light limit and frames of reference, why this does not violate energy conservation.
3. Why do nuclear reactors use hydrogen-rich moderators to slow neutrons? Connect mass matching to energy transfer per collision, and note why head-on is the best case.

## Summary

Elastic collisions conserve both momentum and kinetic energy; equivalently, relative velocity reverses. Equal masses exchange velocities; a heavy object can launch a light stationary target at up to twice its speed; a light object rebounds from a heavy one.

**What you can now do:** solve 1D elastic collisions by formulas or by momentum plus relative-velocity reversal, and audit with all three checks.

**Forward:** Topic 5 covers the lossy majority of collisions and the restitution coefficient; Topic 6 extends elastic scattering to two dimensions.
