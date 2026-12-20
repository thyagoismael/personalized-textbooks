# 5. Weight, Normal Force, and Tension

Three forces appear in almost every problem in this sprint, and each is routinely misunderstood in a specific way. Weight is confused with mass. The normal force is assumed to always equal weight. Tension is assumed to be the same thing as the weight of whatever hangs from the rope. This topic gives each force its exact rule.

## Weight

**Weight** is the gravitational force Earth exerts on an object: W = mg, directed down, where m is mass in kilograms and g = 9.8 m/s² near Earth's surface. A 70 kg person weighs 686 N. Mass is a property of the object and travels with it; weight depends on local gravity. On the Moon (g ≈ 1.6 m/s²) the same person weighs about 112 N but still has mass 70 kg and the same inertia. A bathroom scale actually measures the normal force it exerts on you and divides by g to display "kilograms" — which is why scales lie in elevators and on the Moon, while a balance comparing masses does not.

g varies slightly with altitude and latitude (about 9.78 to 9.83 m/s²), and in orbit it is nearly as strong as on the ground: astronauts float not because gravity vanished but because they and their station fall together. For this sprint, g = 9.8 m/s² everywhere unless stated.

## Normal force

The **normal force** N is the push a surface exerts on an object, directed perpendicular ("normal") to the surface, away from it. It is a contact force arising from microscopic compression of the surface, and it adjusts itself to whatever value prevents the object from penetrating the surface — subject to the equations of motion. It is not defined as mg. Cases:

- Flat floor, object at rest or moving horizontally, no other vertical forces: N = mg.
- Extra downward push F on the object: N = mg + F. Pull up with force F (less than mg): N = mg − F.
- Slope at angle θ: N = mg cos θ (Topic 4), less than mg.
- Elevator accelerating up at a: N = m(g + a), greater than mg. Accelerating down: N = m(g − a). In free fall, a = g and N = 0 — weightlessness, with gravity fully present.

> **Misconception:** "The normal force is the reaction to weight, so N = mg always." Weight's pair is the object's gravitational pull on Earth (Topic 3). The normal force's pair is the object's push on the surface. They are different interactions, and they are equal only when vertical acceleration is zero and no other vertical forces act. In an accelerating elevator N ≠ mg while both pairs remain exactly equal within themselves. Memorizing "N = mg" instead of deriving N from ΣFy = may is the error; always derive it.

The quantity N/m − g, or N itself, is what you *feel* as weight: your body senses contact forces, not gravity directly. Apparent weight is N. Pilots pulling out of a dive feel N several times mg; passengers in a dropping elevator feel N shrink. Engineers specify structures and restraints in "g's" for exactly this reason.

## Tension

**Tension** T is the pulling force a rope, cable, or chain exerts on an object, directed along the rope away from the object. A rope can only pull, never push; if the equations demand negative tension, the rope is slack and T = 0.

For an **ideal rope** — massless and unstretchable — tension is the same throughout its length, even around a massless, frictionless pulley, which changes the rope's direction without changing T. Real ropes have mass and stretch; a heavy hanging chain has more tension at the top (it supports the chain below) than at the bottom. The idealization is excellent when rope mass is small compared with the load, which is most textbook and many engineering cases, but a crane cable lifting near its limit, or a long elevator cable, needs its own weight counted.

Tension equals the hanging weight only when the load is at rest or moving at constant velocity. Accelerating a load upward at a requires T = m(g + a); lowering with downward acceleration a requires T = m(g − a). This is why crane operators accelerate loads gently: the cable and structure feel m(g + a), not mg.

## Worked example 1: elevator apparent weight

A 70 kg person stands on a scale in an elevator. Find the scale reading (N) when the elevator (a) accelerates up at 2.0 m/s², (b) moves up at constant speed, (c) accelerates down at 2.0 m/s², (d) falls freely (cable cut, ignore air).

FBD: weight 686 N down, N up. ΣFy = N − 686 = ma with up positive.
(a) a = +2.0: N = 686 + 140 = 826 N; scale displays 826/9.8 ≈ 84 kg.
(b) a = 0: N = 686 N, displays 70 kg. Constant velocity up feels identical to rest.
(c) a = −2.0: N = 686 − 140 = 546 N, displays about 56 kg.
(d) a = −9.8: N = 0. The scale falls with the person and pushes not at all.

Check: N changes only with acceleration, never with velocity. The person cannot tell, from the scale alone, whether case (a) is speeding up going up or slowing down going down — same acceleration, same N.

## Worked example 2: crane cable

A crane lifts a 500 kg load. The cable's safe working limit is 6,500 N. What is the largest upward acceleration allowed? What tension results from accelerating up at 1.0 m/s²?

Weight = 4,900 N. At a = 1.0: T = m(g + a) = 500 × 10.8 = 5,400 N. At the limit: 6,500 = 500 × (9.8 + a), so a = 3.2 m/s². Check: that is about a third of g — a brisk start for a crane. The margin between 4,900 N static and 6,500 N limit is the entire budget for acceleration, jerks, and safety factor. Real ratings include large safety factors precisely because dynamic loads exceed static weight.

