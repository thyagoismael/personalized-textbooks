# 6. Euler Force

A carousel starts from rest and spins up. Standing on it, holding a rail, you feel a sideways shove backward, strongest at the rim, vanishing at the centre, present only while the speed is changing. Once rotation is steady that shove disappears, leaving the outward centrifugal effect. The transient sideways term is the **Euler force**, the third and least famous rotating-frame term. It matters whenever rotation starts, stops, or changes axis: motors, turntables, vehicle manoeuvres, and a planet whose rotation axis wanders.

## Definition

From Topic 3, with angular acceleration α = d**Ω**/dt (a vector; it is nonzero if the rate changes or the axis direction changes), the Euler term is

$$F_Euler = −m α × r$$

Magnitude m α ρ_perp where ρ_perp is distance from the axis when α is parallel to **Ω** (spin-up or spin-down about a fixed axis). Direction: tangential, opposite the angular acceleration. If the carousel spins up counterclockwise seen from above, α points up, α × **r** points in the forward tangential direction, and −mα × **r** points backward: you are shoved backward relative to the platform, exactly as a passenger is shoved backward in an accelerating car. The Euler force is the rotational analogue of Topic 2's −m**A**: the frame's points accelerate tangentially at α × **r**, and objects in the frame feel the opposite.

Like centrifugal force, Euler force acts on objects at rest in S'; unlike centrifugal, it vanishes at constant **Ω**. Like Coriolis, it is perpendicular to **r**, tangential; unlike Coriolis, it can do work in S' when an object moves tangentially, because it is not perpendicular to **v'** in general. There is no Euler potential in general, because the force field −mα × **r** has nonzero curl; it is not conservative. That is consistent with spin-up requiring a motor doing real work.

## The complete equation, assembled

Now collect the whole sprint in one line. For a frame with origin accelerating at **A**_origin, rotating at **Ω** with angular acceleration α:

$$m a' = F_real − m A_origin − m α × r − m Ω × (Ω × r) − 2m Ω × v'$$

Translation, Euler, centrifugal, Coriolis. Every problem in this subject is selecting which terms are nonzero and estimating their sizes before computing. A vehicle in a steady turn: origin acceleration and centrifugal descriptions overlap — choose one frame definition and do not double count. A turntable at constant speed: centrifugal and Coriolis only. A turntable spinning up with a sliding puck: all three rotational terms. Earth: Ω nearly constant, so Euler term is tiny except over geological time; centrifugal and Coriolis carry the action.

Order-of-magnitude discipline: compute each term's acceleration scale — A, αρ, Ω²ρ, 2Ωv' — and drop terms below your tolerance, stating that you dropped them. That habit, applied honestly, is most of applied mechanics.

## Worked example 1: carousel spin-up

A carousel radius 4.0 m reaches Ω = 0.60 rad/s in 12 s from rest, roughly constant angular acceleration α = 0.60/12 = 0.050 rad/s². At the rim, Euler acceleration = αρ = 0.050 × 4.0 = 0.20 m/s² backward during spin-up. A 70 kg rider must hold with tangential force 70 × 0.20 = 14 N, modest. At full speed, centrifugal acceleration = Ω²ρ = 0.36 × 4.0 = 1.44 m/s² outward, force near 101 N. During spin-up both act; the resultant fictitious acceleration tilts from purely outward to outward-plus-backward, and a hanging ornament on the carousel would swing accordingly, settling to outward tilt atan(1.44/9.81) ≈ 8.4° once steady. Check limits: α = 0 after spin-up, Euler term gone, correct. At centre ρ = 0, both terms vanish; the centre rider feels nothing, correct.

## Worked example 2: starting a centrifuge

A laboratory centrifuge must reach Ω = 1000 rad/s. If it spins up in 60 s, average α ≈ 16.7 rad/s². A sample at ρ = 0.10 m feels Euler acceleration αρ ≈ 1.67 m/s² tangential, against final centrifugal Ω²ρ = 100,000 m/s². Euler is five orders smaller and irrelevant to separation, but it is what the drive motor fights through torque: torque = Iα for the rotor. The same α that is negligible for the sample sets motor size, spin-up time, and heating. Conversely, emergency braking of a large rotating machine — a turbine, a flywheel energy store — is an Euler-force problem for everything mounted on it: α large for a short time, tangential loads on bolts and blades that steady operation never produces. Design cases are often the transients, not the steady state.

