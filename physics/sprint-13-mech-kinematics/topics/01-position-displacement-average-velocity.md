# 1. Position, Displacement, and Average Velocity

A delivery rider leaves a local shop, rides 3 km east to a customer, then 3 km west back to the shop. The odometer added 6 km. Yet the rider ends exactly where he started. Both numbers are true; they answer different questions. **Kinematics** is the description of motion — where something is, how fast that changes, how that rate changes — without yet asking what forces cause it. That causal question is Newton's laws, the next sprint (mech-newtons-laws). This sprint builds the language first, because every later statement in mechanics, from energy to orbits, is written in it. Throughout this sprint we use g = 9.8 m/s² for the acceleration of free fall near Earth's surface.

## Position needs an origin and axes

**Position** is a location measured from a chosen reference point, the **origin**, along chosen axes. In one dimension (1D), position is a single signed number x, in metres. The sign is not decoration: x = +40 m and x = −40 m are different places, on opposite sides of the origin. Choosing the origin is your decision, and physics must not depend on it. If you move the origin 10 m east, every position drops by 10 m, but differences between positions stay the same. Those differences are what matter.

A **coordinate system** is the full choice: origin, axis directions, and units. State it before calculating. "East is +x, the shop door is x = 0, units are metres" is a complete setup. Half of all sign errors in mechanics are really unstated coordinate choices.

Position generally changes with time, so we write x(t): position as a function of time. A table of x at several times, or a graph of x against t, is a complete record of 1D motion. Everything in this topic is extracted from that record.

## Displacement versus distance

**Displacement**, written Δx, is the change in position:

Δx = x_f − x_i

where x_i is the initial position and x_f the final position. Displacement is signed: moving west (negative direction) gives negative Δx even though you certainly travelled. **Distance travelled** (path length) is the total length of the path, always zero or positive, and it depends on the route, not only the endpoints. The rider above: distance 6 km, displacement 0.

In more than one dimension displacement is a vector (Topic 5), with magnitude and direction. Walking 400 m east then 300 m north gives distance 700 m but displacement of magnitude √(400² + 300²) = 500 m, pointing arctan(300/400) ≈ 36.9° north of east. Note the check: displacement magnitude can never exceed distance travelled, and equals it only for straight motion without backtracking. If a calculation violates that, it is wrong.

## Average velocity and average speed

**Average velocity** is displacement divided by the time interval:

v_avg = Δx / Δt = (x_f − x_i)/(t_f − t_i)

Units: metres per second, m/s. It is signed in 1D. **Average speed** is distance travelled divided by Δt, never negative. The rider's round trip in 20 minutes: average velocity 0, average speed 6 km / (1/3 h) = 18 km/h.

Unit conversion is constant practical work. 1 m/s = 3.6 km/h, because in one hour at 1 m/s you cover 3600 m = 3.6 km. So multiply m/s by 3.6 to get km/h; divide km/h by 3.6 to get m/s. 90 km/h = 25 m/s. 15 m/s = 54 km/h. Memorise 3.6; you will use it weekly.

On an x–t graph, average velocity between two times is the slope of the straight line (the **secant**) joining the two points. Steeper slope, faster average motion; negative slope, motion in the −x direction; flat, at rest on average over that interval. Reading slopes off graphs is not a school exercise: data loggers, GPS traces, and oscilloscopes all hand you graphs, and slope is how you extract rates from them.

> **Misconception:** "Average velocity is the average of the starting and finishing speeds." False in general. It is displacement over time. The average of initial and final velocity equals v_avg only when acceleration is constant (Topic 3). A second, related error: averaging speeds over equal distances. Drive 60 km at 60 km/h, then 60 km at 40 km/h. The naive average is 50 km/h, but the times are 1.0 h and 1.5 h, total 120 km in 2.5 h, so v_avg = 48 km/h. You spend longer at the slow speed, so it weighs more. Averages over time and averages over distance are different quantities; always go back to Δx/Δt.

## Worked example 1: a bus trip with a stop

A bus travels from x = 0 to x = 180 km in 3.0 h of driving, then waits 30 min at a terminal before a final 20 km leg taking 30 min. Find the average velocity for the whole journey, east positive.

Total displacement: 200 km. Total time: 3.0 + 0.5 + 0.5 = 4.0 h. v_avg = 200/4.0 = 50 km/h = 13.9 m/s. Check the size: highway speed is near 90 km/h while moving, so an overall average of 50 km/h including a long stop and a slow final leg is plausible. If you had forgotten the stop you would get 200/3.5 ≈ 57 km/h — a warning that waiting time belongs in Δt. Schedules, fuel planning, and delivery promises all fail exactly this way when stops are omitted.

