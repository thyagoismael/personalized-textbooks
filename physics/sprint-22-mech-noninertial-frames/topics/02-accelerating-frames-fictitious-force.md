# 2. Accelerating Frames and the Fictitious Force

A lift starts upward and your knees feel heavier for two seconds. It stops and you feel lighter. Your mass did not change and Earth's gravity did not change; the floor's push changed, because the floor had to accelerate you. This topic derives the one fictitious force of a purely accelerating frame, −m**A**, and shows that apparent weight, the plumb line in a truck, and weightlessness in free fall are all the same equation read three ways.

## Derivation in one line of calculus

Let S be an inertial frame and S' a frame whose origin accelerates at **A** relative to S, with axes kept parallel to S (translation only, no rotation yet). A particle's position satisfies **r** = **R**(t) + **r'**, where **R** is the origin of S' in S and **r'** is the particle's position in S'. Differentiate twice: **a** = **A** + **a'**, where **A** = **R**'' is the frame acceleration and **a'** is acceleration measured in S'. Newton's second law in S says m**a** = **F**_real. Substitute:

$$m a' = F_real − m A$$

Read it as a second law inside S': mass times acceleration-in-S' equals real forces plus one extra term, **F**_fic = −m**A**. That is the whole theory of accelerating frames. The fictitious force is opposite the frame's acceleration, proportional to the particle's mass, the same form for every particle, and independent of the particle's position and velocity. Because it is proportional to m, it produces the same acceleration −**A** for everything, exactly like a uniform gravitational field. That resemblance is not a coincidence; it is the seed of Einstein's equivalence principle, noted at the end of this topic.

