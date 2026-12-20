# 4. Free Fall and Vertical Motion

Drop a stone and a sheet of paper from a roof. The stone falls fast and straight; the paper flutters down slowly. For centuries this suggested heavy things naturally fall faster. Galileo's insight, confirmed by vacuum-chamber demonstrations where a feather and a hammer fall together, is that gravity alone accelerates all objects equally; the paper's slowness is air resistance, a separate effect. **Free fall** means motion under gravity alone, air resistance neglected. It is constant-acceleration motion with a specific value: near Earth's surface, g = 9.8 m/s², used consistently throughout this sprint. (The exact value varies slightly with latitude and altitude, 9.78–9.83 m/s²; 9.8 is our working value.)

## Setting up vertical motion

Choose up as positive. Then a = −g = −9.8 m/s² always, whether the object rises, falls, or sits at the top of its arc. The Topic 3 equations become:

v(t) = v₀ − g·t
y(t) = y₀ + v₀·t − (1/2)g·t²
v² = v₀² − 2g(y − y₀)

Choosing down as positive instead flips signs of v₀ and a; answers for times and distances are identical. Pick one convention per problem and state it. Mixing conventions mid-problem is the standard way to manufacture wrong answers.

Three facts to internalise. First, at the highest point v = 0 but a = −9.8 m/s², not zero (Topic 2's misconception, in its natural habitat). Second, time to rise to the top equals time to fall back to the launch height, and speed on return equals launch speed, when air resistance is neglected. Third, falling from rest, distance grows with t²: in successive seconds the object falls about 4.9 m, then 14.7 m, then 24.5 m — odd-number multiples of 4.9 m. Speed grows linearly: 9.8, 19.6, 29.4 m/s after 1, 2, 3 seconds. After 3 s you are moving at 106 km/h. Heights are unforgiving quickly, which is why falls from even 10 m are usually fatal: v = √(2 × 9.8 × 10) = 14 m/s, 50 km/h into the ground.

## Worked example 1: drop from a tower

A tool is dropped from rest from a height of 45 m. How long to reach the ground, and at what speed? (Neglect air resistance.)

Down positive for convenience: y₀ = 0, v₀ = 0, a = +9.8 m/s², Δy = 45 m. From Δy = (1/2)g·t²: t = √(2 × 45/9.8) = √(9.18) = 3.03 s. Speed: v = g·t = 9.8 × 3.03 = 29.7 m/s, about 107 km/h. Check with v² = 2gΔy = 882, v = 29.7 m/s. Consistent. Size check: 45 m is roughly a 15-storey building; three seconds of fall feels long to watch, which matches the t² growth — most of the distance is covered in the last second (about 25 m of the 45 m). Safety translation: a dropped wrench from scaffolding arrives at highway speed. Helmets and exclusion zones are kinematics applied.

## Worked example 2: thrown upward

A ball is thrown straight up at 20 m/s from ground level. Find maximum height, time to reach it, total flight time, and velocity at t = 3.0 s.

Up positive: v₀ = 20 m/s, a = −9.8 m/s². Top when v = 0: t = 20/9.8 = 2.04 s. Height: v² = v₀² − 2gΔy with v = 0 gives Δy = 400/(19.6) = 20.4 m. Total flight: return to y = 0 at t = 2 × 2.04 = 4.08 s, arriving at −20 m/s. At t = 3.0 s: v = 20 − 29.4 = −9.4 m/s (falling at 9.4 m/s), and y = 20(3.0) − 4.9(9.0) = 60 − 44.1 = 15.9 m. Check by symmetry: t = 3.0 s is 0.96 s after the top; falling from rest for 0.96 s drops (1/2)(9.8)(0.92) = 4.5 m from 20.4 m, giving 15.9 m. Consistent.

Note the near-round numbers: 20 m/s up, about 20 m high, about 4 s total. With g ≈ 10 m/s² these become exact; using 9.8 keeps us honest at the 2% level. For mental estimates g ≈ 10 is fine; for reported answers in this sprint, use 9.8.

## Air resistance: when free fall is not free

Air resistance (drag) opposes motion and grows with speed, roughly with v² for everyday objects. It matters when drag becomes comparable to weight. A falling human reaches **terminal velocity** — drag balancing gravity, acceleration zero — near 53 m/s in a spread position. A raindrop's terminal velocity is about 9 m/s, which is why rain stings instead of injuring: without drag, drops falling from 1 km would arrive at √(2 × 9.8 × 1000) = 140 m/s. Dense, compact objects over short falls (a stone from a roof, a steel ball in a lab) are well described by free fall. Light, large-area objects (paper, feathers, parachutes) are dominated by drag, by design or otherwise. Judging which regime you are in is part of the physics, and the full treatment comes with Newton's laws and drag forces in later sprints.

> **Misconception:** "Heavier objects fall faster under gravity." In vacuum, no: acceleration is g for all masses. In air, a heavier object of the same shape reaches a higher terminal velocity, because drag must balance a larger weight — so over a long fall it does arrive sooner, but the cause is drag, not gravity. A second misconception: "At the top of the throw, gravity switches off briefly." It does not; a = −9.8 m/s² throughout, which is exactly why the ball comes back.

## Measuring g yourself

Drop a ball from a measured height h, time the fall t, compute g = 2h/t². From 2.0 m, t ≈ 0.64 s. Human reaction time near 0.15 s makes stopwatch timing crude; phone slow-motion video at 240 frames per second gives timing to about 4 ms, enough for a few-percent g. This is a genuinely doable experiment with equipment in your pocket, and it tests the model rather than trusting it. Error analysis: a 1% error in t gives a 2% error in g, because t is squared — the same quadratic sensitivity as braking distance.

## Exercises

1. A stone is dropped from rest from 20 m. Find fall time and impact speed.
2. A ball thrown up at 15 m/s from ground level: maximum height and total flight time?
3. How fast must you throw a ball upward to reach 30 m? How long is it in the air?
4. A coin is dropped from a bridge and hits water after 2.5 s. How high is the bridge, and what is the impact speed?
5. A ball is thrown downward at 5.0 m/s from a 25 m roof. Find impact speed and fall time. Compare with dropping from rest.
6. At t = 1.0 s after being thrown up at 25 m/s, what are v and y? At t = 4.0 s?
7. A jumper leaves the ground at 3.5 m/s upward. How high does the centre of mass rise, and how long is the jump (up and back to takeoff height)?
8. Estimate g from these data: drop height 1.80 m, fall time from video 0.61 s. Compare with 9.8 m/s² and comment.

## Solutions

1. t = √(40/9.8) = 2.02 s. v = 9.8 × 2.02 = 19.8 m/s.
2. Height = 225/19.6 = 11.5 m. Time up = 15/9.8 = 1.53 s; total 3.06 s.
3. v₀ = √(2 × 9.8 × 30) = √588 = 24.2 m/s. Flight time 2 × 24.2/9.8 = 4.95 s.
4. h = (1/2)(9.8)(6.25) = 30.6 m. v = 9.8 × 2.5 = 24.5 m/s.
5. v² = 25 + 2(9.8)(25) = 515, v = 22.7 m/s. Time: 22.7 = 5.0 + 9.8t, t = 1.81 s. Dropped from rest: v = √(490) = 22.1 m/s, t = 2.26 s. Throwing down at 5 m/s barely raises impact speed but cuts time noticeably.
6. v(1) = 25 − 9.8 = 15.2 m/s; y(1) = 25 − 4.9 = 20.1 m. v(4) = 25 − 39.2 = −14.2 m/s; y(4) = 100 − 78.4 = 21.6 m. (Top at t = 2.55 s, height 31.9 m.)
7. Rise = 12.25/19.6 = 0.625 m. Air time = 2 × 3.5/9.8 = 0.71 s. A 62 cm centre-of-mass rise is a strong jump; note knees tuck, so feet clear more.
8. g = 2(1.80)/(0.61²) = 3.60/0.372 = 9.67 m/s². About 1.3% below 9.8, well within timing and release errors. The model survives contact with measurement.

## Essay prompts

1. Explain why a feather and a hammer fall together on the Moon but not in your room. What exactly does air change, and what does it not change?
2. A student says the ball at the top of its flight "has no acceleration because it is not moving". Write the correction you would give, with evidence from the motion just before and after the top.
3. Falls from height are a leading cause of construction deaths. Use v = √(2gh) to argue what heights deserve serious protection, and discuss why reaction time cannot save a falling person.

## Summary

Free fall is constant acceleration a = −g with g = 9.8 m/s² (up positive), the same for all masses when drag is negligible. Rise and fall are symmetric; speed from height h is √(2gh); fall time from rest is √(2h/g). Drag creates terminal velocity and breaks the symmetry for light objects.

**What you can now do:** solve vertical-motion problems with a stated sign convention, estimate impact speeds from heights, and judge when air resistance invalidates the free-fall model.

**Forward link:** vectors (Topic 5) generalise this to motion in a plane; projectile motion (Topic 6) combines horizontal constant velocity with vertical free fall.