Earth's α: tidal friction lengthens the day by about 2.3 milliseconds per century. Ω changes by fraction near 2.7×10⁻¹⁰ per century... in absolute terms α ≈ 7.292×10⁻⁵ × (2.3×10⁻³/86,164) per century, converting: fractional change of Ω per second is about −8.5×10⁻¹⁸ s⁻¹, so α ≈ 6×10⁻²² rad/s². Euler acceleration at the equator αρ ≈ 4×10⁻¹⁵ m/s². Utterly negligible for weather; relevant only as cumulative clock error over millennia, which is how ancient eclipse records measure it.

## Changing axis: α without spin-up

α is the derivative of the vector **Ω**. A frame can have constant |**Ω**| yet α nonzero if the axis turns. A spinning top precessing, a vehicle pitching while rolling, Earth's axis precessing with period near 26,000 years: all have α perpendicular to **Ω**. Then Euler force −mα × **r** has components that steady-rotation intuition does not predict. In rigid-body dynamics this is where gyroscopic torques live; the rotating-frame equation here is the particle version of the same mathematics. For this sprint, recognise the case and compute α as a vector derivative; do not assume α parallel to **Ω** without stating it.

A practical cousin: a car entering a curve. Yaw rate builds from zero; during entry, passengers feel combined lateral and tangential transients that steady-turn formulas miss. Vehicle dynamics simulations integrate the full equation with time-varying **Ω** for exactly this reason. The Euler term is the formal name for "the turn is still developing".

> **Misconception:** "Euler force is a minor correction that can always be ignored." It can be ignored when α ρ is small against other accelerations, which must be checked, not assumed. During spin-up of the carousel it was the only tangential term and the reason riders hold on sideways. In a hard-braking flywheel or a robot arm starting a fast slew, Euler loads can exceed steady centrifugal loads. Ignoring a term after estimating it is engineering; ignoring it by habit is how brackets crack during start-up tests that steady-state analysis passed.

## Exercises

1. A turntable spins up from rest to 3.0 rad/s in 5.0 s at constant α. A coin at ρ = 0.20 m: compute Euler and final centrifugal accelerations. Which is larger, and when during spin-up are they equal?
2. A motor rotor radius 0.15 m accelerates at α = 400 rad/s² during start. Compute Euler acceleration at the rim and compare with g. A 0.50 kg component bolted at the rim: what tangential force must its bolts provide in the rotor frame?
3. A flywheel Ω = 300 rad/s is braked to rest in 2.0 s. A sensor at ρ = 0.25 m: compute average Euler acceleration during braking and centrifugal acceleration just before braking starts.
4. Earth day lengthens 2.3 ms per century. Estimate α and Euler acceleration at equator, and the accumulated clock difference over 2000 years qualitatively: why do eclipse records detect what accelerometers cannot?
5. A frame rotates at constant |Ω| = 2.0 rad/s but its axis precesses, direction changing at rate 0.10 rad/s. Estimate |α| and Euler acceleration at ρ = 0.50 m. State the direction character of α relative to Ω.
6. A bead slides on a rod rotating with Ω(t) increasing. List which fictitious terms act on the bead in S', and which do work in S' as it slides outward. Justify each.
7. A carousel rider at ρ = 3.0 m, Ω steady 0.50 rad/s, then brakes with α = −0.10 rad/s² (sign relative to Ω). Compute fictitious acceleration components just after braking starts and the tilt direction of a hanging ornament, qualitatively with angle estimate.
8. Show that Euler force field −mα × **r** is not conservative when α is a fixed nonzero vector, by computing work around a circular loop centred on the axis in the plane perpendicular to α. Relate the result to motor work during spin-up.

## Solutions

