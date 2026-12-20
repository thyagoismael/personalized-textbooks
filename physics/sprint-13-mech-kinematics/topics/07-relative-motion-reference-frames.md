# 7. Relative Motion and Reference Frames

You sit in a train moving at 20 m/s and toss a ball straight up; it lands back in your hand. To you, the ball went up and down. To a person on the platform, the ball followed a parabola, moving forward at 20 m/s the whole time. Both descriptions are correct. Motion is not absolute; it is measured relative to a **reference frame** — a coordinate system, possibly moving, from which positions are measured. This topic makes frame changes systematic. We use g = 9.8 m/s² where gravity appears; note gravity's acceleration is the same in both frames above, a fact with deep consequences later.

## Frames and the velocity transformation

Call the platform frame S and the train frame S′, moving at constant velocity V relative to S (say V = 20 î m/s). A position measured in S, r, relates to the position in S′, r′, by r = r′ + V·t (if origins coincide at t = 0). Differentiate: v = v′ + V. Differentiate again: a = a′, because V is constant. These are the **Galilean transformations**, the frame-change rules of classical mechanics.

Read the middle equation carefully: velocity of object relative to S equals velocity relative to S′ plus velocity of S′ relative to S. The ball tossed up in the train: v′ = (0, v₀y − g·t); add V = (20, 0) to get v = (20, v₀y − g·t) in the platform frame — exactly the projectile of Topic 6. Acceleration is the same in both frames: a = a′ = (0, −g). Frames moving at constant velocity relative to each other agree on accelerations, hence on Newton's laws. Such frames are **inertial frames**. A frame that accelerates (braking train, turning car) is non-inertial; objects appear to accelerate without forces, the familiar lurch. That distinction becomes central in the next sprint.

Notation that prevents errors: v_AB means velocity of A relative to B. Then v_AC = v_AB + v_BC. The subscripts chain like fractions cancelling. Velocity of A relative to B is the negative of B relative to A: v_AB = −v_BA.

## Worked example 1: river crossing

A boat moves at 4.0 m/s relative to the water. The river flows east at 3.0 m/s relative to the bank. The river is 200 m wide (north–south). (a) If the boat heads due north, where does it land and how long does crossing take? (b) What heading lands it directly opposite the start, and how long then?

(a) v_boat,bank = v_boat,water + v_water,bank = (3.0, 4.0) m/s. Crossing time depends only on the northward component: 200/4.0 = 50 s. Eastward drift: 3.0 × 50 = 150 m downstream.
(b) Head at angle φ west of north so the eastward component cancels the current: 4.0 sin φ = 3.0, sin φ = 0.75, φ = 48.6°. Northward component: 4.0 cos 48.6° = 2.65 m/s. Crossing time: 200/2.65 = 75.6 s. Landing opposite costs time, because part of the boat's speed fights the current. Check feasibility: this requires boat speed greater than current speed. If the current were 5.0 m/s, no heading could cancel it; the best you can do is minimise drift. Limits like this are where frame arithmetic earns its keep in navigation.

## Worked example 2: rain and a moving car

Rain falls vertically at 8.0 m/s relative to the ground. A car drives east at 15 m/s. At what angle does rain appear to fall relative to the car, and what speed?

v_rain,car = v_rain,ground − v_car,ground = (0, −8.0) − (15, 0) = (−15, −8.0) m/s. Speed relative to car: √(225 + 64) = √289 = 17 m/s. Angle from vertical: arctan(15/8.0) = 61.9°, slanting toward the car from the front — which is why windscreens, not roofs, take the rain at speed, and why running through rain wets your front. Same mathematics as the boat; only the labels changed.

> **Misconception:** "One of the frames is the true one; the other is an illusion." In classical mechanics there is no privileged inertial frame: the laws take the same form in all of them, and no experiment inside a smoothly moving train detects its constant velocity. A second misconception: adding speeds as scalars. Velocities add as vectors; 4.0 m/s north plus 3.0 m/s east is 5.0 m/s northeast, not 7.0 m/s. Scalar addition works only for collinear motion, with signs.

## Relative velocity in one dimension

On a road, collinear cases still trip people. Two cars approach each other at 25 m/s each: closing speed 50 m/s, which is why head-on collisions are so destructive and why overtaking calculations use relative speed. A car at 30 m/s overtaking a truck at 20 m/s gains at 10 m/s; to clear a combined length of 30 m takes 3.0 s, during which the car travels 90 m relative to the ground — the distance that must be clear of oncoming traffic. Police radar, by contrast, measures speed relative to the ground (or corrects for patrol-car motion). Always ask: relative to what?

