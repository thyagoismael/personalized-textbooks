# Topic 1 — Relativistic Momentum

Push a shopping cart and it speeds up in proportion to the impulse you deliver. Push an electron in an accelerator and something stranger happens: at first it speeds up almost as Newton predicted, then each additional push buys less and less speed, even though the electron keeps absorbing momentum and energy without limit. Its speed approaches the speed of light, c = 3.00 × 10⁸ m/s, but never reaches it. Newtonian mechanics cannot describe this, because in Newtonian mechanics momentum p = mv grows only by growing v, so unlimited momentum would mean unlimited speed. Special relativity keeps the conservation laws and changes the definition of momentum so that momentum can grow without bound while speed stays below c. That single change, forced by the Lorentz transformations of the previous sprints, is the foundation of relativistic dynamics.

## Why p = mv cannot survive

Momentum matters because it is conserved in collisions, and conservation must hold in every inertial frame. That requirement is the test any definition must pass. Take a simple elastic collision between two identical particles, analyse it in one frame where total Newtonian momentum is conserved, then transform the velocities to a second frame moving at a substantial fraction of c using the relativistic velocity-addition rule. The transformed Newtonian momenta no longer balance: total mv before and after differ. The failure is not small or subtle at high speed; it is a direct contradiction between p = mv, velocity addition, and the principle that conservation laws hold in all inertial frames.

There are only three ways out: abandon conservation, abandon the relativity principle, or change the definition of momentum. Physics keeps the first two and changes the third. The new definition must satisfy two conditions. At low speed it must reduce to mv, because Newtonian mechanics is experimentally excellent there. And with the new definition, total momentum must be conserved in every inertial frame whenever it is conserved in one. Exactly one simple formula does both jobs.

## The relativistic momentum

For a particle of (rest) mass m moving at speed v, with β = v/c and γ = 1/√(1 − β²), the relativistic momentum is

$$ p = γ m v $$

The mass m here is the invariant rest mass, the same in every frame; older books sometimes call γm the relativistic mass, but modern practice avoids that language because γm behaves differently for forces parallel and perpendicular to the motion, as shown below. The factor γ is 1 at rest, 1.005 at β = 0.1, 1.25 at β = 0.6, 1.67 at β = 0.8, 2.29 at β = 0.9, and 7.09 at β = 0.99. As β approaches 1, γ grows without bound, so p grows without bound while v stays below c. That is exactly the behaviour accelerators observe.

At low speed, expand γ ≈ 1 + β²/2, so p ≈ mv(1 + v²/(2c²)). At v = 0.1c the correction is only about 0.5 percent, which is why Newton survived for two centuries: everyday speeds are utterly negligible next to c. A car at 30 m/s has β = 10⁻⁷ and γ − 1 ≈ 5 × 10⁻¹⁵, far below any measurement.

Momentum is a vector, p = γmv with v a vector, and γ depends on the speed. In a collision, each component of total p is conserved separately, just as in Newtonian mechanics, provided every particle's momentum is computed with its own γ.

## Force and acceleration

Newton's second law survives in its momentum form,

$$ F = dp/dt $$

but F = ma does not, because γ changes as the speed changes. Differentiating p = γmv for motion along the force direction gives F = γ³ma for a force parallel to v, so

$$ a = F/(γ³ m) \quad (force parallel to velocity) $$

For a force perpendicular to v, the speed and hence γ are instantaneously constant, and instead F = γma. The same particle therefore resists acceleration along its motion far more strongly than sideways, by an extra factor γ². This is another reason the single number γm is a misleading notion of mass: inertia in relativity depends on direction. In a circular accelerator the bending magnets supply a perpendicular force, so the relevant relation is the γma one, and the orbit radius is set by p, as Topic 7 develops.

As v approaches c, γ³ grows without bound, so any finite force produces ever smaller acceleration. Reaching c would require infinite momentum and, as the next topics show, infinite energy. The light-speed barrier is therefore dynamical, not a rule pasted on top of the theory: the equations themselves refuse.

## What momentum means now

It helps to read p = γmv as follows. The quantity γ is the time-dilation factor: a moving particle's internal clock runs slow by γ as seen from the laboratory. Equivalently, p = m × (distance travelled per unit of the particle's own proper time), since dx/dτ = γv. Momentum is mass times velocity measured with the particle's own clock. That viewpoint, developed fully with four-vectors in the next sprint, explains why the γ belongs there: laboratory time is the wrong clock for a fast particle.

Experimentally, relativistic momentum is not in doubt. In magnetic spectrometers, charged particles bend with radius proportional to p, and measured radii follow γmv, not mv, to high precision. Every accelerator on Earth is designed around this formula; a Newtonian design would misplace the beam completely once β exceeds about 0.5.

## A table worth internalising

The following values repay memorisation, because they recur throughout the sprint. At β = 0.1, γ = 1.005 and γβ = 0.101; momentum exceeds the Newtonian value by half a percent. At β = 0.5, γ = 1.155 and γβ = 0.577. At β = 0.6, γ = 1.25 and γβ = 0.75, the cleanest numbers in relativity and the reason 0.6c appears in so many examples: a 3-4-5 triangle hides inside γ, β, and 1. At β = 0.8, γ = 1.667 and γβ = 1.333. At β = 0.9, γ = 2.294 and γβ = 2.065. At β = 0.99, γ = 7.089 and γβ = 7.018. Notice that γβ, which sets momentum in units of mc, passes 1 near β = 0.707 and then races ahead, while β itself creeps. Whenever a problem gives momentum, compute γβ = p/(mc) first; whenever it gives speed, compute γ. Choosing the natural variable halves the algebra and avoids most errors.

