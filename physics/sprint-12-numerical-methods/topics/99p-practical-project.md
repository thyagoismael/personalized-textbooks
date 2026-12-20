# Practical Project — PHYS-012 Simulate a Falling Filter, Then Drop One

This project is optional and exists only for interest and embodiment: a chance to make numerical methods predict something you can check with a stopwatch. It is not an assignment, it is not evaluated or graded, it does not unlock the next sprint, and nothing from it is fed back unless you voluntarily choose to discuss it.

## Goal

Write a small program simulating an object falling with air drag, using Euler's method and then Runge–Kutta, find terminal velocity by root-finding instead of guessing, and validate the prediction by dropping stacked coffee filters. The deliverable is a reusable simulator plus an honest answer to the question every numerical method must face: how do you know the output is right?

## Physics used

Root-finding by bisection and Newton's method on the force balance mg = kv², numerical differentiation when extracting velocity from timed positions, numerical integration of dv/dt = g − (k/m)v², Euler's first-order error, fourth-order Runge–Kutta and step-size control, and validation: comparing code against both an analytic limit and a real measurement.

## Materials

- Computer or phone running Python, or a spreadsheet (R$ 0)
- Basket coffee filters, or identical paper cups or cupcake liners (R$ 5–12)
- Kitchen scale reading to 0.1 g (R$ 25–40 if the house lacks one; borrow first)
- Tape measure or marked wall, phone with slow-motion video
- Notebook or text file for parameters, step sizes, and timings

Alternative: a badminton shuttlecock also falls slowly enough to time. Avoid anything heavy: slow fall is what makes drag measurable with household tools.

## Estimated cost and time

R$ 5–15 with a borrowed scale. About 1 hour writing and testing the simulator, 30 minutes of drops, 30 minutes comparing prediction with measurement.

## Safety limits

Battery-powered devices only; no live mains. Drops are paper, from at most about 3–4 m — a stairwell or marked wall — with nobody underneath and nothing breakable below. Do not climb on furniture for height, and retrieve filters from the floor, not by leaning over railings.

## Steps

1. Weigh one filter and a stack of five; measure the diameter. A typical filter is 1–2 g and about 15 cm across.
2. Write the simulator: given mass m and drag constant k, step velocity with Euler, v new = v + (g − (k/m)v²) × Δt, tracking position the same way. Print the fall time for a 3 m drop.
3. Find terminal velocity two ways: bisection on g − (k/m)v² = 0, and Newton's method from a deliberately bad guess. Compare iterations needed for six decimal places.
4. Add Runge–Kutta 4 and rerun both methods with Δt = 0.1, 0.05, 0.01, and 0.001 s. Tabulate fall time against step size.
5. Measure: drop one filter from a measured height, film in slow motion, extract fall time from the video. Repeat at least five times, then with nested stacks of 2, 4, and 8 filters, which multiply mass while barely changing area.
6. Fit k so predicted times match the single-filter data, then predict the stacked times before looking at those measurements. Fit on one case, predict another: that is what makes it validation rather than curve-fitting.

## What to observe and record

Fall times per stack, drop height, masses, fitted k, terminal velocities from both root-finders, and the step-size convergence table. Note wobbling or flipping drops and discard them openly. Record code version and parameters so the run is reproducible weeks later.

## Expected results

A single filter reaches terminal velocity near 1 m/s, so a 3 m drop takes roughly 3 s, versus 0.78 s drag-free — luxuriously easy to time. Eight stacked filters raise terminal velocity by about √8 ≈ 2.8, to roughly 2.8 m/s, and the drop takes about 1.4 s. Bisection needs about 20 iterations for a millionth; Newton about 4–5 from a decent start. Euler at Δt = 0.1 s misestimates fall time by several percent; RK4 at the same step usually agrees with the tiny-step answer within 0.1 percent. If fitted k predicts stacked times within about 10 percent, model and code are both doing their jobs.

## Troubleshooting

Filters flipping or sailing sideways: release flat without pushing, indoors, fans off — a ceiling fan in equatorial heat ruins this completely. Wild changes with step size: check units and the drag term's sign first. Newton diverging means the start was too close to zero, where the derivative vanishes; that failure teaches the method's conditions. Scatter above 10 percent means use video timestamps, not a thumb on a stopwatch.

## Harder variation

Swap quadratic drag for linear drag, dv/dt = g − (b/m)v, which has an analytic solution, and use it as a test harness: plot each integrator's error against Δt on log–log axes and confirm Euler is first-order, RK4 fourth-order. Then extend the validated simulator to a projectile with drag — launch speed and angle in, range out — and keep it for the kinematics sprint. A simulator you have personally validated is a tool, not a toy.