Two checks. If **A** = 0, the term vanishes and S' is inertial, as Topic 1 promised. If the particle is fixed in S' (**a'** = 0), then **F**_real = m**A**: real forces must supply exactly the acceleration of the frame, which is obvious in S and now also consistent in S'.

## Apparent weight and effective gravity

Your **apparent weight** is what a scale under you reads: the normal force N from the floor. In a lift accelerating upward at A, in the ground frame N − mg = mA, so N = m(g + A). In the lift frame you are at rest, so N − mg − mA = 0, same result, with −mA the fictitious force downward. Accelerating downward at A (A less than g), N = m(g − A). In free fall A = g and N = 0: apparent weightlessness, with gravity fully present and supplying the acceleration.

It is convenient to fold gravity and the fictitious force into **effective gravity**, **g**_eff = **g** − **A**, the acceleration a dropped object appears to have inside the frame, and the direction a plumb line points (from support toward bob, along **g**_eff). In a vehicle accelerating horizontally at A, **g**_eff tilts backward from vertical by θ with tan θ = A/g. Every "which way is down in this vehicle" question is answered by **g**_eff: liquid surfaces set perpendicular to it, pendulums hang along it, and a spirit level lies to you by exactly θ.

## Worked example 1: lift numbers

An 80 kg person in a lift accelerating upward at 1.5 m/s². Scale reading N = 80 × (9.81 + 1.5) = 80 × 11.31 ≈ 905 N, equivalent to 92.2 kg on a scale calibrated for g. Accelerating downward at 1.5 m/s²: N = 80 × 8.31 ≈ 665 N, reading 67.8 kg. At constant velocity either way: 785 N, 80.0 kg. Note the scale measures force and displays mass by dividing by a fixed g; the display is a convention, the force is the fact. Check the limiting case: downward A = 9.81 gives N = 0, free fall, correct. Downward A greater than g would require the floor to pull you down; a cable lift cannot, which is why a snapped cable gives A = g and floating, not negative weight.

## Worked example 2: braking truck and sliding load

A truck brakes at 4.0 m/s² carrying a crate on a flat bed, friction coefficient μ_s = 0.30. In the truck frame, the crate feels fictitious force m × 4.0 forward; friction can supply at most μ_s mg = 0.30 × 9.81 × m = 2.94m newtons. Since 4.0m exceeds 2.94m, the crate slides forward. In the ground frame the same conclusion reads: friction can decelerate the crate at most 2.94 m/s², less than the truck's 4.0 m/s², so the crate keeps more of its speed and moves forward relative to the bed. Two frames, one answer, and the truck frame was faster because the bed is fixed there. The threshold braking rate for no slide is μg = 2.94 m/s², independent of crate mass: both fictitious force and friction scale with m, so m cancels. Mass cancellation is a recurring signature of fictitious forces and gravity alike.

## A frame falling with gravity

Choose S' accelerating downward at **g** itself: a freely falling frame. Then **g**_eff = **g** − **g** = 0. Inside, dropped objects hover, pendulums do not swing, and mechanics is that of deep space. This is the orbiting station of Topic 1, and also a drop tower, and also, for a few seconds, a parabolic aircraft flight. The cancellation is exact only where **g** is uniform; across a large station, **g** varies slightly with position, leaving small **tidal** residual accelerations, of order 10⁻⁶ m/s² across metres in low orbit. Precision experiments in orbit are fights against those residuals.

Einstein's step was to take the identity of form seriously: a uniform fictitious field −**A** and a uniform gravitational field **g** are locally indistinguishable by any experiment. A sealed cabin accelerating at 9.81 m/s² in deep space feels exactly like one resting on Earth. General relativity builds gravity itself out of this observation. For this sprint, keep the practical version: whenever a problem has a uniformly accelerating platform, replace gravity by **g**_eff and solve a statics problem.

> **Misconception:** "In free fall there is no gravity, that is why astronauts float." No: gravity at station altitude is about 8.7 m/s² and is the only significant force on the station; it bends the station's path into an orbit. Floating happens because station, crew, and loose tools all accelerate together at **g**, so no contact forces arise between them. In the station frame this is described as fictitious force cancelling gravity. Saying "no gravity" predicts the station would fly off straight, which it manifestly does not.

## Exercises

1. A lift accelerates upward at 2.0 m/s², then travels at constant speed, then decelerates at 2.0 m/s² to stop at a higher floor. For a 70 kg passenger, give the scale reading in newtons and displayed kilograms in each phase.
2. A car accelerates from rest to 20 m/s in 8.0 s at constant rate. A pendulum hangs from its mirror, length 0.25 m. What angle does it make while accelerating, and what is its small-oscillation period in the car frame?
3. In the braking-truck example, what μ_s is needed to prevent sliding at braking rate 5.0 m/s²? If the crate mass doubles, does the answer change?
4. A rocket in deep space accelerates at 9.81 m/s². A crew member drops a wrench from 1.5 m above the deck. How long until it hits, and at what speed relative to the deck? Compare with Earth.
5. A frame accelerates at **A** = (3.0, 4.0) m/s² horizontally. Compute the magnitude and direction of **g**_eff, including its tilt from vertical, taking g = 9.81 m/s² downward.
6. A bathroom scale in a lift reads 60 kg for a person whose true mass is 75 kg. Find the lift's acceleration and direction. What reading would free fall give, and what would upward acceleration at g give?
7. A block rests on a wedge fixed in a truck accelerating horizontally at A. The wedge face is inclined at 30° to horizontal, sloping down toward the rear. For what A does the block have no tendency to slide, assuming the face is frictionless? Hint: effective gravity must be perpendicular to the face.
8. Show that the fictitious force −m**A** does work in the accelerating frame when a particle moves in that frame, and reconcile this with energy conservation in the inertial frame. Where does the energy come from in each description?

## Solutions

1. Upward acceleration: N = 70 × 11.81 ≈ 827 N, displays 84.3 kg. Constant speed: N = 70 × 9.81 ≈ 687 N, 70.0 kg. Decelerating while moving up means acceleration downward: N = 70 × 7.81 ≈ 547 N, 55.7 kg.
2. A = 20/8.0 = 2.5 m/s². tan θ = 2.5/9.81 = 0.255, θ ≈ 14.3° toward the rear. Effective gravity magnitude = √(9.81² + 2.5²) ≈ 10.12 m/s². Period T = 2π√(L/g_eff) = 2π√(0.25/10.12) ≈ 0.99 s, slightly faster than the 1.00 s at rest.
3. Need μ_s g at least 5.0, so μ_s at least 5.0/9.81 ≈ 0.51. Doubling mass changes nothing: fictitious force and maximum friction both double.
4. In the rocket frame, effective gravity is 9.81 m/s² toward the deck. t = √(2h/g) = √(3.0/9.81) ≈ 0.553 s. Speed = g t ≈ 5.43 m/s. Identical to Earth values, by the equivalence noted in the text.
5. Horizontal fictitious acceleration magnitude = √(3.0² + 4.0²) = 5.0 m/s², opposite **A**. **g**_eff magnitude = √(9.81² + 5.0²) ≈ 11.0 m/s². Tilt from vertical: tan θ = 5.0/9.81, θ ≈ 27.0°, tilted away from the direction of **A**.
6. N = 60 × 9.81 = 589 N. N = m(g − A) gives 589 = 75(9.81 − A), so A ≈ 1.96 m/s² downward acceleration (moving either way). Free fall reads 0 kg. Upward acceleration at g: N = 75 × 19.62, displays 150 kg, double weight.
7. No slide on a frictionless face requires **g**_eff perpendicular to the face, i.e. tilted 30° from vertical toward the rear. tan 30° = A/g, so A = 9.81 × 0.577 ≈ 5.66 m/s² forward. Check limits: A = 0 gives a horizontal face, correct; larger slope demands larger A.
8. In S', a particle displaced along −**A** gains kinetic energy in S' from work of −m**A**. In S, that energy is supplied by whatever agent accelerates the frame and by real forces doing work through the frame's motion; total energy including the agent is conserved. Fictitious work is real bookkeeping inside S', not a violation: S' is not an inertial frame, so its mechanical energy need not be conserved.

## Essay prompts

1. Explain apparent weight in a lift to a shopkeeper using both frames, and say which frame you would choose to design the lift cable and why.
2. A sealed cabin accelerating at g in deep space is locally indistinguishable from one resting on Earth. What experiments inside the cabin could eventually distinguish them, and what does "locally" have to mean for the claim to survive?
3. Fictitious forces are proportional to mass, like gravity. Why does that single fact make free fall universal (all objects fall together) and make the falling-frame trick possible? What would break if fictitious force were proportional to charge instead?

## Summary

For a frame accelerating at **A** without rotation, m**a'** = **F**_real − m**A**. The fictitious force −m**A** combines with gravity into effective gravity **g**_eff = **g** − **A**, which sets apparent weight N = m(g ± A) in a lift, plumb-line tilt tan θ = A/g in a vehicle, and exact weightlessness in free fall. Mass cancels in thresholds because fictitious force, friction limits, and gravity all scale with m.

What you can now do: solve statics and sliding problems in accelerating vehicles, compute scale readings and pendulum tilt, and explain weightlessness without claiming gravity vanished.

Forward link: Topic 3 adds rotation, where axes themselves turn and two more fictitious forces appear; the −m**A** term survives there as the acceleration of the rotating frame's origin (mech-rigid-body uses the same split).
