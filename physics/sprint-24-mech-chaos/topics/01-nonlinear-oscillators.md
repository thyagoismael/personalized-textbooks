# 1. Nonlinear Oscillators

Swing a workshop pendulum gently and it keeps almost perfect time. Swing it wide, near horizontal, and each swing takes visibly longer. Nothing about the rod or the bob changed. Only the amplitude changed, and the period followed. A linear oscillator cannot do that: its period is fixed by mass and stiffness alone. This sprint is about systems where that simple rule fails, and about the tools — fixed points, phase portraits, bifurcations, limit cycles, Lyapunov exponents — that replace it. Nonlinear dynamics is not a curiosity. It is the normal case; linearity is the special, approximate one.

## Linear versus nonlinear, precisely

An equation is **linear** if the unknown and its derivatives appear only to the first power, with no products between them and no functions of them. The harmonic oscillator

$$m x'' + c x' + k x = F(t)$$

is linear. Its decisive property is **superposition**: if x₁(t) and x₂(t) are solutions, so is any combination a x₁ + b x₂. Double the input, double the output. Double the amplitude, same period, same shape, scaled.

A **nonlinear oscillator** breaks at least one of those rules. Three standard examples carry this whole sprint.

The **pendulum**: θ'' + (g/L) sin θ = 0. The nonlinearity is sin θ. For small θ, sin θ ≈ θ − θ³/6, and keeping only θ gives the linear oscillator with period T₀ = 2π√(L/g). The cubic term is the first correction, and it always lengthens the period.

The **Duffing oscillator**: x'' + δ x' + α x + β x³ = γ cos(ωt). A mass on a spring whose stiffness grows (β > 0, hardening spring) or falls (β < 0, softening) with displacement. Rubber mounts, buckled beams, and mooring lines behave this way.

The **van der Pol oscillator**: x'' − μ(1 − x²)x' + x = 0. Here the damping itself depends on amplitude: negative damping (energy input) at small x, positive damping at large x. Topic 5 shows it settles into a self-sustained oscillation of fixed amplitude — something no linear system can do.

## What nonlinearity buys you

Four phenomena appear that linear systems cannot produce. First, **amplitude-dependent frequency**: the pendulum and Duffing examples above. Second, **multiple equilibria with different stability**, and jumps between them: a buckled ruler has two bent rest shapes and snaps between them. Third, **self-sustained oscillation** (limit cycles, Topic 5): a heartbeat, a clock escapement, a singing bridge cable. Fourth, **chaos** (Topics 6–8): deterministic motion so sensitive to initial conditions that long-term prediction fails in practice, even though the equations are exact.

Notice what is *not* on the list: randomness. Every system here is deterministic. Given exact initial conditions, the future is fixed. The difficulty is that "exact" is never available, and in chaotic regimes small errors grow exponentially.

## Worked check 1: pendulum period versus amplitude

For amplitude θ₀ (radians), the period is approximately

$$T ≈ T₀ (1 + θ₀²/16 + 11θ₀⁴/3072)$$

Take L = 1.00 m, g = 9.81 m/s². Then T₀ = 2π√(1/9.81) = 2.006 s.

At θ₀ = 0.10 rad (5.7°): factor ≈ 1 + 0.000625 = 1.0006, so T ≈ 2.007 s. The linear answer is wrong by about 1 ms. A clockmaker cares; you, timing by hand, do not.

At θ₀ = 0.50 rad (29°): factor ≈ 1.0158, T ≈ 2.038 s, about 32 ms long per swing, roughly 1.6%.

At θ₀ = 1.00 rad (57°): factor ≈ 1.066, T ≈ 2.139 s, 6.6% long. Over 100 swings the linear prediction is off by 13 s. Check the direction: sin θ < θ for θ > 0, so the restoring torque is weaker than the linear model claims, so the bob returns more slowly. The sign of the correction is forced by the shape of sin; the formula only supplies the size.

## Worked check 2: hardening spring frequency

