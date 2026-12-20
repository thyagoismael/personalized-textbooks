# 1. Linear Momentum and Impulse

A loaded truck rolling at 15 m/s through an equatorial town is harder to stop than a small car at 30 m/s, even though the car is twice as fast. Speed alone does not measure "how much motion" must be removed. Mass matters too, and direction matters: a truck heading east and an identical truck heading west do not add up to twice the problem for a barrier facing one of them; their motions are opposite. The quantity that combines mass, speed, and direction into one bookkeeping number is **linear momentum**. This sprint is mostly about tracking that number through pushes, crashes, explosions, and rockets, because it obeys a conservation law that survives even when forces are violent and unknown.

## Definition

The **linear momentum** of a particle of mass m moving with velocity **v** is

**p** = m**v**.

Momentum is a vector: same direction as velocity, magnitude m times speed. Its SI unit is kg·m/s. There is no special named unit. A 70 kg person walking at 1.4 m/s has p = 98 kg·m/s. A 0.15 kg ball thrown at 40 m/s has p = 6.0 kg·m/s. A 1000 kg car at 30 m/s (108 km/h) has p = 30,000 kg·m/s. A 8000 kg truck at 15 m/s has p = 120,000 kg·m/s, four times the car, despite half the speed. That is why stopping distance, barrier design, and crash severity care about mass as much as speed.

Momentum is not kinetic energy. Kinetic energy K = (1/2)mv² is a scalar and grows with the square of speed. The car above has K = (1/2)(1000)(30²) = 450,000 J. The truck has K = (1/2)(8000)(15²) = 900,000 J, only twice the car, while its momentum is four times. Two objects can have equal momentum and very different kinetic energy, or equal kinetic energy and very different momentum. Keep the two ledgers separate: momentum tracks directed motion and is conserved in collisions; kinetic energy tracks capacity to do work and often is not conserved. Much of this sprint is learning which ledger to use when.

A useful relation connects them: since p = mv, K = p²/(2m). For a fixed momentum, a lighter object carries more kinetic energy. A bullet and a slowly recoiling rifle will illustrate this later: equal and opposite momenta, but the bullet gets almost all the energy because its mass is tiny.

## Impulse: momentum delivered by a force

Forces change momentum. **Impulse** is the total push of a force over the time it acts. For a constant force **F** acting for a time interval Δt, the impulse is

**J** = **F** Δt.

For a force that varies with time, impulse is the integral, which geometrically is the area under a force-versus-time graph:

**J** = ∫ **F** dt, from t₁ to t₂.

Impulse is also a vector, with unit N·s, which is the same as kg·m/s: 1 N·s = 1 (kg·m/s²)·s = 1 kg·m/s. That unit equality is not a coincidence; Topic 2 shows impulse equals the change in momentum. For now, treat impulse as "momentum delivered." A hammer blow, a rocket burn, a foot kicking a ball, and a seat belt restraining a passenger are all impulse deliveries, differing in force size and duration.

Graph reading matters. If a force-time graph is a triangle peaking at 600 N over 0.020 s, the impulse is the triangle area, (1/2)(600)(0.020) = 6.0 N·s, not 600 × 0.020 = 12 N·s. Peak force alone tells you little; the area is what changes the motion. Engineers who design airbags, padding, and landing gear are, in effect, sculpting that area's shape: same area, spread over longer time, lower peak.

## Components and sign discipline

Because momentum is a vector, work component by component. Choose axes, assign signs, and never mix magnitudes from different directions. If east is +x, a 2 kg cart moving west at 3 m/s has pₓ = −6 kg·m/s. Its speed is 3 m/s and |**p**| = 6 kg·m/s, but the signed component is −6. Most collision errors are sign errors, not algebra errors. Write the sign convention in words at the start of every problem: "+x to the right." Then a negative answer is information, not a mistake.

In two dimensions, pₓ = mvₓ and p_y = mv_y separately. A 0.50 kg ball moving at 10 m/s at 37° above horizontal has vₓ ≈ 8.0 m/s and v_y ≈ 6.0 m/s, so pₓ ≈ 4.0 and p_y ≈ 3.0 kg·m/s. The magnitude is 5.0 kg·m/s, as 3-4-5 triangles promise. Each component will obey its own conservation rule later; a collision can conserve pₓ while an external impulse changes p_y, for example when gravity acts during a long interaction.

> **Misconception:** "Momentum is just another word for kinetic energy, or for force." No. Momentum is a state quantity, m**v**, possessed by a moving object even with no force acting. Force is an interaction; impulse is force accumulated over time; kinetic energy is a scalar (1/2)mv². A coasting truck has large momentum and zero net force. Confusing these produces wrong predictions: doubling speed doubles momentum but quadruples kinetic energy, and stopping the truck requires a fixed impulse (its momentum) but the work required equals its kinetic energy, a different number answering a different question — how long or how hard to push, versus over what distance.

## Worked example 1: comparing two vehicles

Which is harder to stop, in momentum terms: a 1200 kg car at 25 m/s, or a 300 kg motorcycle with rider at 40 m/s? Car: p = 1200 × 25 = 30,000 kg·m/s. Motorcycle: p = 300 × 40 = 12,000 kg·m/s. The car needs 2.5 times the impulse to stop. Check energies: car K = (1/2)(1200)(625) = 375,000 J; motorcycle K = (1/2)(300)(1600) = 240,000 J. The car also has more energy, but only by a factor 1.56. If brakes supply the same retarding force, stopping time scales with momentum (car 2.5 times longer) while stopping distance scales with energy (car 1.56 times farther). Units check: kg × m/s = kg·m/s for p; kg × (m/s)² = J for K. Limiting case: if the motorcycle speed rose to 100 m/s, its momentum would equal the car's, but its energy would be 1,500,000 J, four times the car's. Same impulse to stop, far more work to absorb. That distinction is real in barrier and brake design.

