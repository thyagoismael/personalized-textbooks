# 5. Limit Cycles and the van der Pol Oscillator

A clock pendulum needs its escapement because friction would otherwise stop it; yet with the escapement it neither stops nor grows — it settles to one amplitude and keeps it for years. Your heartbeat does the same. So does a neon lamp flashing in a simple circuit, and, destructively, a bridge deck in flutter. The common structure is a **limit cycle**: an isolated closed orbit that neighbouring trajectories approach. It is the nonlinear replacement for the linear oscillator's neutral, amplitude-remembering circles, and it explains how a system can oscillate at a self-chosen amplitude with no periodic input at all.

## Definitions and the energy balance idea

A **limit cycle** is a closed orbit that is isolated: nearby trajectories are not closed, but spiral toward it (stable), away from it (unstable), or toward it from one side only (semi-stable). Stability here is orbital: a perturbed trajectory returns to the cycle, though possibly with a phase shift — it rejoins the loop at a different point. That phase freedom is why limit-cycle oscillators can be synchronized by weak periodic forcing, a fact used by pacemakers and phase-locked loops.

Mechanistically, a stable limit cycle is an energy balance: over one period, energy input equals energy dissipated. At smaller amplitude input wins and the oscillation grows; at larger amplitude dissipation wins and it shrinks. The amplitude where the balance tips is selected by the system, not by initial conditions. Contrast the linear undamped oscillator: balance holds at *every* amplitude, so amplitude is whatever you started with, forever — structurally fragile, destroyed by any damping or gain. Contrast the linear damped oscillator: dissipation always wins, amplitude decays to zero. Only amplitude-dependent gain/loss picks a nonzero working amplitude. That is the design principle of every oscillator circuit: small-signal gain to start up, saturation to stop growing.

## The van der Pol equation

Balthasar van der Pol modelled triode circuits in the 1920s with

$$x'' − μ(1 − x²)x' + x = 0, \quad μ > 0$$

Read the damping term: effective damping coefficient is −μ(1 − x²). For |x| < 1 it is negative — the "friction" pushes along the velocity, feeding energy in. For |x| > 1 it is positive and dissipates. Small oscillations grow; large ones shrink; the balance sits near amplitude 2, as the energy calculation below shows. The origin is the only fixed point; linearization there gives x'' − μx' + x = 0, eigenvalues with positive real part for μ > 0: an unstable spiral (for small μ). Trajectories spiral out from the origin and settle onto the limit cycle. By the index rule (Topic 3) the cycle must enclose fixed points of total index +1; the unstable spiral qualifies.

