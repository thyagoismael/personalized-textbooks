# Topic 7 — Velocity Addition

A ship moves at 0.5c relative to Earth and fires a probe forward at 0.5c relative to the ship. Newtonian physics says the probe moves at c relative to Earth. Relativity says 0.8c. A second boost, and a third, each adding 0.5c in the new rest frame, creep toward c without reaching it: 0.5c, 0.8c, 0.9286c, 0.9756c, ... The speed of light is not a speed limit imposed by traffic law; it is built into how velocities combine, the way the horizon recedes as you walk toward it. This topic derives the combination rule and learns its arithmetic.

## Deriving the formula

Let frame S′ move at v along x relative to S. An object moves at u′ = dx′/dt′ in S′. The Lorentz transformation gives dx = γ(dx′ + v dt′) and dt = γ(dt′ + v dx′/c²). Dividing, γ cancels:

$$ u = dx/dt = (u′ + v)/(1 + v u′/c²) $$

This is the **relativistic velocity-addition formula** for collinear motion. In terms of β values, β = (β₁ + β₂)/(1 + β₁β₂). The denominator is the entire novelty. When both speeds are much less than c, β₁β₂ is negligible and the formula reduces to Newton's u = u′ + v, as it must: correspondence with everyday physics is automatic, not patched on. When u′ = c, the formula gives u = (c + v)/(1 + v/c) = c exactly, for any v. Light speed is invariant under the addition rule — the second postulate, recovered as arithmetic. When u′ and v are both below c, the result is always below c: (1 − β) factors nicely, since 1 − β = (1 − β₁)(1 − β₂)/(1 + β₁β₂), which is positive. No sequence of subluminal boosts reaches c, and the formula itself proves it.

The inverse transformation, finding u′ from u, replaces v by −v: u′ = (u − v)/(1 − vu/c²). Signs need care: define v as the velocity of S′ relative to S, u′ as the object's velocity in S′, u as its velocity in S. Most errors are sign errors, so state the frames before computing.

## Closing speed versus relative speed

Two ships approach Earth from opposite sides, each at 0.8c in Earth's frame. The distance between them shrinks at 1.6c in Earth's frame. This **closing speed** exceeds c without violating anything: it is the rate of change of a separation in a third frame, not the velocity of any object in any frame, and no information travels at 1.6c. The speed of one ship **relative to the other** — measured in either ship's frame — is found by velocity addition: (0.8c + 0.8c)/(1 + 0.64) = 1.6c/1.64 ≈ 0.9756c. Each ship measures the other approaching at 0.9756c, with γ ≈ 4.56... let us verify: β = 0.9756, β² = 0.9518, 1 − β² = 0.0482, γ = 1/√0.0482 ≈ 4.56. Meanwhile Earth measures each ship's clock dilated by γ(0.8) = 1.667. All three frames give different, mutually consistent accounts. Confusing closing speed with relative speed is the most common source of fake "faster than light" claims; the distinction is worth stating every time.

## Rapidity: the additive quantity

Velocity addition becomes ordinary addition if speeds are parametrized by **rapidity** φ (phi), defined by β = tanh φ. The addition formula is then exactly the tanh addition identity: tanh(φ₁ + φ₂) = (tanh φ₁ + tanh φ₂)/(1 + tanh φ₁ tanh φ₂). So rapidities add: φ = φ₁ + φ₂. A speed of 0.6c has rapidity arctanh(0.6) ≈ 0.693; two such boosts give φ ≈ 1.386, β = tanh(1.386) = 0.882, matching (0.6 + 0.6)/(1 + 0.36) = 1.2/1.36 ≈ 0.882. Light speed corresponds to infinite rapidity, which is the cleanest statement of why finite boosts never reach it: you cannot sum finitely many finite rapidities to infinity. Rapidity also gives γ = cosh φ and γβ = sinh φ, identities that simplify relativistic dynamics in the next sprint. For now, rapidity is a bookkeeping device that turns the awkward denominator into addition, and a hint that the geometry behind relativity is hyperbolic rather than circular — boosts are rotations in spacetime with tanh where ordinary rotations have tan.

## What velocity addition forbids and permits

Because c is invariant, no material object can be accelerated to c by any sequence of boosts, and — by the same formula run backwards — an object moving at c in one frame moves at c in all frames; there is no rest frame for light. A photon emitted forward from a ship at 0.99c still recedes from the ship at c and approaches a target at c in every frame; the ship gains nothing on its own light beam. Conversely, velocity addition permits arbitrarily large γ: each boost multiplies γ roughly... precisely, γ_total = γ₁γ₂(1 + β₁β₂), so repeated boosts grow γ exponentially in the number of boosts while β asymptotes to 1. Energy, next sprint, follows γ, which is why particle accelerators pour in enormous energy for minuscule speed gains near c: a proton at the Large Hadron Collider has γ ≈ 7,460 and β ≈ 0.999999991, and doubling its energy would change its speed only in the ninth decimal place.

> **Misconception:** The velocity-addition formula means fast objects "really" move slower than they should, as if space were viscous. Nothing is impeded; the formula is kinematics, a consequence of how space and time measurements transform. In the ship's frame the probe genuinely moves at 0.5c; in Earth's frame it genuinely moves at 0.8c; both measurements are correct because they use different rods and clocks. A second misconception: closing speeds above c violate relativity. They do not; only the velocity of an object or signal in an inertial frame is bounded by c, and a separation shrinking in a third frame is neither.

## Worked examples

