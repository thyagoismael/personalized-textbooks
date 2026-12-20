# 6. Collisions in Two Dimensions

A billiard break is not a one-dimensional event. Balls leave at angles, and the geometry is the game. Two-dimensional collisions add one crucial fact: momentum conservation is a vector law, so it gives two equations, one per component, while kinetic energy gives at most one more. Counting unknowns against equations tells you what extra information a problem must supply — usually a scattering angle, a sticking condition, or a measured final direction. This topic teaches component bookkeeping and the famous right-angle result for equal-mass elastic scattering.

## Component conservation

With external impulse negligible during impact, Pₓ and P_y are separately conserved:

m₁v₁ᵢₓ + m₂v₂ᵢₓ = m₁v₁fₓ + m₂v₂fₓ
m₁v₁ᵢ_y + m₂v₂ᵢ_y = m₁v₁f_y + m₂v₂f_y

Four unknown final components in general; two momentum equations; plus energy if elastic: three equations. One degree of freedom remains, physically the scattering angle, set by impact geometry (how off-centre the hit was). So a 2D elastic collision problem must give you an angle or equivalent data. A perfectly inelastic 2D collision, by contrast, has only two unknowns (common v_fₓ, v_f_y) and is fully determined by momentum alone. That is why sticking collisions at intersections are reconstructible, while glancing elastic ones need angle measurements.

Method: draw axes, resolve every velocity into components with signs, write both equations, solve, then reconstruct speeds and directions from components. Never conserve "momentum in the direction of motion" as a scalar when directions change; components are the law.

## Equal masses, target at rest, elastic: the right angle

A classic result: equal masses, target stationary, elastic collision, both balls moving after. Then the final velocities are perpendicular. Proof: momentum gives **v**ᵢ = **v**₁f + **v**₂f (masses cancel). Energy gives vᵢ² = v₁f² + v₂f². Square the momentum equation: vᵢ² = v₁f² + v₂f² + 2**v**₁f·**v**₂f. Comparing, the dot product is zero: perpendicular. Billiard players know this in their hands: with a stun shot (no spin), cue ball and object ball leave at 90° to each other. Spin and friction modify it, which is why follow and draw shots exist. If one ball stops dead (head-on), the angle is undefined and the other takes all velocity — the degenerate case of Topic 4.

More generally, if m₁ hits stationary m₂ elastically, the projectile's scattering angle is limited when m₁ > m₂: it cannot bounce backward, maximum deflection arcsin(m₂/m₁). A heavy particle ploughs onward; a light particle can scatter at any angle including straight back. Rutherford's alpha particles bouncing off gold nuclei at large angles proved the nucleus is heavy and compact — 2D collision kinematics changed atomic physics.

## Worked example 1: sticking at an intersection

A 1000 kg car travelling east at 20 m/s collides with a 1500 kg car travelling north at 15 m/s; they stick. Find final velocity. Pₓ = 20,000; P_y = 22,500 kg·m/s. Total mass 2500 kg. v_fₓ = 8.0 m/s, v_f_y = 9.0 m/s. Speed = √(64 + 81) = √145 ≈ 12.0 m/s, direction arctan(9/8) ≈ 48° north of east. Energy: before (1/2)(1000)(400) + (1/2)(1500)(225) = 200,000 + 168,750 = 368,750 J. After: (1/2)(2500)(145) = 181,250 J. About half dissipated. Check plausibility: final direction between east and north, closer to north because northward momentum was larger. If your angle came out south of east, a sign died somewhere.

## Worked example 2: elastic glancing, angle given

A 1.0 kg ball at 10 m/s east hits an identical stationary ball elastically; the incoming ball leaves at 37° north of east. Find both final speeds and the target's direction. Let speeds be a (projectile) and b (target), target angle θ south of east. Components: x: 10 = a cos37° + b cosθ ≈ 0.80a + b cosθ. y: 0 = a sin37° − b sinθ ≈ 0.60a − b sinθ. Energy (masses equal): 100 = a² + b². Right-angle result says target direction is 37° − 90°, i.e. 53° south of east, so θ = 53°, cosθ = 0.60, sinθ = 0.80. Then y: 0.60a = 0.80b; x: 10 = 0.80a + 0.60b. Solve: from y, b = 0.75a; x: 10 = 0.80a + 0.45a = 1.25a, a = 8.0 m/s, b = 6.0 m/s. Energy check: 64 + 36 = 100. The 6-8-10 triangle again. Notice how the given angle plus conservation closed the system, exactly as the counting argument promised.

> **Misconception:** "In a 2D collision I can conserve momentum along the original direction and ignore the perpendicular component, since nothing was moving that way initially." Wrong: final perpendicular momenta must sum to the initial value, often zero, which forces the two objects' perpendicular components to cancel — a real constraint that determines angles. Ignoring it throws away an equation and typically yields speeds violating energy. Write both component equations, always, even when one side starts at zero.

