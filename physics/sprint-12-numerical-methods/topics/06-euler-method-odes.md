# 6. The Euler Method for ODEs

A capacitor discharges through a resistor: dV/dt = −V/(RC), V(0) = 5 V. You know the exact solution, an exponential. Now replace the resistor with a nonlinear device whose current depends on voltage in a measured, formula-free way, and the exact solution vanishes. What remains is stepping: from the current state, use the derivative to estimate the state a short time later, repeat. That is the **Euler method**, the simplest ODE solver and the foundation under all the others. It is too inaccurate and too fragile for serious production work, and you must understand it anyway, because its error and stability behaviour — first-order accuracy, conditional stability — are the reference against which every better method is measured.

## The method

For y′ = f(t, y) with y(t₀) = y₀, choose a step size h and set tₙ = t₀ + nh. Euler's method is

yₙ₊₁ = yₙ + h·f(tₙ, yₙ).

In words: new value equals old value plus step size times current slope. Geometrically you follow the tangent line for one step, then recompute the slope. It is the forward difference of Topic 3 turned into a solver: (yₙ₊₁ − yₙ)/h = f(tₙ, yₙ).

Two error concepts. The **local truncation error** is the error made in one step assuming you started exact; Taylor expansion gives about (h²/2)y″, so O(h²) per step. The **global error** is the accumulated error at a fixed final time after about 1/h steps; the O(h²) local errors accumulate over O(1/h) steps to O(h) global error. Euler is **first-order**: halving h roughly halves the final error. That is slow convergence. Getting one more decimal digit costs ten times the steps.

## Worked example 1: exponential decay

y′ = −y, y(0) = 1, exact y(1) = e⁻¹ ≈ 0.367879. Euler multiplies by (1 − h) each step. h = 0.5: two steps, y = 0.5² = 0.25, error −0.117879. h = 0.25: 0.75⁴ ≈ 0.316406, error −0.051473. h = 0.1: 0.9¹⁰ ≈ 0.348678, error −0.019201. h = 0.05: 0.95²⁰ ≈ 0.358486, error −0.009394. Check the order: halving h from 0.1 to 0.05 shrank the error from 0.0192 to 0.00939, a factor of about 2.04 — first-order, as promised. Check the sign: Euler uses the slope at the start of each step, where |y′| is largest for decay, so it over-decays and lands below the exact curve. Knowing the expected sign of the error is a genuine check on code.

Growth is the mirror: y′ = y, y(0) = 1, h = 0.1 gives 1.1¹⁰ ≈ 2.593742 against e ≈ 2.718282, error −0.124540. Euler underestimates growth because the slope increases during each step while Euler uses the smaller starting slope. Same method, opposite curvature, sign explained both times.

## Stability: when Euler explodes on a decaying problem

> **Misconception:** "If the true solution decays, any reasonable step size gives a decaying numerical solution." Wrong. For y′ = λy with λ negative, Euler multiplies by (1 + hλ) each step. Decay of the numerical solution needs |1 + hλ| < 1, i.e. h < 2/|λ|. Violate it and the numerical solution grows in magnitude, alternating in sign, while the true solution decays to zero. This is **numerical instability**, and it is not a rounding effect; it happens in exact arithmetic.

Numbers: y′ = −10y (a fast discharge, time constant 0.1 s). Stability needs h < 0.2 s. With h = 0.3, the factor is 1 − 3 = −2: y goes 1, −2, 4, −8, 16, … exploding while the truth decays like e^(−10t). With h = 0.15, factor −0.5: decays but oscillates in sign, qualitatively wrong for a voltage that should stay positive. With h = 0.05, factor 0.5: monotone decay, qualitatively right, still first-order inaccurate. Accuracy and stability are separate demands, and stability is usually the stricter one for fast-decaying components. A system with both fast and slow timescales — **stiff** — forces explicit methods like Euler to use tiny steps for stability long after the fast component has died away. Stiffness is why implicit methods exist; recognising it is this sprint's job, solving it properly comes later.

The RC example: R·C = 0.1 s, V(0) = 5 V. Stability needs h < 0.2 s; accuracy to a few percent needs h around 0.01 s or smaller. With h = 0.05, factor per step 0.5, after 4 steps (t = 0.2 s) V = 5×0.5⁴ = 0.3125 V against exact 5e⁻² ≈ 0.6767 V — stable, monotone, and wrong by more than half. Stable does not mean accurate. That sentence deserves memorising.

## Systems and second-order equations

Real problems are systems: position and velocity, voltages and currents, populations of two species. Euler applies componentwise: state vector Y, derivative F(t, Y), step Yₙ₊₁ = Yₙ + hF(tₙ, Yₙ). A second-order equation becomes a system by naming the derivative: for a pendulum, θ″ = −(g/L)sin θ becomes θ′ = ω, ω′ = −(g/L)sin θ. One warning with teeth: applying plain Euler to an undamped oscillator systematically gains energy. For x″ = −x with h = 0.1, after about one period (63 steps) the amplitude has grown from 1 to about 1.37 and the energy from 0.5 to about 0.936 — nearly doubled. The method injects energy every step. For orbital mechanics or vibration over many periods, plain Euler is disqualified on qualitative grounds alone, whatever h you pick; smaller h only slows the growth. Topic 7's Runge–Kutta fixes most of this, and symplectic methods (later) fix the energy behaviour structurally.

