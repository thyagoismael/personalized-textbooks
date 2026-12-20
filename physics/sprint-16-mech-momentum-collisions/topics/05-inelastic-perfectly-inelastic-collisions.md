# 5. Inelastic and Perfectly Inelastic Collisions

Throw a lump of clay at a cart and it sticks; the combined mass rolls on slower, and nobody expects the clay to bounce back with its original energy. Most real collisions are like the clay, not like billiard balls: some kinetic energy becomes heat, sound, vibration, and permanent deformation. These are **inelastic collisions**. Momentum is still conserved (external impulse negligible during impact), but kinetic energy is not, so one equation must do the work that two did in Topic 4 — which means you need extra information about the outcome, such as "they stick together."

## The perfectly inelastic case

A collision is **perfectly inelastic** if the objects stick together and move with one common final velocity. It is the maximum kinetic-energy loss consistent with momentum conservation: any more loss would require the centre of mass to slow, which internal forces cannot do. With m₁ at v₁ᵢ and m₂ at v₂ᵢ sticking:

(m₁ + m₂)v_f = m₁v₁ᵢ + m₂v₂ᵢ, so v_f = (m₁v₁ᵢ + m₂v₂ᵢ)/(m₁ + m₂).

That final velocity is exactly the centre-of-mass velocity (Topic 7). Energy loss can be computed before and after; a compact formula for target at rest: fraction of kinetic energy retained = m₁/(m₁ + m₂). A bullet embedding in a block retains almost none of its kinetic energy as motion of the combined mass; the rest becomes heat and deformation in the block. A heavy truck absorbing a light car retains most of its kinetic energy. Mass ratio decides.

## Ballistic pendulum: measuring speed by sticking

The classic application measures a fast projectile's speed with a slow, measurable swing. A bullet of mass m at speed v embeds in a pendulum block of mass M at rest. Step 1, collision (momentum conserved, energy not): mv = (m + M)V, where V is the speed just after impact. Step 2, swing (mechanical energy conserved, momentum not, because gravity and tension act): (1/2)(m + M)V² = (m + M)gh, so V = √(2gh) from the rise height h. Combine: v = [(m + M)/m]√(2gh). Two stages, two different conservation laws, each valid in its interval. Mixing them — applying energy conservation across the sticking impact — is the standard error and gives a badly wrong bullet speed. Naming which law applies to which stage is the whole skill.

## Coefficient of restitution

Between elastic (e = 1) and perfectly inelastic (e = 0) lies the general bounce, packaged by the **coefficient of restitution**:

e = (speed of separation) / (speed of approach) = −(v₂f − v₁f)/(v₂ᵢ − v₁ᵢ), for one-dimensional collisions.

For a ball dropped on a fixed floor, e = rebound speed / impact speed = √(rebound height / drop height). A basketball with e ≈ 0.8 rebounds to 64% of drop height. A superball e ≈ 0.9; a clay lump e ≈ 0. Given e plus momentum conservation, final velocities are determined. Given measured velocities, e summarises bounciness in one number, though in reality e depends on impact speed, temperature, and materials; treat it as a measured property of a pair of surfaces under stated conditions, not a universal constant.

Energy loss in terms of e: the kinetic energy associated with relative motion scales by e². Only the relative-motion part can be lost; centre-of-mass motion energy is untouchable by internal forces. That is why a head-on crash between equal cars at equal opposite speeds can dissipate everything, while a rear-end crash at the same relative speed dissipates only part — the combined wreck keeps moving.

> **Misconception:** "Inelastic means momentum is not conserved," or "perfectly inelastic means all kinetic energy is lost." Both false. Momentum conservation depends on external impulse, not on bounciness; clay sticking to a cart conserves momentum perfectly well. And perfectly inelastic loses only the relative-motion kinetic energy; if the centre of mass was moving, the stuck pair keeps that motion and its energy. A bullet in a block still moves forward, slowly. "Perfectly" refers to sticking, not to total energy loss.

## Worked example 1: sticking carts with energy audit

A 2.0 kg cart at 6.0 m/s sticks to a stationary 4.0 kg cart. v_f = (12 + 0)/6.0 = 2.0 m/s. Kinetic energy before: (1/2)(2)(36) = 36 J. After: (1/2)(6)(4) = 12 J. Lost 24 J, two-thirds. Check retained fraction formula: m₁/(m₁ + m₂) = 2/6 = 1/3; 36/3 = 12 J. Consistent. Where did 24 J go? Heat, sound, deformation of the coupling, vibration. It did not vanish; it left the mechanical ledger. If the carts had bounced elastically instead (Topic 4 formulas), finals would be v₁f = −2.0 m/s, v₂f = 4.0 m/s, energy 36 J retained. Same momentum, utterly different outcome: the collision type is physical information you must be given or measure.

## Worked example 2: ballistic pendulum numbers