Aircraft make the same point with higher stakes. Airspeed (relative to air) determines lift; ground speed determines arrival time. A 250 m/s jet in a 50 m/s tailwind has ground speed 300 m/s eastbound and 200 m/s westbound; the round trip takes longer than in still air, because the slow leg lasts longer — the Topic 1 averaging trap again, now with fuel bills.

## Where Galilean relativity ends

The transformations above assume time is the same in all frames and velocities add without limit. At speeds near the speed of light, c = 3.00 × 10⁸ m/s, both assumptions fail; Einstein's special relativity replaces them, and the velocity-addition rule changes so that c is the same in every inertial frame. For trains, boats, planes, and even orbiting satellites (7.8 km/s), Galilean rules are accurate far beyond measurement needs in kinematics problems — GPS satellites need relativistic clock corrections, but that is a timing precision issue, not a trajectory one at this level. Know the boundary of the model you are using.

## Exercises

1. A train moves east at 22 m/s. A passenger walks west at 1.5 m/s relative to the train. Velocity relative to the ground? If she walks east instead?
2. Two cyclists approach each other, each at 8.0 m/s relative to the ground, initially 160 m apart. How long until they meet? Solve in the ground frame and in one cyclist's frame.
3. A plane's airspeed is 70 m/s; wind blows from the west at 20 m/s (air moving east). The pilot wants a ground track due north. What heading, and what ground speed?
4. A swimmer swims at 1.2 m/s relative to water in a river flowing at 0.80 m/s. River width 60 m. Heading straight across, find crossing time and downstream drift.
5. Rain falls at 10 m/s vertically; a cyclist rides at 6.0 m/s. Angle of rain relative to the cyclist, from vertical?
6. Car A travels east at 28 m/s, car B east at 20 m/s, B initially 100 m ahead. How long until A catches B, and how far does A travel meanwhile?
7. An escalator moves at 0.50 m/s; a person walks up it at 0.80 m/s relative to the steps, same direction. Speed relative to the building? Time to cover 30 m? Compare standing still on it.
8. A ball is thrown at 12 m/s at 60° above horizontal relative to a cart moving east at 5.0 m/s. Find velocity components relative to the ground at launch, and the launch angle in the ground frame.

## Solutions

1. Westward walk: 22 − 1.5 = 20.5 m/s east. Eastward: 22 + 1.5 = 23.5 m/s east.
2. Closing speed 16 m/s; time 160/16 = 10 s. In one cyclist's frame the other approaches at 16 m/s over 160 m: same 10 s. Meeting point: each travels 80 m in the ground frame.
3. Head west of north by φ with 70 sin φ = 20, sin φ = 0.286, φ = 16.6°. Ground speed northward: 70 cos 16.6° = 67.1 m/s.
4. Time 60/1.2 = 50 s. Drift 0.80 × 50 = 40 m downstream.
5. arctan(6.0/10) = 31.0° from vertical, slanting from the front.
6. Relative speed 8.0 m/s; time 100/8.0 = 12.5 s. A travels 28 × 12.5 = 350 m. Overtaking needs a long clear road.
7. Combined 1.3 m/s; time 30/1.3 = 23 s. Standing: 30/0.50 = 60 s.
8. Relative to cart: v_x = 12 cos 60° = 6.0, v_y = 12 sin 60° = 10.4 m/s. Ground frame: v_x = 6.0 + 5.0 = 11 m/s, v_y = 10.4 m/s. Angle arctan(10.4/11) = 43.4° above horizontal. The ground observer sees a flatter trajectory.

## Essay prompts

1. Explain why no experiment inside a smoothly moving, windowless train can detect its constant velocity, and what changes when the train brakes. Connect this to inertial frames.
2. A pilot says headwinds and tailwinds "cancel out" on a round trip. Show with numbers why they do not, and identify the averaging error involved.
3. Where does Galilean velocity addition break down, and what replaces it? Why is the classical rule still the right tool for boats, planes, and projectiles?

## Summary

Velocity is frame-dependent: v = v′ + V between frames in constant relative motion, with vector addition and chained subscripts v_AC = v_AB + v_BC. Acceleration is the same in all inertial frames. River, wind, rain, and overtaking problems are all this one rule with components.

**What you can now do:** transform velocities between frames, solve river-crossing and wind-correction problems, compute closing and overtaking times, and state what an inertial frame is.

**Forward link:** Newton's laws (mech-newtons-laws) hold in inertial frames; rotating frames and circular motion (Topic 8) show acceleration without speed change.