> **Misconception:** The particle's mass increases as it speeds up, and that is why it cannot reach c. The invariant mass m never changes; what grows is γ, and with it momentum and energy. Saying the mass grows invites errors: it suggests one number captures inertia in all directions, but parallel and perpendicular forces meet different resistance (γ³m versus γm), and it suggests a fast particle should gravitate like a heavier one in a simple way, which general relativity does not support. Keep m fixed and let γ do the work.

## Worked examples

**Example 1 — Electron momentum at 0.6c.** An electron (m = 9.11 × 10⁻³¹ kg) moves at v = 0.6c = 1.80 × 10⁸ m/s, so γ = 1.25. Its momentum is p = γmv = 1.25 × 9.11 × 10⁻³¹ × 1.80 × 10⁸ = 2.05 × 10⁻²² kg·m/s. The Newtonian value mv = 1.64 × 10⁻²² kg·m/s is 20 percent too small. In particle-physics units, pc = 2.05 × 10⁻²² × 3.00 × 10⁸ = 6.15 × 10⁻¹⁴ J = 0.384 MeV, so p = 0.384 MeV/c.

**Example 2 — Proton at 0.99c.** A proton (m = 1.67 × 10⁻²⁷ kg) at β = 0.99 has γ = 7.09. Then p = 7.09 × 1.67 × 10⁻²⁷ × 0.99 × 3.00 × 10⁸ = 3.52 × 10⁻¹⁸ kg·m/s. Newtonian momentum would be 4.96 × 10⁻¹⁹ kg·m/s, seven times smaller. Doubling the momentum from here would raise β only from 0.99 to about 0.9975: almost all the extra momentum goes into γ, almost none into speed.

**Example 3 — Acceleration along the motion.** An electron at β = 0.8 (γ = 1.67, γ³ = 4.63) experiences a force of 1.0 × 10⁻¹² N along its velocity. Its acceleration is a = F/(γ³m) = 1.0 × 10⁻¹²/(4.63 × 9.11 × 10⁻³¹) = 2.37 × 10¹⁷ m/s². Newton would give F/m = 1.10 × 10¹⁸ m/s², about 4.6 times larger. The same force applied sideways would give a = F/(γm) = 6.58 × 10¹⁷ m/s², showing the directional difference directly.

## Exercises

1. Compute γ and p for an electron at β = 0.5. Compare p with the Newtonian value as a percentage difference.
2. A proton has momentum p = 1.00 × 10⁻¹⁸ kg·m/s. Find γβ from p = γmcβ, then find β and γ.
3. At what β is relativistic momentum exactly twice the Newtonian momentum mv? At what β is it 10 percent larger?
4. A particle of mass 2.0 × 10⁻²⁷ kg moves at 0.8c. A perpendicular force of 3.0 × 10⁻¹¹ N acts on it. Find its sideways acceleration, and the acceleration if the same force acted along the motion.
5. Two identical particles, each mass m, move toward each other at 0.6c and 0.6c in the laboratory. Find the total momentum and the momentum of each. Then describe the same collision from the rest frame of one particle: what is the other particle's speed, using velocity addition?
6. An electron's momentum increases from 0.384 MeV/c (β = 0.6) to 3.84 MeV/c, ten times larger. Using pc = γβmc² with mc² = 0.511 MeV, find the new γβ and β. How much did the speed increase, as a fraction of c?

### Solutions

1. γ = 1/√(1 − 0.25) = 1.155. p = 1.155 × 9.11 × 10⁻³¹ × 1.50 × 10⁸ = 1.58 × 10⁻²² kg·m/s. Newtonian mv = 1.37 × 10⁻²² kg·m/s. The relativistic value is about 15.5 percent larger, exactly the factor γ.
2. γβ = p/(mc) = 1.00 × 10⁻¹⁸/(1.67 × 10⁻²⁷ × 3.00 × 10⁸) = 1.00 × 10⁻¹⁸/5.01 × 10⁻¹⁹ = 2.00. From γβ = 2, β = 2/√(1 + 4) = 2/√5 = 0.894, and γ = √(1 + (γβ)²) = √5 = 2.24.
3. Twice means γ = 2, so 1 − β² = 1/4 and β = √0.75 = 0.866. Ten percent larger means γ = 1.10, so β = √(1 − 1/1.21) = √0.1736 = 0.417.
4. γ = 1.67. Sideways: a = F/(γm) = 3.0 × 10⁻¹¹/(1.67 × 2.0 × 10⁻²⁷) = 9.0 × 10¹⁵ m/s². Along motion: a = F/(γ³m) with γ³ = 4.63, giving 3.0 × 10⁻¹¹/(4.63 × 2.0 × 10⁻²⁷) = 3.24 × 10¹⁵ m/s², smaller by γ² = 2.78.
5. Each momentum has magnitude γmv = 1.25 × m × 0.6c = 0.75mc, in opposite directions, so total momentum is zero. From one particle's rest frame, the other approaches at u = (0.6c + 0.6c)/(1 + 0.36) = 1.2c/1.36 = 0.882c, not 1.2c.
6. γβ = pc/(mc²) = 3.84/0.511 = 7.51. Then β = 7.51/√(1 + 7.51²) = 7.51/7.58 = 0.991. Speed rose from 0.600c to 0.991c, an increase of 0.391c, despite a tenfold momentum increase.

## Essay prompts

1. Conservation of momentum must hold in every inertial frame. Explain how this requirement, combined with relativistic velocity addition, forces the change from p = mv to p = γmv, and why no smaller modification would do.
2. "Relativistic mass" γm was standard language for decades and is now discouraged. Argue both sides: what intuition it captures, and at least two concrete errors it invites, using the parallel/perpendicular force results.
