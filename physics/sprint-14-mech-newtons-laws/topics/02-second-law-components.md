# 2. Newton's Second Law in Components

Push an empty shopping cart and it jumps forward. Push the same cart loaded with cement bags, with the same effort, and it barely accelerates. Push twice as hard and the acceleration doubles. These two observations — acceleration proportional to net force, inversely proportional to mass — are the second law, the working equation of this whole sprint.

## The law

**Newton's second law:** the vector sum of the forces on an object equals its mass times its acceleration.

ΣF = ma

The **newton** is defined so this equation has no extra constant: 1 N is the net force that accelerates 1 kg at 1 m/s². So 1 N = 1 kg·m/s², and you can always check an answer's units against that.

Three consequences matter more than the formula itself.

First, it is the *net* force that appears. Ten forces can act; only their vector sum determines acceleration. A large push opposed by nearly equal friction produces a small acceleration, and the equation sees only the difference.

Second, acceleration points in the direction of the net force, always. Not the direction of motion, not the direction of the biggest single force — the direction of the sum. A projectile moving up and forward accelerates straight down, because gravity is (nearly) the only force.

Third, mass is the proportionality constant between force and acceleration. This is the quantitative version of inertia from Topic 1: for a given net force, double the mass, half the acceleration.

> **Misconception:** "F = ma means the object exerts a force ma, or that ma is one of the forces to draw." No. ma is not a force; it is the *result* of the net force. When you list forces on a diagram (Topic 4), you list pushes and pulls by identifiable objects — Earth, rope, floor, air. Writing "ma" as an extra arrow double-counts and breaks every equation. The equation ΣF = ma says: add the real forces, set the sum equal to mass times acceleration.

## Components: one vector equation, two scalar equations

In two dimensions, choose axes x and y, resolve every force into components, and apply the law separately along each axis:

ΣFx = m ax
ΣFy = m ay

The axes are your choice. Choose them to make the problem easy: along the motion, along a slope, horizontal/vertical — whatever makes the most forces lie on axes and the acceleration have only one nonzero component. A force F at angle θ from the x-axis has components Fx = F cos θ and Fy = F sin θ (signs from the diagram). Acceleration components work the same way.

This separation is powerful: motion along x depends only on forces along x. A ball thrown horizontally falls with ay = −g while ax = 0, which is why projectile motion splits into independent pieces, as kinematics already showed.

## Worked example 1: push against friction

A 20 kg crate on a floor is pushed horizontally with 100 N. Friction opposes with 30 N. Find the acceleration, and the speed after 4.0 s from rest.

Net force: ΣFx = 100 − 30 = 70 N. Then a = ΣF/m = 70/20 = 3.5 m/s² in the push direction. Vertically, gravity and the floor's push cancel (ay = 0), so they do not affect the horizontal motion. Speed after 4.0 s: v = v0 + at = 0 + 3.5 × 4.0 = 14 m/s. Check units: N/kg = (kg·m/s²)/kg = m/s², correct. Check size: 14 m/s is 50 km/h, fast for a crate — the push is strong and sustained, so the number is a warning that real pushes do not stay constant, not an arithmetic error. Limiting case: if friction were 100 N, a = 0 and the crate would move at constant speed or stay put, matching Topic 1.

## Worked example 2: angled pull

A 10 kg sled is pulled by a rope with tension 50 N at 37° above horizontal (cos 37° ≈ 0.80, sin 37° ≈ 0.60). Friction is 10 N backward. Find the acceleration. The sled stays on the ground.

Components of tension: Tx = 50 × 0.80 = 40 N forward, Ty = 50 × 0.60 = 30 N up. Horizontally: ΣFx = 40 − 10 = 30 N, so ax = 30/10 = 3.0 m/s². Vertically ay = 0, so ΣFy = 0: the floor's upward push plus 30 N of rope lift balance the weight mg = 98 N, meaning the floor pushes with only 68 N. Pulling at an angle partly lifts the sled, reducing how hard it presses on the ground — which, in Topic 6, will also reduce friction. Check: if θ = 0, all 50 N would pull forward and ax would be 4.0 m/s²; angling the rope trades forward pull for lift. That trade is sometimes worth it.

## Worked example 3: finding a force from motion

A 1,200 kg car accelerates from 0 to 27 m/s (about 97 km/h) in 9.0 s on a flat road. What average net force acts on it? If drag and rolling resistance average 600 N backward, what average forward thrust must the road exert on the tires?

Average acceleration: a = 27/9.0 = 3.0 m/s². Net force: ΣF = ma = 1,200 × 3.0 = 3,600 N forward. Thrust must overcome resistance and still leave 3,600 N net, so thrust = 3,600 + 600 = 4,200 N. Check: 4,200 N is roughly the weight of a 430 kg mass; a car tire-road contact delivering that is plausible. Note who pushes the car forward: the road, via friction on the driven tires. The engine turns the wheels; the road provides the external force. Without that external force — on perfect ice — the wheels spin and the car does not accelerate, however powerful the engine.

## Using the law in both directions

