# 1. Work by a Constant Force and the Dot Product

Push a loaded crate across a shop floor. Push hard and move it far, and you are tired in proportion to both. Push just as hard against a wall that does not move, and physics says you did no work on the wall, however tired your arms feel. Push sideways while the crate slides forward, and only part of your effort goes into the motion. This sprint turns that observation into an accounting system — energy — that often solves problems faster than Newton's laws, because it tracks a single number instead of vectors at every instant. We assume Newton's laws and integrals are known; g = 9.8 m/s² throughout.

## The definition

**Work** is done by a force when the point it acts on moves. For a constant force **F** and a straight displacement **d**, the work is the dot product

W = **F** · **d** = F d cos θ,

where θ is the angle between force and displacement. Only the component of force along the displacement counts: F cos θ is that component, and multiplying by d gives the work. The unit is the joule: 1 J = 1 N·m = 1 kg·m²/s². Work is a scalar — a signed number, not a vector. Positive work means the force helps the motion; negative work means it opposes it; zero work means it is perpendicular to the motion, or there is no motion.

The **dot product** of two vectors **A** and **B** is **A** · **B** = A B cos θ, and equally, in components, **A** · **B** = AₓBₓ + A_yB_y + A_zB_z. The component form is usually faster: no angle needed. The dot product is the machine that extracts "how much of one vector lies along another." It returns zero exactly when the vectors are perpendicular. Note that work is defined per force: each force acting on an object does its own work, and the works add. The **net work** is the sum over all forces, equivalently the work of the net force.

Three forces that commonly do zero work deserve names. The **normal force** from a surface is perpendicular to sliding along that surface, so it does no work on a sliding object. **Gravity** does no work during horizontal motion. A **centripetal** force, always perpendicular to velocity, does no work — which is why uniform circular motion keeps constant speed. Zero work does not mean zero force or zero importance: the normal force controls friction, and gravity controls the normal force on a slope. It means only that this force, in this motion, transfers no energy.

## Signs and who does work on whom

Work has a direction of transfer. If you lift a 10 kg sack 1.5 m at constant speed, your upward force (98 N, balancing gravity) does W = 98 × 1.5 = +147 J on the sack. Gravity, pointing down while the sack moves up, does −147 J. Net work is zero, and indeed the sack's speed did not change. Lower it slowly and the signs reverse: gravity does +147 J, you do −147 J — you absorb energy, which is why lowering a heavy load under control is tiring in a different way, and why a crane lowering a load must brake rather than push.

Friction on a sliding object always opposes the sliding, so kinetic friction does negative work on the object: W = −f·d. That energy is not destroyed; Topic 7 tracks where it goes. Static friction is subtler: it can do positive, negative, or zero work depending on the situation (it does positive work on a crate carried by an accelerating truck bed, because the contact point moves with the truck). Do not memorise "friction work is negative"; compute the angle between force and displacement of the point of application.

> **Misconception:** "Work is force times distance, so holding a heavy sack still, or carrying it horizontally at constant speed, is work proportional to the weight and distance." Wrong on both counts. Holding still: displacement zero, work zero — your muscles burn energy internally, but none is transferred to the sack. Carrying horizontally: your upward force is perpendicular to the displacement, cos 90° = 0, work zero on the sack. The physics definition is about energy transferred to the object, not about effort or fatigue. Confusing the two will wreck every energy balance in this sprint.

## Worked example 1: pulling at an angle

You pull a crate 10 m across a floor with a rope at 37° above horizontal, tension 120 N (cos 37° ≈ 0.80, sin 37° ≈ 0.60). Work by tension: W = F d cos θ = 120 × 10 × 0.80 = 960 J. The vertical component, 72 N, does no work because there is no vertical displacement — but it lifts part of the weight off the floor, reducing the normal force and therefore friction. That is the practical reason to pull up at an angle rather than push horizontally. Check units: N·m = J. Check the limiting case: at θ = 0 the same pull would give 1200 J; at 90° it would give zero. 960 J sits sensibly between.

## Worked example 2: components

