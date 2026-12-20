# Topic 2 — Integrating ODEs I: Euler's Method and the Price of a Straight Line

Every ODE integrator is built from one idea: over a sufficiently short interval, a curve is nearly a straight line. Euler's method takes that idea literally. Given dy/dt = f(y, t) and the current state yₙ at time tₙ, it assumes the derivative stays constant over the step h and jumps:

$$ yₙ₊₁ = yₙ + h f(yₙ, tₙ) $$

That is all. The method is trivial to code, easy to analyse, and — for most physics — not good enough. Understanding exactly how and why it fails is the fastest route to understanding every better method, because better methods are precisely repairs of Euler's specific defects.

## Local and global error

Over one step, the true solution curves away from Euler's straight line. Taylor expansion gives the true value:

$$ y(t + h) = y(t) + h y′(t) + (h²/2) y′′(t) + (h³/6) y′′′(t) + … $$

Euler keeps the first two terms and discards the rest, so the error made in a single step — the **local truncation error** — is about (h²/2) y′′, proportional to h². But a simulation takes N = T/h steps to reach time T, and errors accumulate. The **global error** at fixed T is typically proportional to h: Euler is a **first-order** method. Halving h halves the global error, no better. To gain one decimal digit of accuracy you must take ten times as many steps.

The decay equation dy/dt = −y, y(0) = 1, makes this concrete. Euler gives yₙ = (1 − h)ⁿ. At t = 1 with h = 0.5, y = 0.25 against the exact e⁻¹ = 0.3679, an error of −0.118. With h = 0.25, y = 0.3164, error −0.0515. With h = 0.1, y = 0.3487, error −0.0192. With h = 0.01, y = 0.3660, error −0.00185. Each tenfold reduction of h cuts the error roughly tenfold, exactly as first-order theory promises. Euler always decays too fast here, because it applies the initial, steepest slope for the whole step while the true slope relaxes.

## Euler on an oscillator: energy from nowhere

The serious defect appears for oscillatory systems, which are everywhere in physics. Take the harmonic oscillator x′′ = −x (units with ω = 1), written as dx/dt = v, dv/dt = −x, starting at x = 1, v = 0. Explicit Euler updates both variables using old values:

```python
x, v, h = 1.0, 0.0, 0.1
for step in range(628):
    x, v = x + h * v, v + h * (-x)
```

After 628 steps (t = 62.8, about ten periods) the amplitude has grown from 1 to about 22.7 and the energy from 0.5 to about 259. The simulated oscillator has gained energy from nowhere, spiralling outward in phase space instead of tracing a closed ellipse. This is not a coding bug; it is Euler's mathematics. Each step multiplies the amplitude by √(1 + h²), because the update matrix rotates and stretches. With h = 0.1 the stretch per step is √(1.01) ≈ 1.005, and 1.005⁶²⁸ ≈ 22.7. Smaller h slows the growth but never removes it: explicit Euler is unconditionally energy-gaining for oscillators, so any long orbital, vibrational, or wave simulation built on it is qualitatively wrong, however small the step.

Implicit Euler, evaluating f at the new state, instead damps oscillators artificially. Methods that systematically create or destroy energy cannot be trusted for conservative systems over long times. This drives Topic 3.

## Stability: when errors explode instead of accumulating

Accuracy is about error size; **stability** is about error fate. For the decay equation with rate λ, dy/dt = −λy, Euler multiplies y by (1 − λh) each step. If λh is between 0 and 1, decay is monotone. If λh is between 1 and 2, the factor is negative: y alternates in sign while shrinking — already unphysical for a quantity like concentration. If λh exceeds 2, the factor exceeds 1 in magnitude and errors grow exponentially: the simulation explodes even though the true solution decays to zero. Stability demands h < 2/λ. For a process with λ = 1000 s⁻¹ (a millisecond decay), h must be under 2 milliseconds merely to avoid explosion, even if you only care about behaviour on a timescale of seconds. Systems with widely separated rates — **stiff** systems — punish explicit methods exactly this way, and Topic 3 returns to them.

Note: with h = 0.5 for λ = 1, Euler was stable but inaccurate. Stability is necessary, never sufficient; a stable simulation can be smoothly, plausibly, and completely wrong.

## Systems, vectors, and state

Real problems are systems. A particle in three dimensions has state y = (x, y, z, vₓ, v_y, v_z); N particles have 6N components; a chemical network has one component per species. Euler's method applies componentwise: compute the full derivative vector f(yₙ, tₙ), then step every component. The code structure never changes:

```python
def euler_step(y, t, h, f):
    dydt = f(y, t)
    return [y[i] + h * dydt[i] for i in range(len(y))]
```

Only f changes between problems. This separation — a general integrator around a problem-specific derivative function — is the architecture of essentially all ODE software. Writing f correctly is where the physics lives; most simulation bugs are in f, not the stepping.

## Choosing h, and knowing you chose well

Euler offers no internal error estimate, so manufacture one: run with h and h/2 and compare. If answers differ by δ, first-order theory puts the finer run's error near δ. This **step-doubling check** is crude but honest, and its logic underlies Topic 7. A simulation at a single step size, unchecked, is an anecdote.

Practically, h must resolve the fastest timescale of interest with at least tens of steps, for Euler usually hundreds. Needing 1 percent accuracy over 100 s of 1 s-period dynamics forces h of order 10⁻⁴ s — a million steps — and energy drift must still be checked separately.

