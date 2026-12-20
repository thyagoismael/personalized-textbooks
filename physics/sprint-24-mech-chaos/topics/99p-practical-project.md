# Practical Project — PHYS-024 Chaos Bench: Double Pendulum and Logistic Map

This project is optional and exists only for interest and embodiment. It is not an assignment, it is not evaluated or graded, it does not unlock the next sprint, and nothing from it is fed back into later material unless you voluntarily choose to discuss it.

## Goal

Measure sensitive dependence on initial conditions twice: in hardware, releasing a double pendulum from nearly identical starts and timing how long runs stay together, and in software, mapping the logistic map's road from order to chaos. The deliverables are a bifurcation diagram you generated and a measured divergence time for a real object — together showing chaos is deterministic, structured, and quantifiable, not mere randomness.

## Physics used

Nonlinear systems can have a positive Lyapunov exponent λ: trajectories starting δ0 apart separate roughly as δ(t) ≈ δ0 e^(λt) until separation saturates at the system's size. The double pendulum is nearly periodic at low energy and chaotic at high energy, so energy controls the transition. The logistic map x → r x (1 − x) shows period doubling: fixed point, then cycles of period 2, 4, 8, accumulating at r ≈ 3.570, beyond which chaotic bands appear with periodic windows inside. Successive bifurcation interval ratios approach the Feigenbaum constant, about 4.669.

## Materials

- The PHYS-019 double pendulum, or two rulers bolted together with end masses (R$0–20)
- Protractor backdrop and a release aid: ruler or card withdrawn sideways for repeatable releases (R$0–3)
- Phone with slow-motion video, fixed on books so framing is identical between runs
- Computer with Python and matplotlib (R$0); notebook

## Estimated cost and time

About R$0–25, free if the earlier pendulum survives. Allow 45 minutes for filmed releases, 45 minutes for the logistic map, and 30 minutes estimating λ from both.

## Safety limits

Mechanical and computational only: no electricity beyond phone and computer, and no live mains in anything you build. Keep masses small, below head height, support clamped, swing plane clear of phone and face. Eye protection if you drill or cut a fresh pendulum.

## Steps

1. Release from a low-energy start, both strips near 20° from vertical, and film 20 s. Confirm the motion looks regular and nearly repeats.
2. Release from high energy — first strip horizontal, second hanging — using the withdrawable card so you add no push. Film at least five releases from as identical a start as possible.
3. For each pair of films, step through frames and note when behaviour visibly differs, for example strip 2 looping over the top in one run only. Average the divergence time.
4. Simulate the same pendulum from starts differing by 0.1° and by 1°. Plot angle difference against time on a logarithmic scale and fit the early slope to estimate λ. Compare with the filmed value, allowing that hand release is worse than 0.1°.
5. Implement the logistic map. For r from 2.8 to 4.0 in fine steps, iterate 500 times from x = 0.5, discard the first 400 values, and plot the rest against r.
6. Locate the first three period-doubling points, compute the ratio of successive intervals, and compare with 4.669. Find the periodic window near r ≈ 3.83 and confirm its period.

## What to observe and record

Record release angles, energy regime, and divergence time per filmed pair. Record simulated λ at both separations, and whether λ depends on δ0 or only the saturation time does. Save the bifurcation diagram, marking the accumulation point and period-3 window. Note any run where friction calmed the pendulum into regularity before divergence developed.

## Expected results

Low-energy motion should stay regular for 20 s. High-energy releases that look identical should diverge within about 2–6 s, since hand release precision is realistically 0.5–2°. In simulation, 0.1° separation typically needs 4–8 s to become order-one, giving λ of order 0.5–1.5 per second for a tabletop pendulum; the 1° pair diverges sooner by a roughly constant time shift, the signature of exponential growth. Bifurcations should appear near r = 3.000, 3.449, and 3.544, interval ratio near 4.7, chaos beyond about 3.57, and a clear period-3 window near 3.83.

## Troubleshooting

Instant divergence means releases differ too much; improve the release card and align strips against the protractor. No divergence means energy too low or friction too high; raise the release and loosen pivots. A fuzzy bifurcation diagram means transients are being plotted; discard more iterates. An interval ratio far from 4.669 calls for finer r steps near each bifurcation, not a wider scan.

## Harder variation

Drive a single pendulum periodically in simulation, scan drive strength, and plot a stroboscopic section to watch chaos arrive. Or estimate λ for the logistic map by averaging log |r(1 − 2x)| along a trajectory, showing it crosses zero where period doubling yields to chaos.