## Worked example 2: reading a position record

A cart on a track has positions x = 2.0 m at t = 0, x = 14 m at t = 4.0 s, x = 14 m at t = 6.0 s, x = 5.0 m at t = 9.0 s. Average velocity from 0 to 4.0 s: (14 − 2.0)/4.0 = 3.0 m/s. From 4.0 to 6.0 s: 0, the cart is parked (or at least ends where it started; the record alone cannot rule out a quick excursion, a useful honesty check about sampled data). From 6.0 to 9.0 s: (5.0 − 14)/3.0 = −3.0 m/s, returning at the same average rate. Whole interval: (5.0 − 2.0)/9.0 = 0.33 m/s. Distance travelled is at least 12 + 0 + 9 = 21 m, so average speed is at least 21/9.0 = 2.3 m/s, far larger than |v_avg|. Units check: metres over seconds throughout. Limiting check: if the cart returned exactly to x = 2.0 m, v_avg over the whole trip would be exactly 0 however fast it moved.

## Why this matters beyond definitions

Displacement, not distance, is what enters velocity, momentum, and work. Distance enters fuel use, tyre wear, and fatigue. Confusing them produces real engineering errors: a crane that lifts a load and lowers it back does zero net displacement, and (ideally) zero net work against gravity, but it certainly consumed energy through friction and motor losses along the path. Keeping the two quantities separate is the first discipline of mechanics.

## Exercises

1. A walker goes from x_i = −30 m to x_f = +45 m. Find Δx and the distance if the walk was direct without backtracking.
2. A car covers 240 km east in 3.0 h. Find v_avg in km/h and in m/s.
3. A truck drives 60 km at 60 km/h, then returns the same 60 km at 40 km/h. Find average velocity and average speed for the round trip.
4. Walk 400 m east, then 300 m north, in 10 min. Find distance, displacement magnitude and direction, average speed, and magnitude of average velocity.
5. Positions: x = −5.0 m at t = 2.0 s, x = +19 m at t = 8.0 s. Find v_avg. What extra information would you need for average speed?
6. A runner completes one 400 m lap in 80 s, finishing at the start. Find average velocity and average speed.
7. Convert: (a) 72 km/h to m/s; (b) 12 m/s to km/h; (c) 340 m/s (about the speed of sound) to km/h.
8. An odometer reads 48,210 km at departure and 48,390 km on arrival 2.5 h later, at a town 150 km east of the start by straight road displacement. Find average speed and average velocity, and explain why they differ.

## Solutions

1. Δx = 45 − (−30) = 75 m. Direct walk: distance = 75 m.
2. 240/3.0 = 80 km/h. Divide by 3.6: 22 m/s (22.2 m/s).
3. Times: 1.0 h out, 1.5 h back. Displacement 0, so v_avg = 0. Distance 120 km in 2.5 h, average speed 48 km/h.
4. Distance 700 m. Displacement √(400² + 300²) = 500 m at 36.9° north of east. Average speed 700/600 = 1.17 m/s. |v_avg| = 500/600 = 0.83 m/s.
5. Δx = 19 − (−5.0) = 24 m, Δt = 6.0 s, v_avg = 4.0 m/s. For average speed you need the path length, which endpoints do not give.
6. Displacement 0, so v_avg = 0. Average speed 400/80 = 5.0 m/s.
7. (a) 72/3.6 = 20 m/s. (b) 12 × 3.6 = 43 km/h. (c) 340 × 3.6 = 1224 km/h.
8. Distance 180 km, average speed 180/2.5 = 72 km/h. Displacement 150 km east, v_avg = 60 km/h east. The road was not straight (or detoured), so path length exceeded displacement.

## Essay prompts

1. Explain to a shopkeeper why a delivery rider can have average velocity zero over a shift yet still deserve payment for fuel. Use displacement and distance precisely.
2. Why must position be defined relative to an origin, and why does physics not depend on that choice? What would break if it did?
3. A GPS samples position once per second. What motions could it miss entirely, and how does that limit claims about average speed computed from the samples?

## Summary

Position is signed location from a chosen origin; displacement Δx = x_f − x_i is signed change, distinct from path distance. Average velocity is Δx/Δt, the slope of a secant on an x–t graph; average speed uses distance instead. Convert with 3.6 between m/s and km/h.

**What you can now do:** set up coordinates explicitly, compute displacement, average velocity and speed from endpoints or records, read average velocity as a graph slope, and catch the equal-distance averaging error.

**Forward link:** shrinking Δt to zero gives instantaneous velocity, the derivative of position (Topic 2), used in every later mechanics node.