For x'' + ω₀²x + εx³ = 0 with small ε, perturbation theory gives frequency approximately ω ≈ ω₀(1 + 3εA²/(8ω₀²)), where A is amplitude. Take ω₀ = 10 rad/s and ε = 1000 (units 1/(m²·s²)). At A = 0.05 m: correction factor 1 + 3×1000×0.0025/(8×100) = 1.0094, ω ≈ 10.09 rad/s. At A = 0.10 m: factor 1.0375, ω ≈ 10.38 rad/s. At A = 0.20 m: factor 1.15, ω ≈ 11.5 rad/s — but now the correction is 15%, so "small ε" is strained and the formula itself is only rough. That self-check matters: an approximation that predicts a large correction is telling you not to trust it quantitatively. Direction check: β > 0 stiffens the spring at large displacement, so frequency rises with amplitude. Opposite sign to the pendulum, same lesson: frequency is a function of amplitude once linearity dies.

## Why linearization still matters

Near any equilibrium, a smooth nonlinear system looks approximately linear, because Taylor expansion keeps the first nonzero term. That is why linear tools — eigenvalues, exponentials, superposition — reappear in Topic 2 as *local* tools: they describe small departures from a fixed point, not the global motion. The error is to promote a local description into a global one. A pendulum linearized about θ = 0 says nothing about full rotations; linearized about θ = π (inverted) it correctly says the upright position is unstable, and nothing about where the bob goes next.

> **Misconception:** "Nonlinear means unsolvable, so engineers just linearize everything." Wrong in two ways. Many nonlinear questions have exact answers (fixed points, stability, energy, period corrections above), and linearization is a controlled approximation with a domain, not a universal escape. When the interesting behaviour *is* the nonlinearity — snap-through, limit cycles, chaos — linearizing deletes the phenomenon you were asked to predict. The skill is knowing which regime you are in.

A second misconception: "chaotic means random or lawless." Topic 8 returns to this. Chaotic trajectories obey exact equations and stay on bounded, structured sets (attractors). What fails is long-term point prediction from imperfect measurements, which is a statement about information, not about lawlessness.

## The state-space view

Rewrite any second-order oscillator as two first-order equations by naming the velocity: let v = x'. Then x' = v and v' = f(x, v, t). The pair (x, v) is the **state**; the plane of all states is the **phase plane** (Topic 3). This is not bookkeeping. In state space, a trajectory cannot cross itself in an autonomous (time-independent) system, because at a crossing point the equations would have to give two different futures from one state. That single fact organizes everything in Topics 2–5: equilibria are points, periodic motion is closed loops, and chaos in a driven system needs the extra dimension that the drive provides.

Keep the practical question in front of you throughout: given this system, what does it do in the long run, from the initial conditions I can actually set, with the parameter values I can actually hold? Fixed points, stability, basins, and bifurcations are just disciplined ways of answering that.

## Exercises

1. A pendulum has L = 0.50 m. Compute T₀, then T at amplitude 0.80 rad using the correction formula. Give both in seconds and the percentage difference.
2. For θ = 0.30 rad, compute sin θ and θ, and the percentage by which sin θ falls below θ. Repeat at θ = 1.20 rad. At what rough amplitude does the linear restoring torque err by 5%?
3. Duffing oscillator x'' + 25x + 400x³ = 0. Estimate the frequency at amplitudes 0.05 m and 0.15 m. Is the second estimate trustworthy? Say why.
4. Classify as linear or nonlinear, naming the offending term: (a) x'' + 3x' + 2x = sin t; (b) x'' + (x')² + x = 0; (c) x'' + 2x' + x + 0.1x² = 0; (d) x'' + 2|x'|x' + x = 0.
5. Show superposition fails for x'' + x³ = 0: if x(t) is a solution, check whether 2x(t) is. What does that imply about period versus amplitude, qualitatively?
6. A softening spring has x'' + 100x − 800x³ = 0. Estimate frequency at A = 0.10 m. What goes wrong physically if amplitude grows toward x where 100 − 800x² = 0?
7. Convert θ'' + 9.81 sin θ = 0 (L = 1 m) to first-order form with state (θ, ω). Write both equations and find all equilibria in −π < θ ≤ π.
8. A clock pendulum (L = 1.00 m) is designed for amplitude 0.10 rad but actually swings at 0.30 rad. Estimate how many seconds per day it loses, using the correction formula.