> **Misconception:** If a simulation looks smooth and plausible, the step size must be fine. Euler's oscillator looks like a perfectly good oscillation for the first period while its amplitude quietly grows 5 percent per period at h = 0.1. Smoothness is a property of the plotting, not of the error. The only evidence that h is small enough is a refinement study: halve h and show the answer stops changing at the precision you claim.

## Worked examples

**Example 1 — Two Euler steps by hand.** dy/dt = y − t, y(0) = 1, h = 0.5. Step 1: f = 1 − 0 = 1, so y₁ = 1 + 0.5 × 1 = 1.5 at t = 0.5. Step 2: f = 1.5 − 0.5 = 1, so y₂ = 1.5 + 0.5 = 2.0 at t = 1. The exact solution is y = t + 1 + 0 × eᵗ… solving properly: y = eᵗ + t + 1 − eᵗ with the constant fixed by y(0) = 1 gives y = t + 1, so y(1) = 2 exactly. Euler is exact here only because the solution is a straight line, whose derivative Euler captures perfectly — a lucky degenerate case, not a general virtue. (Check: if y = t + 1 then dy/dt = 1 and y − t = 1. Correct.)

**Example 2 — Stability limit for radioactive decay.** A species decays with half-life 1.0 ms, so λ = ln 2 / 0.001 ≈ 693 s⁻¹. Explicit Euler is stable only for h < 2/λ ≈ 2.9 ms, and monotone only for h < 1/λ ≈ 1.44 ms. With h = 4 ms the factor (1 − λh) = 1 − 2.77 = −1.77, so each step flips sign and grows 77 percent: after 20 steps the computed population is about 1.77²⁰ ≈ 9 × 10⁴ times its start, negative half the time — nonsense from a decaying system.

**Example 3 — Energy growth per period.** For the oscillator with h = 0.05 and ω = 1, amplitude grows by √(1 + h²) ≈ 1.00125 per step. One period takes about 2π/0.05 ≈ 126 steps, so amplitude grows by 1.00125¹²⁶ ≈ 1.17, about 17 percent per period, and energy by about 37 percent per period. Halving h to 0.025 quarters the per-step growth but doubles the steps, halving the per-period growth — first-order behaviour again, and still fatal over hundreds of periods.

## Exercises

1. For dy/dt = −3y, y(0) = 2, take Euler steps h = 0.1 to t = 0.3 and compare with the exact value.
2. A decay process has λ = 50 s⁻¹. What is the largest stable Euler step? The largest monotone step? What happens qualitatively at h = 0.03 s?
3. For the oscillator x′′ = −ω²x with ω = 10 rad/s and h = 0.01 s, estimate the amplitude growth factor over one period using √(1 + (ωh)²) per step.
4. Euler with h = 0.2 gives y(1) = 0.340 for dy/dt = −y; with h = 0.1 it gives 0.3487. Estimate the error of the finer run and the exact value, using first-order scaling.
5. Write pseudocode (or Python) for Euler integration of a projectile with quadratic drag: state (x, y, vₓ, v_y), drag acceleration −k|v|v, gravity −9.81 m/s² in y. State where the physics enters.
6. A colleague integrates a planetary orbit with explicit Euler, h chosen so the first orbit looks closed. Explain why the planet will nevertheless spiral outward, and estimate the timescale if amplitude grows 0.1 percent per orbit.

### Solutions

1. Factor per step (1 − 0.3) = 0.7. After three steps y = 2 × 0.7³ = 0.686. Exact: 2e⁻⁰·⁹ = 2 × 0.4066 = 0.813. Euler underestimates by about 16 percent.
2. Stable: h < 2/50 = 0.04 s. Monotone: h < 1/50 = 0.02 s. At h = 0.03 s the factor is 1 − 1.5 = −0.5: the solution alternates sign each step while halving — stable but unphysical for a population or concentration.
3. ωh = 0.1, so per-step growth √(1.01) ≈ 1.005. Steps per period: period 2π/10 = 0.628 s, so about 63 steps. Growth ≈ 1.005⁶³ ≈ 1.37, a 37 percent amplitude increase per period. Note only ωh matters, not ω and h separately.
4. First order: error(h) ≈ C h. Difference between runs = C(0.2 − 0.1) = 0.1C = 0.0087, so C ≈ 0.087 and the fine run's error ≈ 0.0087. Estimated exact value ≈ 0.3487 + 0.0087 = 0.3574 (true value 0.3679; the estimate is rough because h is not yet small, which is itself the lesson).
5. Derivative function: speed = √(vₓ² + v_y²); dx/dt = vₓ; dy/dt = v_y; dvₓ/dt = −k × speed × vₓ; dv_y/dt = −9.81 − k × speed × v_y. Loop: compute derivatives from current state, update all four components with the same h, using old values throughout. The physics — gravity, drag law, k — lives entirely in the derivative function; the stepping loop is generic.
6. Explicit Euler multiplies orbital amplitude (roughly, the semi-major axis) by a factor above 1 every step for oscillatory motion, so energy grows secularly. At 0.1 percent per orbit, amplitude doubles after about ln 2 / 0.001 ≈ 693 orbits. A closed-looking first orbit proves nothing about the hundredth.

## Essay prompts

1. Euler's method is almost never the right choice for production physics, yet it is the right place to start learning simulation. Explain what it teaches that a black-box library integrator hides, with reference to local versus global error, stability, and energy drift.
2. "Stability is necessary but never sufficient." Unpack this using the decay and oscillator examples: construct a scenario where a stable simulation leads a competent physicist to a wrong physical conclusion, and say what check would have caught it.
