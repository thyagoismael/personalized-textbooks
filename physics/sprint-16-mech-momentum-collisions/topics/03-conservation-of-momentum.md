# 3. Conservation of Momentum

Two ice skaters push each other apart. Neither has anything to push against except the other, yet both move, in opposite directions, with speeds inversely proportional to their masses. A rifle recoils when it fires. A firework explodes into fragments flying every way, yet the fragments' combined motion still follows the original shell's path. These are not coincidences; they are one law: when no external impulse acts on a system, its total momentum does not change. This law lets you predict collision outcomes without knowing the violent, complicated forces during impact. That is its power.

## System, internal and external forces

First define the **system**: the set of objects you choose to track together. Forces between objects inside the system are **internal**; forces from outside objects are **external**. The choice is yours, but consequences follow. If the system is two colliding carts, the collision forces are internal, while gravity, normal force, and track friction are external. If the system is one cart alone, the other cart's push is external and that cart's momentum alone is not conserved.

Total momentum is the vector sum over all parts: **P** = Σ mᵢ**v**ᵢ. Apply the impulse-momentum theorem to each part and add. Internal forces come in Newton-third-law pairs, equal and opposite, acting for the same time, so their impulses cancel in the total. Only external impulses survive:

Δ**P** = **J**_external,net.

Therefore, if net external impulse is zero, **P** is constant: **conservation of linear momentum**. If external impulse is merely small during a short collision — gravity and friction act, but briefly, while internal forces are huge — total momentum is approximately conserved during the collision, even if it changes before and after. This approximation is the standard licence for collision problems, and you should state it: "collision short, external impulses negligible during impact."

Conservation is component-wise. If external impulse has no x-component, Pₓ is conserved even if P_y changes. A projectile exploding in flight: gravity is external and vertical, so horizontal momentum is conserved through the explosion while vertical momentum keeps changing due to gravity. A cart collision on a horizontal track: gravity and normal force cancel vertically, friction is small and brief, so horizontal momentum is conserved.

## Why this law is deeper than it looks

Momentum conservation follows from Newton's laws plus the third law, but in modern physics it is more fundamental: it reflects that the laws of physics do not depend on where you are in space (translational symmetry), a connection made precise by Noether's theorem. It holds in relativity and quantum mechanics too, where Newton's laws in simple form fail. When you use it for a crash, you are using one of the deepest bookkeeping rules in nature. Kinetic energy has no such status in collisions: internal forces can convert it to heat, sound, and deformation. Momentum cannot be converted away; it can only be transferred to something else, including the Earth.

That last point resolves a puzzle: a ball bouncing off the Earth seems to reverse momentum from nowhere. The Earth receives the opposite momentum change; its velocity change is Δp/M_Earth, utterly negligible, but not zero. Include the Earth in the system and conservation is exact.

## Worked example 1: recoil

A 70 kg skater at rest pushes a 50 kg skater, who moves away at 2.0 m/s east. Find the first skater's velocity, assuming negligible friction during the push. System: both skaters. External horizontal impulse ≈ 0, so Pₓ conserved. Initially Pₓ = 0. After: 50 × 2.0 + 70 × v = 0, so 100 + 70v = 0, v = −1.43 m/s, i.e. 1.43 m/s west. Check: momenta are +100 and −100 kg·m/s. Energies: pushed skater (1/2)(50)(4) = 100 J; pusher (1/2)(70)(2.04) ≈ 71 J. Total kinetic energy rose from 0 to 171 J, supplied by muscles. Momentum conserved, energy not — a pattern to expect whenever internal stored energy (muscles, springs, explosives, fuel) is released.

## Worked example 2: explosion in flight

A 3.0 kg shell moves horizontally at 20 m/s and explodes into two fragments: 1.0 kg moving at 40 m/s in the original direction, and 2.0 kg moving at unknown velocity v (horizontal components, at the instant after explosion). Find v. Horizontal momentum conserved (gravity vertical): initial Pₓ = 60. After: 1.0 × 40 + 2.0v = 60, so 2.0v = 20, v = 10 m/s, still forward but slower. Check plausibility: the light fragment sped up, the heavy slowed; centre of mass (Topic 7) continues at 20 m/s: (1×40 + 2×10)/3 = 20. Correct. Energy: before (1/2)(3)(400) = 600 J; after (1/2)(1)(1600) + (1/2)(2)(100) = 800 + 100 = 900 J. The extra 300 J came from explosive chemical energy. If your explosion calculation ever loses kinetic energy with no sink named, suspect an error; if a sticking collision gains energy with no source named, suspect an error. Energy direction is a free audit.