## Solutions

1. T₀ = 2π√(0.50/9.81) = 1.419 s. Factor at 0.80 rad: 1 + 0.64/16 + 11×0.4096/3072 ≈ 1 + 0.0400 + 0.00147 = 1.0415. T ≈ 1.478 s, about 4.1% longer.
2. sin 0.30 = 0.2955, about 1.5% below 0.30. sin 1.20 = 0.9320, about 22% below 1.20. Error ≈ θ²/6 = 0.05 gives θ ≈ √0.30 ≈ 0.55 rad, about 31°.
3. ω₀ = 5 rad/s. A = 0.05: factor 1 + 3×400×0.0025/(8×25) = 1.015, ω ≈ 5.08 rad/s. A = 0.15: factor 1 + 3×400×0.0225/200 = 1.135, ω ≈ 5.68 rad/s. A 13.5% correction strains the small-ε assumption; treat as rough, sign and trend reliable, digits not.
4. (a) Linear. (b) Nonlinear: (x')². (c) Nonlinear: x². (d) Nonlinear: |x'|x' (quadratic drag).
5. If x solves x'' = −x³, then (2x)'' = 2x'' = −2x³, but the equation demands −(2x)³ = −8x³. Not a solution unless x = 0. Scaling amplitude changes the balance between inertia and restoring force, so period must depend on amplitude (larger amplitude, relatively stronger restoring force, shorter period).
6. ω₀ = 10. Factor 1 − 3×800×0.01/(8×100) = 1 − 0.030 = 0.97, ω ≈ 9.7 rad/s. At x = √(100/800) = 0.354 m the linear and cubic terms cancel; beyond it the net force pushes outward — the spring model has failed or the mass escapes. Softening springs have a finite safe amplitude.
7. θ' = ω; ω' = −9.81 sin θ. Equilibria need ω = 0 and sin θ = 0: θ = 0 (hanging) and θ = π (inverted).
8. Factor at 0.10 rad: 1.00063. At 0.30 rad: 1 + 0.09/16 + small ≈ 1.00565. Period ratio ≈ 1.0050, so the clock runs about 0.50% slow: 0.0050 × 86,400 s ≈ 430 s/day, over 7 minutes. Amplitude control is why precision pendulum clocks use small, regulated swings.

## Essay prompts

1. Explain to a shopkeeper why a wide-swinging pendulum keeps worse time than a narrow-swinging one, using sin θ < θ and one number. No formulas he cannot check on a calculator.
2. "Every real system is nonlinear, so linear theory is useless." Attack and defend this in turn, then give your verdict with a domain statement: where is linearization the right tool, and where does it delete the phenomenon?
3. A bridge cable starts oscillating at a steady amplitude in steady wind, neither growing nor decaying. Why can a purely linear model never explain a *stable* finite amplitude, and what ingredient must the real model contain?

## Summary

Linear oscillators obey superposition and have amplitude-independent period. Nonlinear oscillators — pendulum, Duffing, van der Pol — show amplitude-dependent frequency, multiple equilibria, self-sustained oscillation, and possibly chaos, all while remaining deterministic. The pendulum period grows as 1 + θ₀²/16; a hardening spring's frequency grows with amplitude; both corrections carry their own validity check. Written in state space (x, v), trajectories of an autonomous system cannot cross, which organizes the rest of the sprint.

What you can now do: classify equations as linear or nonlinear, estimate period/frequency corrections with their error direction, convert an oscillator to first-order state form, and state what phenomena require nonlinearity.

Forward link: Topic 2 finds where systems can rest (fixed points) and whether they stay there; the same machinery later serves mech-chaos Topics 3–5 and, beyond this sprint, control engineering and circuit dynamics.