## Worked example 2: impulse from a graph

A sensor records the force of a bat on a 0.15 kg ball: force rises linearly from 0 to 900 N in 1.0 ms, then falls linearly to 0 at 3.0 ms. Find the impulse and, if the ball was initially at rest in the bat's frame for simplicity, its speed after. The graph is a triangle with base 0.0030 s and height 900 N. Area J = (1/2)(0.0030)(900) = 1.35 N·s. If all of it becomes ball momentum, v = J/m = 1.35/0.15 = 9.0 m/s. Check magnitude: real bat-ball contact lasts about 1 ms with peak forces of tens of thousands of newtons, giving impulses near 6–9 N·s and exit speeds near 40–60 m/s. Our gentler numbers are self-consistent but small; the method, area under F–t, is the point. Note the peak, 900 N, is about 600 times the ball's weight (1.5 N), yet acts so briefly that the speed change is modest. Short and violent is normal in collisions.

## Exercises

1. A 70 kg cyclist plus bicycle (total 85 kg) moves at 8.0 m/s east. Find momentum magnitude and kinetic energy.
2. A 0.020 kg bullet moves at 400 m/s. A 4.0 kg rifle recoils. If their momentum magnitudes are equal, find each momentum and each kinetic energy.
3. Two carts: A, 3.0 kg at +4.0 m/s; B, 2.0 kg at −6.0 m/s. Find each momentum and the total momentum. (+x to the right.)
4. A constant force of 50 N pushes a crate for 0.40 s. Find the impulse. If the crate mass is 10 kg and it starts from rest on a frictionless floor, what speed does it reach, assuming this is the only horizontal force?
5. A force-time graph is a rectangle: 200 N for 0.050 s, then 0. A second graph is a triangle peaking at 400 N with base 0.050 s. Compare impulses.
6. A 0.50 kg ball has velocity components vₓ = −6.0 m/s, v_y = 8.0 m/s. Find pₓ, p_y, |**p**|, and the direction angle from the +x axis.
7. An object has momentum 24 kg·m/s and kinetic energy 48 J. Find its mass and speed.
8. A 1500 kg car at 20 m/s and a 500 kg car at 20 m/s: compare momenta and kinetic energies. Then find the speed at which the light car would match the heavy car's momentum, and its kinetic energy then.

## Solutions

1. p = 85 × 8.0 = 680 kg·m/s east. K = (1/2)(85)(64) = 2720 J.
2. Bullet p = 0.020 × 400 = 8.0 kg·m/s; K = (1/2)(0.020)(160,000) = 1600 J. Rifle speed = 8.0/4.0 = 2.0 m/s; K = (1/2)(4.0)(4) = 8.0 J. Equal momenta, energy ratio 200:1, the inverse mass ratio, as K = p²/(2m) predicts.
3. p_A = +12 kg·m/s; p_B = −12 kg·m/s; total 0. They carry equal opposite momenta; if they stick together later, the result is at rest (Topic 5).
4. J = 50 × 0.40 = 20 N·s. v = J/m = 2.0 m/s. Check with acceleration: a = 5.0 m/s² for 0.40 s gives Δv = 2.0 m/s. Consistent.
5. Rectangle: 200 × 0.050 = 10 N·s. Triangle: (1/2)(400)(0.050) = 10 N·s. Equal impulse, different peak force. Peak is not the whole story.
6. pₓ = −3.0, p_y = +4.0 kg·m/s; |**p**| = 5.0 kg·m/s; angle = 180° − 53° = 127° from +x.
7. K = p²/(2m) gives m = p²/(2K) = 576/96 = 6.0 kg. v = p/m = 4.0 m/s. Check: (1/2)(6)(16) = 48 J.
8. Heavy: p = 30,000 kg·m/s, K = 300,000 J. Light: p = 10,000, K = 100,000 J. To match momentum, light car needs v = 30,000/500 = 60 m/s; then K = (1/2)(500)(3600) = 900,000 J, three times the heavy car's energy at equal momentum.

## Essay prompts

1. Explain to a shopkeeper why a slow loaded truck can be harder to stop than a fast small car, and why "harder to stop" still needs two numbers (impulse and energy), not one.
2. A padded dashboard and a steel dashboard stop a passenger's head with the same change in momentum. What differs, and why does padding reduce injury? Answer in terms of force-time area and peak force.
3. Why is momentum a vector while kinetic energy is a scalar, and what prediction would go wrong if momentum were treated as a scalar in Exercise 3?

## Summary

Momentum **p** = m**v** is a vector in kg·m/s, distinct from kinetic energy K = p²/(2m). Impulse **J** = ∫**F** dt is the area under a force-time graph, in N·s = kg·m/s, and represents momentum delivered. Sign and component discipline prevent most errors.

**What you can now do:** compute momenta and impulses, read impulse from an F–t graph, and distinguish momentum questions from energy questions.

**Forward:** Topic 2 proves impulse equals momentum change; conservation (Topic 3) then powers all collision analysis and, later, mech-rotation's angular momentum.