A 0.010 kg bullet embeds in a 2.0 kg block; the block rises 0.050 m. V = √(2 × 9.8 × 0.050) = √0.98 ≈ 0.99 m/s. Bullet speed v = [(2.01)/0.010] × 0.99 ≈ 199 m/s ≈ 200 m/s. Energy audit: bullet initial K = (1/2)(0.010)(40,000) = 200 J. Just after impact: (1/2)(2.01)(0.98) ≈ 0.98 J. Over 99% dissipated in the block — expected, retained fraction m/(m + M) ≈ 0.005. If a student wrongly conserved energy across impact, they would get v from (1/2)mv² = (m + M)gh, giving v ≈ 14 m/s, absurdly low. The two-stage discipline matters quantitatively, not just philosophically.

## Accident reconstruction pattern

Real crash analysis chains this topic with friction: vehicles stick or partially rebound (momentum stage, with e estimated from damage), then slide to rest under friction (work-energy stage, skid marks give speed after impact), then momentum backwards gives speed before impact. Each stage uses the law valid there. Courts have heard this reasoning for a century; its weak points are the assumptions — e value, friction coefficient, whether wheels locked — which must be stated and bounded, not hidden.

## Exercises

1. A 3.0 kg cart at 8.0 m/s sticks to a stationary 1.0 kg cart. Find v_f, kinetic energies before/after, fraction retained.
2. A 1000 kg car at 20 m/s sticks to a stationary 1000 kg car. Find v_f and energy lost. Compare with head-on, both at 20 m/s toward each other, sticking.
3. Ballistic pendulum: bullet 0.020 kg, block 5.0 kg, rise 0.020 m. Find bullet speed.
4. A ball dropped from 2.0 m rebounds to 1.28 m. Find e and rebound/impact speeds (g = 9.8).
5. A 1.0 kg ball at 10 m/s hits a stationary 1.0 kg ball with e = 0.50. Find final velocities using momentum plus restitution.
6. A 4.0 kg object at +6.0 m/s sticks to a 2.0 kg object at −3.0 m/s. Find v_f and energy lost.
7. A 0.050 kg dart at 20 m/s embeds in a stationary 0.45 kg target on a frictionless surface. Find final speed and fraction of kinetic energy retained.
8. Two equal masses m, one at v, one at rest, collide with restitution e. Show final velocities are v(1 − e)/2 and v(1 + e)/2, and check e = 0 and e = 1 limits.

## Solutions

1. v_f = 24/4.0 = 6.0 m/s. K before = (1/2)(3)(64) = 96 J; after = (1/2)(4)(36) = 72 J; retained 75% = m₁/(m₁+m₂) = 3/4.
2. Rear-end: v_f = 10 m/s; K before 200,000 J, after (1/2)(2000)(100) = 100,000 J, lost half. Head-on: total momentum 0, v_f = 0, K before 400,000 J, all lost. Same relative speed, double the dissipation — centre-of-mass motion differs.
3. V = √(2 × 9.8 × 0.020) = √0.392 ≈ 0.626 m/s. v = (5.02/0.020)(0.626) ≈ 157 m/s.
4. e = √(1.28/2.0) = √0.64 = 0.80. Impact speed √(2g×2.0) ≈ 6.26 m/s; rebound ≈ 5.01 m/s; ratio 0.80.
5. Momentum: v₁f + v₂f = 10. Restitution: v₂f − v₁f = e × 10 = 5.0. Solve: v₂f = 7.5 m/s, v₁f = 2.5 m/s. Energy: before 50 J; after 3.125 + 28.125 = 31.25 J. Relative-motion energy scaled by e² = 0.25, as expected.
6. P = 24 − 6 = 18; total mass 6.0; v_f = 3.0 m/s. K before = 72 + 9 = 81 J; after = (1/2)(6)(9) = 27 J; lost 54 J.
7. v_f = (0.050 × 20)/0.50 = 2.0 m/s. Retained fraction = 0.050/0.50 = 10%. K before 10 J, after 1.0 J.
8. Momentum: v₁f + v₂f = v. Restitution: v₂f − v₁f = ev. Adding: 2v₂f = v(1 + e); subtracting: 2v₁f = v(1 − e). e = 0: both v/2, sticking. e = 1: 0 and v, velocity exchange. One formula spans Topics 4 and 5.

## Essay prompts

1. Explain the ballistic pendulum's two stages to a student who wants to conserve energy from bullet flight to maximum swing height. Where exactly does that fail, and by how much in Example 2?
2. Two identical cars crash head-on at 20 m/s each versus one car hitting a rigid wall at 20 m/s. Compare momentum, energy dissipation, and occupant experience. Why is the wall comparison the right one?
3. The coefficient of restitution is useful but not a law of nature. What does it depend on, and how would you measure it for a ball-floor pair at several drop heights to test constancy?

## Summary

Inelastic collisions conserve momentum but lose kinetic energy; perfectly inelastic means sticking, with v_f equal to the centre-of-mass velocity and maximum allowed loss. Restitution e interpolates between sticking (0) and elastic (1). Multi-stage problems apply different laws to different stages.

**What you can now do:** solve sticking collisions, ballistic pendulums, and restitution problems, with energy audits.

**Forward:** Topic 6 adds a second dimension; Topic 7 formalises centre of mass, which has been quietly running this topic.