Implementation is three lines, which is exactly why its failure modes must be understood rather than debugged by surprise:

`def euler(f, t, y, h, n):`

`    for i in range(n):`

`        y = y + h * f(t, y)`

`        t = t + h`

`    return t, y`

For systems, y and f's return value are arrays and the same code works in NumPy. Check any implementation against a known exact solution first — decay and growth above are the standard smoke tests — and check convergence order by halving h and confirming the error roughly halves. If it does not, the bug is yours, not Euler's.

## Choosing h honestly

There is no universal h. Procedure: pick h from the fastest timescale you must resolve and the stability limit; run; halve h and run again; compare the quantity you care about. If it changed more than your tolerance, halve again. This convergence study is not optional polish — without it, a simulation result is an anecdote. Its cost is the argument for higher-order methods: Euler needs h ~ 10⁻⁶ for six digits, a million steps, where RK4 (next topic) needs a few hundred.

## Exercises

1. y′ = −y, y(0) = 1, h = 0.2, five steps to t = 1. Compute y₅ and the error against e⁻¹.
2. y′ = x + y (rename the independent variable t if you like), y(0) = 1, h = 0.5, two steps. Exact solution y = 2eᵗ − t − 1; compare at t = 1.
3. Stability limit for y′ = −50y. What happens qualitatively at h = 0.05, and at h = 0.03?
4. RC discharge, time constant 0.02 s, V(0) = 12 V. Give the stability limit on h and a step size you would actually use for a few-percent accuracy. Justify both.
5. Euler error at h = 0.1 is 0.0192 for the decay example. Predict the error at h = 0.025 and the steps needed to reach t = 1. Compare with the computed h = 0.05 error 0.00939 for consistency.
6. A student simulates y′ = −100y + 100, y(0) = 0 (exact solution approaching 1) with h = 0.1 and gets wild oscillation. Diagnose with the stability factor, and give a safe h.
7. Oscillator x″ = −x as a system. Write the Euler update for (x, v) and do one step h = 0.1 from x = 1, v = 0. Compute the energy before and after the step; what does the change tell you?
8. Why does global error scale as O(h) when local error is O(h²)? Explain in two or three sentences, with the step count.

## Solutions

1. Factor 0.8 per step: y₅ = 0.8⁵ = 0.32768. Error ≈ −0.040199. Between the h = 0.25 and h = 0.1 errors, as expected.
2. Step 1: y₁ = 1 + 0.5(0 + 1) = 1.5. Step 2: y₂ = 1.5 + 0.5(0.5 + 1.5) = 2.5. Exact at t = 1: 2e − 2 ≈ 3.436564. Error −0.936564, huge: h = 0.5 is far too coarse for a growing solution, and first-order convergence is slow.
3. Need h < 2/50 = 0.04. At h = 0.05, factor 1 − 2.5 = −1.5: growing oscillation, unstable. At h = 0.03, factor −0.5: decaying oscillation, stable but sign-alternating, qualitatively wrong for a decay.
4. Stability: h < 2×0.02 = 0.04 s. Accuracy: h around a tenth of the time constant or smaller, about 0.002 s, gives per-step factor 0.9 and error of a few percent over the transient; verify by halving.
5. First-order: error scales with h, so at h = 0.025 expect about 0.0192/4 ≈ 0.0048, with 40 steps. Consistency: h = 0.05 gave 0.00939 ≈ 0.0192/2, matching the scaling.
6. λ = −100, h = 0.1 gives factor 1 − 10 = −9: each step multiplies the deviation from equilibrium by −9, explosive oscillation. Safe: h < 0.02 for stability, and smaller, around 0.002–0.005, for accuracy during the fast transient. The problem is stiff once the transient dies.
7. xₙ₊₁ = xₙ + h vₙ; vₙ₊₁ = vₙ − h xₙ. From (1, 0): x₁ = 1, v₁ = −0.1. Energy before: 0.5. After: (1 + 0.01)/2 = 0.505. Energy grew in one step; repeated, it compounds — Euler pumps energy into oscillators.
8. Each step makes an O(h²) local error, and reaching a fixed time T takes N = T/h steps. Accumulating N errors of size h² gives total about (T/h)h² = Th, i.e. O(h). More steps, each more accurate, net first-order.

## Essay prompts

1. "Stable does not mean accurate, and accurate-looking does not mean stable." Give one numerical example of each failure and explain the mechanism.
2. Explain stiffness to a shopkeeper using a system with a fast and a slow process. Why does it punish explicit methods even after the fast process is over?
3. Euler on an oscillator gains energy. Why is a qualitative failure like that worse, for long simulations, than a small quantitative error? What checks would catch it?

## Summary

Euler steps along the tangent: yₙ₊₁ = yₙ + h f(tₙ, yₙ). Local error O(h²) accumulates to global O(h) — halving h halves the error. For decay y′ = λy, stability requires h < 2/|λ|; beyond it the numerical solution explodes while the truth decays. Stiff problems, with separated timescales, make that restriction painful. Euler also injects energy into oscillators. Its value is foundational: every better solver is a repair of one of these defects.

What you can now do: implement Euler for scalar and system ODEs, predict its error scaling and sign, compute a stability limit, and run a halving convergence study instead of trusting a single run.

Forward link: Topic 7 builds Runge–Kutta methods that sample the slope several times per step for far higher order; Topic 8 wraps solvers into a trustworthy simulation workflow.