A force **F** = (30, 40) N acts while an object moves **d** = (4, −1) m. Work: W = 30×4 + 40×(−1) = 120 − 40 = 80 J. The y-component of force opposes the y-motion and subtracts. Magnitudes: |**F**| = 50 N, |**d**| = √17 ≈ 4.12 m, so cos θ = 80/(50 × 4.12) ≈ 0.39, θ ≈ 67°. Both routes agree; components were faster and needed no angle. This is the pattern to keep: when components are given, dot them; when magnitudes and angle are given, use F d cos θ.

## A table worth memorising

| Situation | θ | Work |
|---|---|---|
| Force along motion | 0° | +F d |
| Force at 60° to motion | 60° | +0.5 F d |
| Force perpendicular | 90° | 0 |
| Force against motion | 180° | −F d |

Half the force at 60° is wasted for energy purposes, however necessary it may be for steering or support. Engineering is full of this trade: a tow rope, a sail, a push on a stuck vehicle — alignment with the intended motion is free efficiency.

## Work done by several forces, and a sanity habit

When several forces act, compute each work separately and add; do not first add magnitudes. A crate pushed east 10 m by 90 N, opposed by 30 N friction, with weight and normal force vertical, receives +900 J from the push, −300 J from friction, and zero from the vertical forces: net +600 J. The net force is 60 N east, and 60 × 10 = 600 J confirms it. Two routes, same answer — use whichever is shorter, and use the other as a check when the stakes matter. Build the habit of estimating before computing: force order tens of newtons, distance order ten metres, work order hundreds of joules. If a calculation returns 600,000 J for a hand push, a unit or decimal error is present, and the estimate catches it before the answer propagates. Units are the second check: every work must reduce to newton-metres. A result in newtons alone, or newton-metres-squared, signals a dropped or extra factor. These two cheap checks — magnitude and units — catch most mechanical errors in every topic that follows, and they cost seconds.

## Exercises

1. A constant 80 N force pushes a box 6 m in its own direction. Work?
2. A 50 N force acts at 60° to a 4 m displacement. Work?
3. **F** = (10, −5) N, **d** = (3, 4) m. Work?
4. A 2 kg stone falls 3 m. Work done by gravity? If instead it is lifted 3 m, work done by gravity?
5. A crate slides 7 m horizontally. Normal force 200 N, kinetic friction 20 N. Work by each?
6. A rope pulls with 100 N at 30° above horizontal over 8 m. Work by the rope, and how much of the force is vertical?
7. A 40 N force does −100 J of work over a 5 m displacement. Find θ.
8. Two horizontal forces act during a 10 m eastward displacement: 60 N east, 40 N west. Work by each and net work.

## Solutions

1. W = 80 × 6 = 480 J.
2. W = 50 × 4 × cos 60° = 200 × 0.5 = 100 J.
3. W = 10×3 + (−5)×4 = 30 − 20 = 10 J.
4. Gravity force mg = 19.6 N along the fall: W = 19.6 × 3 = +58.8 J. Lifting: displacement against gravity, W = −58.8 J.
5. Normal force perpendicular: 0 J. Friction opposite motion: W = −20 × 7 = −140 J.
6. W = 100 × 8 × cos 30° ≈ 800 × 0.866 ≈ 693 J. Vertical component 100 sin 30° = 50 N, doing no work without vertical displacement.
7. cos θ = −100/(40 × 5) = −0.5, so θ = 120°.
8. East force: +600 J. West force: −400 J. Net work +200 J, equal to net force (20 N east) times 10 m.

## Essay prompts

1. Explain to a shopkeeper why carrying a sack across the shop is, in physics, no work on the sack, while lifting it onto a shelf is — and why he is tired either way. Where does the energy go in each case?
2. A satellite in circular orbit is pulled by gravity constantly, yet gravity does no work on it. Explain using the angle in the definition, and state what would change in an elliptical orbit.
3. Why is work a scalar and not a vector? What information is thrown away by the dot product, and why is throwing it away useful for energy accounting?

## Summary

Work by a constant force is W = **F** · **d** = F d cos θ, measured in joules, positive when the force helps the motion, negative when it opposes, zero when perpendicular or when nothing moves. Each force does its own work; the works add to the net work.

What you can now do: compute work from magnitudes and angle or from components, assign correct signs, and identify forces doing zero work in a given motion.

Forward link: Topic 2 removes the "constant force, straight line" restriction with an integral; the dot product returns in power (Topic 8) and throughout electromagnetism (mech-work-energy feeds later nodes).