For small μ the cycle is nearly circular in the (x, x') plane and motion nearly sinusoidal with period near 2π. For large μ (say μ = 10) the cycle deforms into a **relaxation oscillation**: slow creep along branches, then a fast jump — the waveform becomes sawtooth-like with period growing roughly like 1.6μ. Heartbeat, neuron firing, stick-slip friction, and dripping faucets are relaxation oscillators: slow charge, fast discharge. Same equation family, different regime, different waveform. Knowing μ tells you which world you are in.

## Worked check 1: amplitude from energy balance

Assume near-sinusoidal motion x ≈ A cos t (small μ), so x' ≈ −A sin t. Energy change over one period from the damping term: the equation x'' + x = μ(1 − x²)x' means power input is μ(1 − x²)(x')². Average over a period: average of (x')² is A²/2; average of x²(x')² = A⁴ average of cos²t sin²t = A⁴/8. Net average power ∝ μ(A²/2 − A⁴/8) = (μA²/2)(1 − A²/4). This is positive for A < 2, negative for A > 2, zero at A = 2. So amplitude grows toward 2 from below and shrinks toward 2 from above: stable limit cycle, amplitude approximately 2, independent of μ (for small μ). Check the logic against the equation: energy input happens while |x| < 1, near the centre crossing where speed is highest; dissipation happens near the extremes. Bigger amplitude spends relatively more of the cycle in the dissipative region. The balance calculation is approximate — real waveform distorts — but the selected amplitude 2 is accurate to a few percent for μ up to about 1, and the method (average power balance) is a general engineering tool for oscillator amplitude estimation.

## Worked check 2: growth rate near the origin

μ = 0.2. Linearized: x'' − 0.2x' + x = 0, eigenvalues λ = (0.2 ± √(0.04 − 4))/2 = 0.1 ± 0.995i. Amplitude grows like e^(0.1t): doubling time ln 2 / 0.1 ≈ 6.9 time units, about one period (2π ≈ 6.28). So a startup transient from noise-level amplitude 10⁻⁶ to order 1 needs ln(10⁶)/0.1 ≈ 138 time units, roughly 22 cycles. Oscillator startup time is a real specification; this estimate is how you sanity-check it. Note also the frequency shift is tiny: 0.995 versus 1.

## Existence proofs you can use: trapping regions

You rarely solve nonlinear oscillators exactly; you prove a limit cycle exists and bound it. The practical tool: find an annulus (ring region) in the phase plane that trajectories enter and never leave, containing no fixed point. Then Poincaré–Bendixson (below) guarantees a closed orbit inside. For van der Pol, a large circle has inward flow (dissipation dominates at large amplitude) and a small circle around the unstable origin has outward flow; the annulus between traps trajectories, and the only fixed point (origin) is inside the hole, not in the annulus. Hence a limit cycle exists. The **Poincaré–Bendixson theorem** says: a trajectory confined to a bounded region of the plane with no fixed points must approach a closed orbit. Its contrapositive is equally important: **chaos is impossible in autonomous plane systems.** Every bounded trajectory ends at a fixed point, a limit cycle, or a separatrix loop. Chaos needs a third dimension (drive, or a third variable) or discrete time (a map, Topic 7). Half the popular confusion about chaos dissolves with that sentence.

Liénard's theorem generalizes van der Pol: x'' + f(x)x' + x = 0 with f even, negative near 0, positive and growing for large x, has exactly one stable limit cycle. Many electronic and biological oscillators fit this template; checking f's shape replaces simulation for the existence question.

> **Misconception:** "A limit cycle is just a periodic solution, like a sine wave." The isolation and attraction are the point. A sine solution of a linear oscillator is one of infinitely many nested closed orbits, none attracting; perturb it and you stay perturbed. Perturb a limit cycle and you return to the same amplitude. That robustness is why limit cycles, not linear centres, model real self-sustained oscillation — and why "the simulation shows a closed loop" is insufficient: you must test whether nearby trajectories approach it.

## Exercises

1. For r' = r(1 − r²), θ' = 2: limit cycle radius, period, stability, fate of r₀ = 0.1 and r₀ = 3.
2. van der Pol with μ = 0.1: eigenvalues at origin, amplitude growth rate, doubling time. Estimated cycles to grow from 10⁻⁴ to amplitude 1?
3. Using the power-balance method, find the selected amplitude for x'' − μ(1 − x²/4)x' + x = 0. (Rescale the earlier result or redo averages.)
4. Show the origin of van der Pol is unstable for every μ > 0, and stable for μ < 0, from the linearized eigenvalues. What happens to the limit cycle as μ passes through 0? Name the bifurcation.
5. A relaxation oscillator has μ = 20. Estimate its period using T ≈ 1.6μ, and describe the waveform in words. Why is the period not near 2π?
6. For x' = x − y − x(x² + y²), y' = x + y − y(x² + y²) (Topic 3): convert to polar form or argue from r² = x² + y² that r' = r(1 − r²). State the limit cycle and rotation direction.
7. An oscillator circuit starts from noise 10⁻⁹ V and must reach 1 V. Small-signal growth rate is 0.05 per cycle (amplitude × e^0.05 each cycle). How many cycles to start up? At 10 MHz, how long?
8. State Poincaré–Bendixson and use it to rule out chaos in: (a) autonomous 2D system; (b) driven pendulum; (c) logistic map. Justify each in one line.

## Solutions

1. Radius 1, period 2π/2 = π. Stable: r' > 0 inside, r' < 0 outside. Both r₀ = 0.1 (spirals out) and r₀ = 3 (spirals in) end on r = 1.
2. λ = (0.1 ± √(0.01 − 4))/2 ≈ 0.05 ± 0.999i. Growth e^(0.05t), doubling time ln2/0.05 ≈ 13.9, about 2.2 periods. From 10⁻⁴ to 1: ln(10⁴)/0.05 ≈ 184 time units ≈ 29 cycles.
3. Average power ∝ A²/2 − (1/4)(A⁴/8) = (A²/2)(1 − A²/16). Zero at A = 4. (Rescaling x by 2 maps it to the standard form with amplitude 2, hence 4 here.)
4. λ = (μ ± √(μ² − 4))/2; real part μ/2. Positive for μ > 0 (unstable spiral/node), negative for μ < 0. As μ crosses 0 upward, a stable limit cycle is born around the destabilizing origin: supercritical Hopf bifurcation (Topic 4), though amplitude here jumps quickly to near 2 rather than growing as √μ, because the normal-form scaling differs — van der Pol's μ is not the Hopf normal form's μ.
5. T ≈ 32 time units. Waveform: long slow drift, rapid jump, slow drift back, rapid jump — sawtooth/relaxation shape. Period is set by the slow charging branches, whose duration grows with μ, not by the linear resonance 2π.
6. Compute (1/2)d(r²)/dt = x x' + y y' = (x² + y²) − (x² + y²)² = r² − r⁴, so r r' = r²(1 − r²), r' = r(1 − r²). Limit cycle r = 1, stable. Angular: θ' = (x y' − y x')/r² = 1, counterclockwise.
7. Need e^(0.05n) = 10⁹, n = ln(10⁹)/0.05 ≈ 20.7/0.05 ≈ 414 cycles. At 10 MHz (period 0.1 μs): about 41 μs.
8. (a) Ruled out: bounded plane trajectories end at fixed points/cycles/separatrix loops. (b) Not ruled out: drive adds a third dimension (phase of drive), Poincaré–Bendixson does not apply. (c) Not ruled out: discrete-time maps are not plane flows; stretching and folding in one dimension already permits chaos.

## Essay prompts

1. Explain to a shopkeeper why his wall clock's pendulum keeps the same swing size all year, while a pushed swing in a playground does not. Use energy in versus energy out per cycle.
2. "We simulated it and saw a closed loop, so it has a stable limit cycle." What else must be tested, how, and what impostors (linear centre, slow transient, numerical artefact) could fool you?
3. Poincaré–Bendixson forbids chaos in plane autonomous systems, yet the driven pendulum is chaotic. Reconcile precisely: what is the state space, what is its dimension, and where does the extra dimension come from physically?

## Summary

A limit cycle is an isolated, attracting closed orbit: amplitude selected by energy balance between input at small amplitude and dissipation at large. The van der Pol oscillator x'' − μ(1 − x²)x' + x = 0 has an unstable origin and a stable cycle of amplitude near 2; small μ gives near-sinusoidal motion, large μ relaxation oscillation with period about 1.6μ. Trapping annuli plus Poincaré–Bendixson prove existence and forbid chaos in autonomous plane systems.

What you can now do: estimate limit-cycle amplitude by power balance, compute startup growth rates, distinguish limit cycles from linear centres, and state exactly when chaos is impossible.

Forward link: Topic 6 quantifies instability along a trajectory (Lyapunov exponents); Topics 7–8 show where chaos becomes possible — maps and driven systems.