Problems come in two directions. Given forces, find acceleration, then use kinematics for velocity and position. Given motion (acceleration measured or computed from kinematics), find the net force, then work backward to an unknown individual force. The second direction is how engineers measure forces they cannot put a gauge on: weigh the acceleration, multiply by mass.

Also note what the law does not say. It does not say velocity is proportional to force. A constant net force produces constantly *increasing* velocity. It does not say a bigger force means a bigger speed at this instant; it means a bigger rate of change of speed. Confusing force with velocity is the single most common error in this subject, and Topic 1 was the antidote.

## Exercises

Use g = 9.8 m/s² where needed.

1. A net force of 240 N accelerates a 60 kg object. Find the acceleration. What net force would give the same object an acceleration of 2.0 m/s²?
2. A 5.0 kg box is pushed with 40 N forward while friction exerts 15 N backward. Find its acceleration and its velocity after 3.0 s starting from rest.
3. Two horizontal forces act on a 4.0 kg mass: 30 N east and 18 N west. Find the net force and acceleration, with direction. A third force of 12 N west is added; now what happens to the motion if the mass was moving east?
4. A 2.0 kg object has acceleration components ax = 3.0 m/s² and ay = −4.0 m/s². Find the components and magnitude of the net force.
5. A rope pulls a 25 kg crate with 100 N at 53° above horizontal (cos 53° ≈ 0.60, sin 53° ≈ 0.80). Friction is 20 N. Find ax, and the upward force from the floor.
6. A 70 kg person in an elevator: the floor pushes up with 840 N. Find the person's acceleration and state whether the elevator is speeding up going up, slowing down going up, or another option. (Weight = 686 N.)
7. A 0.15 kg ball is struck and accelerates from rest to 30 m/s in 0.010 s (assume constant acceleration during contact). Find the average net force during the hit and compare it with the ball's weight.
8. A truck of mass 3,000 kg brakes from 20 m/s to rest in 50 m at constant acceleration. Find the acceleration and the average net braking force. Check the force against the truck's weight as a ratio.

## Solutions

1. a = 240/60 = 4.0 m/s². For a = 2.0 m/s², ΣF = 60 × 2.0 = 120 N. Half the acceleration, half the net force.
2. ΣF = 40 − 15 = 25 N; a = 25/5.0 = 5.0 m/s². v = 0 + 5.0 × 3.0 = 15 m/s. Check: strong acceleration; a real push would not be sustained that long.
3. ΣF = 30 − 18 = 12 N east; a = 12/4.0 = 3.0 m/s² east. With the extra 12 N west, ΣF = 0, so the mass continues east at constant velocity. It does not stop; zero net force preserves velocity.
4. ΣFx = 2.0 × 3.0 = 6.0 N; ΣFy = 2.0 × (−4.0) = −8.0 N. Magnitude = √(6² + 8²) = 10 N. The 3-4-5 triangle is the check.
5. Tx = 100 × 0.60 = 60 N; ΣFx = 60 − 20 = 40 N; ax = 40/25 = 1.6 m/s². Ty = 80 N up; weight = 245 N; ay = 0, so floor push = 245 − 80 = 165 N.
6. ΣFy = 840 − 686 = 154 N up; a = 154/70 = 2.2 m/s² upward. The elevator could be speeding up while rising or slowing down while descending; acceleration direction alone does not fix velocity direction.
7. a = 30/0.010 = 3,000 m/s². ΣF = 0.15 × 3,000 = 450 N. Weight = 1.47 N, so the hit force is about 300 times the weight. Short contact times mean large forces; this is why padding, which stretches the time, protects.
8. From v² = v0² + 2aΔx: 0 = 400 + 100a, so a = −4.0 m/s². ΣF = 3,000 × (−4.0) = −12,000 N, i.e. 12 kN backward. Weight = 29,400 N; the braking force is about 0.41 of the weight, consistent with a = 0.41g.

## Essay prompts

1. A student writes: "The car moves forward, so the net force must point forward; when it brakes, the net force points backward, so it must start moving backward." Correct both halves, with one everyday example each.
2. Explain why ΣF = ma is really two (or three) separate equations, and why choosing axes cleverly is a physical decision, not just algebra. Use the angled sled or a slope as your example.
3. An engineer can measure acceleration easily (phone accelerometer) but not internal forces. Explain how the second law turns acceleration measurements into force estimates, and give one situation where that estimate would mislead.

## Summary

ΣF = ma, with ΣF the vector sum of real forces on the object. Components along chosen axes obey separate equations ΣFx = max and ΣFy = may. Acceleration follows the net force, not the velocity. Mass converts between force and acceleration, and 1 N = 1 kg·m/s² keeps units honest.

**What you can now do:** compute acceleration from forces and forces from acceleration; split angled forces into components; explain why a cruising vehicle and a resting book both have ΣF = 0 despite large individual forces.

**Forward link:** Topic 3 asks where forces come from — always in pairs between two objects. Topic 4 turns this topic into a drawing discipline. Later, mech-work-energy and mech-momentum-collisions repackage ΣF = ma into conservation laws.