## Worked example 3: normal force with an angled push

A 20 kg crate is pushed by a force of 100 N directed 30° below horizontal. It slides at constant velocity. Find N and friction.

Components: push forward 100 cos 30° ≈ 87 N, push down 100 sin 30° = 50 N. Vertically ay = 0: N = mg + 50 = 196 + 50 = 246 N. Horizontally ΣFx = 0 (constant velocity): friction = 87 N backward. Check: pushing down-and-forward presses the crate into the floor, raising N and therefore raising the friction it can exert (Topic 6) — pushing a heavy crate is often worse than pulling it at an upward angle, which unloads the floor. Furniture movers know this in their backs; now you know it in equations.

## Exercises

Use g = 9.8 m/s².

1. A 12 kg toolbox: find its mass and weight on Earth, and its weight on Mars (g = 3.7 m/s²). If you push it sideways on Mars with the same net force as on Earth, how does its acceleration compare?
2. A 60 kg person stands on a scale in an elevator accelerating downward at 3.0 m/s². Find N and the displayed "kilograms." Is the elevator necessarily moving downward? Explain.
3. A 40 kg crate rests on a flat floor. A worker pulls up on it with 150 N (not enough to lift it). Find N. How hard must the worker pull to make N = 0, and what happens just beyond that?
4. A 25 kg block sits on a 37° slope (cos 37° ≈ 0.80). Find N and compare with its weight. At what slope angle would N be half the weight?
5. A cable lifts an 800 kg load at constant velocity, then accelerates it upward at 0.50 m/s², then lowers it with downward acceleration 0.50 m/s². Find the tension in each phase.
6. A 5.0 kg mass hangs from a rope over a pulley; the other end is pulled down with a force of 70 N. Find the mass's acceleration and direction. (Ideal rope and pulley.)
7. A 30 kg child sits on a swing; at the bottom of the arc the chains exert 450 N upward. Find the child's acceleration at that instant and its direction. Weight is 294 N.
8. A heavy chain of mass 10 kg hangs vertically holding a 20 kg load at its bottom, all at rest. Find the tension at the bottom of the chain and at the top. Why do they differ, and when is the difference negligible?

## Solutions

1. Mass 12 kg everywhere. Weight on Earth 118 N; on Mars 44 N. Sideways acceleration for a given net force depends on mass only, so it is the same on Mars. Weight changes, inertia does not.
2. N = m(g − a) = 60 × 6.8 = 408 N; display 408/9.8 ≈ 42 kg. No: downward acceleration also occurs when moving up and slowing down. The scale senses acceleration, not velocity.
3. N = mg − 150 = 392 − 150 = 242 N. N reaches zero when the pull equals mg = 392 N; beyond that the crate lifts off and accelerates upward, and the floor exerts nothing.
4. N = mg cos 37° = 245 × 0.80 = 196 N, versus weight 245 N. N = mg/2 requires cos θ = 0.5, θ = 60°.
5. Constant velocity: T = mg = 7,840 N. Accelerating up: T = 800 × 10.3 = 8,240 N. Lowering with downward acceleration: T = 800 × 9.3 = 7,440 N. A modest 0.5 m/s² changes tension by 400 N each way.
6. Tension in the rope is 70 N throughout (ideal). On the mass: ΣFy = 70 − 49 = 21 N up, a = 21/5.0 = 4.2 m/s² upward. The pull exceeds the weight, so the mass accelerates up.
7. ΣFy = 450 − 294 = 156 N up; a = 156/30 = 5.2 m/s² upward, toward the center of the arc. Even though velocity is horizontal at the bottom, acceleration is vertical — another case of acceleration not pointing along motion.
8. Bottom tension supports only the load: 196 N. Top tension supports load plus chain: 30 × 9.8 = 294 N. Tension varies along a massive rope because each segment supports everything below it. Negligible when rope mass is small compared with the load — here it is half the load, so it is not negligible.

## Essay prompts

1. Astronauts in orbit float, yet gravity there is about 90% of its surface value. Explain using N and free fall, and say what a bathroom scale under an astronaut's feet would read and why.
2. "Tension in a rope equals the weight hanging from it." List every assumption hidden in that sentence and give a practical case (crane, elevator, towing) where violating one assumption matters for safety.
3. Explain apparent weight to someone who has felt an elevator drop. Why does the body sense N rather than gravity, and what does that imply for designing seats, restraints, and amusement rides?

## Summary

Weight W = mg is Earth's pull; mass is inertia and does not change with location. Normal force is a surface's perpendicular push, found from ΣF(perpendicular) = m a(perpendicular), equal to mg only in the simplest case. Tension is a rope's pull along itself, uniform in an ideal rope, equal to mg only at zero acceleration. Apparent weight is N.

**What you can now do:** compute weight anywhere; derive N for floors, slopes, elevators, and angled pushes; compute tension for lifting, lowering, and accelerating loads; state when ideal-rope assumptions fail.

**Forward link:** Topic 6 needs N: maximum friction is proportional to it. Topic 8 combines tension and normal force in pulleys and connected bodies. Later, mech-rotation reuses N and T as centripetal forces.