> **Misconception:** "Momentum is conserved in every collision, period," and its twin, "kinetic energy is conserved in every collision." Both overstate. Momentum of a chosen system is conserved only when net external impulse is zero or negligible over the interval; a ball bouncing off a fixed wall does not conserve the ball's momentum (the wall and Earth are external), though ball-plus-Earth does. Kinetic energy is conserved only in elastic collisions (Topic 4); in most real collisions some becomes heat, sound, and deformation. State your system and your approximation every time; that sentence is where the physics lives.

## A method that prevents most errors

1. Name the system and the interval (just before to just after impact).
2. List external impulses during that interval; justify neglecting or keeping each, per component.
3. Write P_before = P_after for each conserved component, with signed velocities.
4. Solve; then audit with energy: did kinetic energy rise, fall, or stay? Is there a source or sink that explains it?
5. Check limiting cases: equal masses, one mass huge, one initially at rest. Does the answer behave sensibly?

This five-step habit, applied boringly every time, is worth more than cleverness. Collisions are where sign errors and unstated assumptions do their damage.

## Exercises

1. A 0.020 kg bullet at 400 m/s is fired from a 4.0 kg rifle initially at rest (ignore gases). Find recoil speed. Compare kinetic energies.
2. A 60 kg astronaut at rest throws a 5.0 kg tool at 6.0 m/s. Find astronaut recoil speed. If she throws tools repeatedly, what is happening in rocket terms?
3. Cart A, 2.0 kg at 6.0 m/s east, collides with cart B, 4.0 kg at rest; they stick. Find final velocity. (Full treatment in Topic 5; here just use conservation.)
4. A 10 kg shell at rest explodes into 4.0 kg at 30 m/s east and 6.0 kg at unknown velocity. Find it.
5. Two carts approach: 3.0 kg at +5.0 m/s, 3.0 kg at −5.0 m/s. They collide and stick. Final velocity? What happened to kinetic energy?
6. A 1000 kg car at 20 m/s rear-ends a stationary 1500 kg truck; they lock together. Find final speed and kinetic energy before and after.
7. A person of 80 kg stands in a 120 kg boat at rest on still water, then walks... instead, simpler: the person jumps horizontally off the boat at 3.0 m/s relative to the water. Find boat recoil speed. State your system and external-impulse assumption.
8. A 2.0 kg ball moving east at 10 m/s explodes into two 1.0 kg pieces: one moves north at 10 m/s. Find the other's velocity vector. (Conserve both components.)

## Solutions

1. 0 = 0.020 × 400 + 4.0v, v = −2.0 m/s. Energies: bullet 1600 J, rifle 8.0 J (Topic 1, Exercise 2). Chemical energy became mostly bullet energy because K = p²/(2m) favours the light partner.
2. 0 = 5.0 × 6.0 + 60v, v = −0.50 m/s. Repeated throws are a crude rocket: expel mass backward, gain momentum forward (Topic 8).
3. P = 12 kg·m/s; total mass 6.0 kg; v = 2.0 m/s east.
4. 0 = 4.0 × 30 + 6.0v, v = −20 m/s (west). Energies: 1800 J + 1200 J = 3000 J from explosive.
5. Total momentum 0, so final velocity 0. Kinetic energy before: 2 × (1/2)(3)(25) = 75 J; after: 0. All became heat, sound, deformation. Momentum ledger balanced; energy ledger shows the loss.
6. P = 20,000; total mass 2500; v = 8.0 m/s. K before = 200,000 J; after = (1/2)(2500)(64) = 80,000 J. 120,000 J dissipated in crushing metal — which is, grimly, the point of crumple design.
7. System: person plus boat. Horizontal external impulse from water resistance neglected during the short jump. 0 = 80 × 3.0 + 120v, v = −2.0 m/s. In reality water drag then slows the boat; conservation held only during the jump interval.
8. Initial P = (20, 0). Piece 1: (0, 10). So piece 2 momentum = (20, −10), velocity = (20, −10) m/s, speed √500 ≈ 22.4 m/s at angle arctan(10/20) ≈ 26.6° south of east. Energy rose: before 100 J, after 50 + 250 = 300 J, from the explosion.

## Essay prompts

1. Explain why momentum conservation lets you solve a crash without knowing crash forces, and what information it cannot give you (peak force, damage, duration). What extra data would you need for those?
2. A student says a bouncing ball violates momentum conservation because its momentum reverses with nothing pushing it. Correct the error by choosing systems carefully, including the Earth.
3. Internal forces cancel in total momentum but can change total kinetic energy. Explain how both statements are true, using the skater push or an explosion as your example.

## Summary

For a system with zero net external impulse, total momentum **P** = Σmᵢ**v**ᵢ is conserved, component by component. Short collisions usually justify neglecting external impulses during impact. Kinetic energy is a separate ledger, changed by internal energy sources and sinks.

**What you can now do:** set up recoil, explosion, and sticking-collision problems with an explicit system, and audit answers with energy.

**Forward:** Topics 4–6 classify collisions by what happens to kinetic energy; Topic 7 shows the centre of mass moves as if all mass were there.