## Explosions and decays in 2D

The same bookkeeping governs a shell exploding into fragments with varied directions, or a particle decaying into two products. If a stationary object explodes into two pieces, momenta are equal and opposite: pieces fly in exactly opposite directions with speeds inversely proportional to masses. Into three pieces, the momentum vectors form a closed triangle. In particle physics, missing momentum — the vector imbalance — reveals undetected particles such as neutrinos; conservation is used as a detective tool. The method is identical to the intersection crash, only the masses and speeds are extreme.

## Exercises

1. A 2.0 kg cart east at 6.0 m/s sticks to a 2.0 kg cart north at 6.0 m/s. Final velocity vector, speed, direction, energy lost.
2. Equal-mass elastic, target at rest, incoming 10 m/s, projectile leaves at 60° from original direction. Find both speeds and target direction.
3. A 3.0 kg object at rest explodes into 1.0 kg moving east at 12 m/s and 2.0 kg moving at unknown velocity. Find it.
4. A 0.50 kg ball east at 8.0 m/s sticks to a 1.5 kg ball north at 4.0 m/s. Final components, speed, direction.
5. A stationary 4.0 kg object explodes into three pieces: 1.0 kg east at 10 m/s, 1.0 kg north at 10 m/s, 2.0 kg unknown. Find unknown velocity.
6. A 1.0 kg ball at 12 m/s east elastically hits a stationary 1.0 kg ball; afterwards projectile moves at 7.2 m/s at 53° north of east. Find target velocity vector. Verify energy.
7. A 1000 kg car east at 15 m/s and a 1000 kg car west at 15 m/s collide and stick. Final velocity? Then redo with second car north at 15 m/s instead of west.
8. A neutron (mass 1) at speed v elastically scatters off a stationary proton (mass 1), leaving at 45°. What fraction of its kinetic energy does it retain? Compare head-on.

## Solutions

1. P = (12, 12); mass 4.0; v_f = (3.0, 3.0) m/s, speed 4.24 m/s at 45°. K before = 36 + 36 = 72 J; after = (1/2)(4)(18) = 36 J; half lost.
2. By right-angle rule target leaves 30° on the other side of the original line. Speeds: projectile 10 cos60° = 5.0 m/s, target 10 sin60° ≈ 8.66 m/s. Energy: 25 + 75 = 100 = 10², with equal masses cancelling (1/2)m.
3. Momentum zero initially: 12 + 2vₓ = 0, vₓ = −6.0 m/s, v_y = 0. Opposite direction, half speed, double mass.
4. Pₓ = 4.0, P_y = 6.0; mass 2.0; v_f = (2.0, 3.0) m/s; speed √13 ≈ 3.61 m/s; direction arctan(3/2) ≈ 56° north of east.
5. Known momenta: (10, 0) and (0, 10). Third momentum = (−10, −10); velocity = (−5.0, −5.0) m/s, speed 7.07 m/s southwest at 45°. Momentum triangle closes.
6. Projectile final momentum: 7.2(cos53°, sin53°) ≈ 7.2(0.60, 0.80) = (4.32, 5.76). Initial momentum (12, 0). Target momentum = (7.68, −5.76), velocity same (mass 1), speed √(59 + 33.2) = √92.2 ≈ 9.6 m/s, direction arctan(5.76/7.68) ≈ 37° south of east. Note 53° + 37° = 90°. Energy: before 72 J; after (1/2)(51.84) + (1/2)(92.16) = 25.92 + 46.08 = 72 J.
7. East-west: total momentum zero, wreck at rest, all kinetic energy lost. East-north: v_f = (7.5, 7.5), speed 10.6 m/s at 45°, half the energy retained. Direction of approach matters as much as speeds.
8. Projectile speed after = v cos45° ≈ 0.707v; kinetic energy retained fraction = 0.50. Head-on equal-mass: neutron stops, retains 0. Glancing collisions transfer less energy; moderation needs many collisions partly for this reason.

## Essay prompts

1. Prove the right-angle rule for equal-mass elastic scattering and explain how spin lets billiard players break it. Which assumption does spin violate?
2. Count equations and unknowns for 2D elastic, 2D sticking, and 1D elastic collisions. Why does the 2D elastic case need an angle given, physically?
3. How does missing-momentum reasoning reveal an unseen particle in a decay? Relate it to the three-piece explosion exercise.

## Summary

Momentum conservation in 2D is two component equations. Sticking collisions are fully determined; elastic ones need a scattering angle. Equal masses with target at rest scatter at right angles. Explosions obey the same vector bookkeeping.

**What you can now do:** solve 2D sticking and given-angle elastic collisions, and use component audits to catch sign errors.

**Forward:** Topic 7 introduces centre of mass, which simplifies every collision in this sprint when viewed from the right frame.