1. α = 3.0/5.0 = 0.60 rad/s². Euler acceleration = αρ = 0.60 × 0.20 = 0.12 m/s² throughout spin-up. Final centrifugal = Ω²ρ = 9.0 × 0.20 = 1.8 m/s². Centrifugal larger at the end. Equality when Ω²ρ = αρ, i.e. Ω² = α = 0.60, Ω ≈ 0.77 rad/s, reached at t = Ω/α ≈ 1.3 s. Early spin-up is Euler-dominated; late is centrifugal-dominated.
2. Euler acceleration = 400 × 0.15 = 60 m/s², about 6.1 g. Tangential force on 0.50 kg component = 0.50 × 60 = 30 N, in addition to centrifugal loading that grows with Ω². Bolt design must include start transients.
3. Average α magnitude = 300/2.0 = 150 rad/s². Euler acceleration = 150 × 0.25 = 37.5 m/s² tangential, direction forward relative to rotation during braking (objects shoved forward, like braking car). Centrifugal before braking: Ω²ρ = 90,000 × 0.25 = 22,500 m/s² outward, about 2290 g. Centrifugal dwarfs Euler here; braking loads matter for tangential fasteners, not because they exceed radial loads.
4. Fractional Ω change per century ≈ −2.3×10⁻³/86,164 ≈ −2.67×10⁻⁸. Per second: divide by 3.16×10⁹ s per century, about −8.5×10⁻¹⁸ s⁻¹. α = Ω × that ≈ 6.2×10⁻²² rad/s². Euler acceleration at equator = αR ≈ 4×10⁻¹⁵ m/s², unmeasurable directly. But phase accumulates quadratically: a clock error growing as (1/2)(rate change)t² over 2000 years reaches hours, shifting where an ancient eclipse was seen. Integration over millennia amplifies what instantaneous measurement cannot see.
5. |α| = |d**Ω**/dt| = Ω × precession rate for perpendicular change: 2.0 × 0.10 = 0.20 rad/s², directed perpendicular to **Ω**. Euler acceleration scale = αρ = 0.20 × 0.50 = 0.10 m/s², with direction −α × **r** varying with position. Constant spin rate does not mean α = 0.
6. Terms: Euler (α nonzero, tangential), centrifugal (outward), Coriolis (bead moving outward in S', so −2**Ω** × **v'** tangential backward). Work in S': centrifugal does work as ρ grows (potential −(1/2)mΩ²ρ², though Ω changing complicates the energy statement); Coriolis does no work, perpendicular to **v'**; Euler force is tangential while bead displacement is radial if constrained to the rod, so Euler does no work on the constrained bead either — the rod's normal force cancels Euler plus Coriolis tangentially. If unconstrained, Euler could do work on tangential motion.
7. Centrifugal: Ω²ρ = 0.25 × 3.0 = 0.75 m/s² outward. Euler: |α|ρ = 0.10 × 3.0 = 0.30 m/s² forward (braking shoves rider forward tangentially). Resultant horizontal fictitious acceleration magnitude √(0.75² + 0.30²) ≈ 0.81 m/s². Ornament tilts along effective gravity: angle from vertical atan(0.81/9.81) ≈ 4.7°, displaced outward and forward. As Ω falls, centrifugal shrinks as Ω² while Euler persists until stop.
8. On a circle radius ρ perpendicular to α, Euler force is tangential with constant magnitude mαρ, same rotational sense all around. Work around full loop = force × circumference = mαρ × 2πρ = 2πmαρ², nonzero. A conservative field gives zero around any closed loop, so Euler field is not conservative; no potential exists. Physically, the motor does net work each revolution during spin-up, increasing rotational kinetic energy; the loop integral is that bookkeeping in S'.

## Essay prompts

1. Explain the carousel spin-up shove to a shopkeeper as the rotational version of being pressed into a car seat, and say why it vanishes at steady speed while the outward effect remains.
2. Design cases are often transients. Give two machines where start or stop loads exceed steady loads, identify the Euler-term role, and say what you would measure in a test to catch it.
3. Earth's α is absurdly small yet measurable through ancient eclipses. Explain accumulation versus instantaneous measurement, and name another physical quantity detected by integration over long times rather than direct sensing.

## Summary

Euler force −mα × **r**, with α = d**Ω**/dt, is the tangential fictitious force present only when rotation changes in rate or axis direction. It completes the equation m**a'** = **F**_real − m**A**_origin − mα × **r** − m**Ω** × (**Ω** × **r**) − 2m**Ω** × **v'**. Estimate each acceleration scale — A, αρ, Ω²ρ, 2Ωv' — and keep terms above tolerance, stating drops explicitly.

What you can now do: analyse spin-up and braking loads, distinguish Euler-dominated early transients from centrifugal-dominated steady rotation, and assemble the full rotating-frame equation for a stated frame.

Forward link: Topic 7 applies the assembled equation to Earth, where α is negligible and centrifugal plus Coriolis reshape gravity and pendulum motion; rigid-body dynamics reuses α for torque (mech-rigid-body).