**Example 1 — The probe.** Ship at 0.5c relative to Earth fires a probe forward at 0.5c relative to the ship. Earth measures u = (0.5 + 0.5)/(1 + 0.25) c = 1.0/1.25 c = 0.8c. If instead the probe is fired backward at 0.5c relative to the ship, Earth measures u = (0.5 − 0.5)/(1 − 0.25) c = 0: the probe hangs motionless relative to Earth while the ship recedes from it at 0.5c. Fired backward at 0.8c relative to the ship, Earth measures u = (0.5 − 0.8)/(1 − 0.4) c = −0.3/0.6 c = −0.5c. Note the pattern: the formula is symmetric in a way Newton's is not — 0.5c forward from a 0.5c ship gives 0.8c, and 0.8c backward from the same ship gives −0.5c, not −0.3c.

**Example 2 — Head-on ships.** Two ships approach each other, each at 0.9c in Earth's frame. Closing speed in Earth's frame: 1.8c. Relative speed: (0.9 + 0.9)/(1 + 0.81) = 1.8/1.81 ≈ 0.9945c, with γ ≈ 9.53. Each ship measures the other's clocks dilated by about 9.5, and the other's length contracted by the same factor, even though Earth measures each ship dilated only by γ(0.9) ≈ 2.29. If the ships pass and exchange light signals, the Doppler shift each sees corresponds to β = 0.9945: frequency factor √((1 − 0.9945)/(1 + 0.9945)) ≈ √(0.0055/1.9945) ≈ 0.0525, a redshift by a factor of about 19 once receding.

**Example 3 — Chasing light.** A ship at 0.99c emits a light pulse forward. In Earth's frame the pulse moves at c and the ship at 0.99c, so the pulse pulls ahead at a closing... separation rate of 0.01c. In the ship's frame the pulse recedes at c, full stop. A student who applies velocity addition with u′ = c, v = 0.99c gets u = (1 + 0.99)/(1 + 0.99) c = c. There is no frame in which the pulse moves at 0.01c; that number is a separation rate in Earth's frame, not a velocity in the ship's frame. This is the Michelson–Morley result in arithmetic form.

## Exercises

1. A ship at 0.6c fires a probe forward at 0.6c relative to the ship. Find the probe's speed in Earth's frame. Then the probe fires a sub-probe forward at 0.6c relative to itself; find that speed in Earth's frame.
2. In Earth's frame a particle moves at 0.9c. A ship moves at 0.5c in the same direction. What is the particle's speed in the ship's frame?
3. Two particles move toward each other at 0.6c each in the laboratory. Find their relative speed and the γ each measures for the other.
4. Show that if β₁ < 1 and β₂ < 1 then (β₁ + β₂)/(1 + β₁β₂) < 1, using the factorization of 1 − β given in the text.
5. A rocket at 0.8c relative to Earth launches a probe backward at 0.8c relative to the rocket. What does Earth measure? What if the probe is launched backward at 0.99c relative to the rocket?
6. Compute the rapidity of β = 0.8 and β = 0.99. How many successive 0.8c boosts (each in the new rest frame) are needed to exceed β = 0.999?

### Solutions

1. First: (0.6 + 0.6)/(1 + 0.36) = 1.2/1.36 ≈ 0.882c. Second: add 0.6 to 0.882: (0.882 + 0.6)/(1 + 0.529) = 1.482/1.529 ≈ 0.969c. Three 0.6c boosts still fall short of 0.97c... precisely, they reach about 0.969c.
2. u′ = (u − v)/(1 − vu/c²) = (0.9 − 0.5)/(1 − 0.45) c = 0.4/0.55 c ≈ 0.727c. Newton would say 0.4c; relativity says the particle still pulls away briskly.
3. Relative speed: (0.6 + 0.6)/(1 + 0.36) ≈ 0.882c. γ(0.882): β² = 0.778, 1 − β² = 0.222, γ ≈ 2.12. Each measures the other's clock dilated by 2.12, though the laboratory measures each dilated by only 1.25.
4. 1 − β = 1 − (β₁ + β₂)/(1 + β₁β₂) = (1 + β₁β₂ − β₁ − β₂)/(1 + β₁β₂) = (1 − β₁)(1 − β₂)/(1 + β₁β₂). Numerator and denominator are positive when β₁, β₂ < 1 (and β₁β₂ > −1), so 1 − β > 0, i.e. β < 1. Subluminal boosts never reach c.
5. Backward at 0.8c: u = (0.8 − 0.8)/(1 − 0.64) = 0. The probe is at rest in Earth's frame. Backward at 0.99c: u = (0.8 − 0.99)/(1 − 0.792) c = (−0.19)/(0.208) c ≈ −0.913c. Even a near-light-speed backward launch from a 0.8c rocket reaches only 0.913c backward in Earth's frame.
6. arctanh(0.8) = (1/2) ln((1.8)/(0.2)) = (1/2) ln 9 ≈ 1.099. arctanh(0.99) = (1/2) ln(1.99/0.01) = (1/2) ln 199 ≈ 2.647. arctanh(0.999) = (1/2) ln(1999) ≈ 3.800. Number of 0.8c boosts: 3.800/1.099 ≈ 3.46, so four boosts (φ ≈ 4.39, β = tanh 4.39 ≈ 0.9997).

## Essay prompts

1. Derive the velocity-addition formula from the Lorentz transformation, show that c is a fixed point, and explain why closing speeds above c are permitted while relative speeds are not.
2. Rapidity turns velocity addition into ordinary addition. Explain what this reveals about the geometry of boosts and why light speed is unreachable in finitely many steps.
