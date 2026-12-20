# 8. Simulation in Python: Structure, Validation, Reproducibility

You simulate a pendulum, get a period of 2.31 s, and feel pleased — until you realise the length was in centimetres in one line and metres in another. Simulation is where all previous topics meet reality: floating point, root finding, quadrature, linear systems and ODE solvers, wrapped in code that can be wrong in ways mathematics never is. A simulation result is a claim, and like any claim it needs evidence: the model stated, the solver verified, the step size justified, the run reproducible by someone else — including you in six months. This topic is the workflow that turns code that runs into results you may trust. It is deliberately practical. Every rule here exists because its absence has produced a wrong number that somebody believed.

## Structure: separate model, solver, driver

Keep three layers apart. The **model** is a function f(t, y, params) returning derivatives, with parameters passed explicitly, never read from global variables scattered through the file. The **solver** is a generic stepper (RK4 from Topic 7, or `scipy.integrate.solve_ivp`) that knows nothing about pendulums. The **driver** sets parameters and initial conditions, calls the solver, and writes or plots results. This separation is what lets you test the solver on y′ = −y, where the answer is known, before trusting it on the pendulum, where it is not.

State variables need names and units, written down. For the pendulum: state y = [θ, ω], θ in radians, ω in rad/s, parameters L in metres, g = 9.81 m/s². The classic bugs are unit bugs (degrees into sin, centimetres into L), sign bugs, and state-order bugs (swapping θ and ω). A comment block at the top of the file stating state, units, parameters and their sources prevents more errors than any cleverness below it.

A minimal, complete example. Lines are short; read the structure, not just the syntax:

`import numpy as np`

`def pendulum(t, y, L=1.0, g=9.81):`

`    theta, omega = y`

`    return np.array([omega,`

`        -(g / L) * np.sin(theta)])`

`def rk4(f, t, y, h, n):`

`    ts, ys = [t], [y.copy()]`

`    for i in range(n):`

`        k1 = f(t, y)`

`        k2 = f(t + h/2, y + h*k1/2)`

`        k3 = f(t + h/2, y + h*k2/2)`

`        k4 = f(t + h, y + h*k3)`

`        y = y + h*(k1+2*k2+2*k3+k4)/6`

`        t = t + h`

`        ts.append(t); ys.append(y.copy())`

`    return np.array(ts), np.array(ys)`

Note `y.copy()`: storing references to a mutating array is a standard Python trap that makes every stored state equal to the final one. Note also that f here closes over L and g as defaults; for parameter sweeps, pass them explicitly, e.g. with a small wrapper `lambda t, y: pendulum(t, y, L=0.5)`.

## Validation: four checks, in order

**1. Known-solution test.** Run the solver on a problem with an exact answer (decay, growth, harmonic oscillator) and confirm the error size and the convergence order: halve h, error should divide by about 16 for RK4. If it divides by 2, your RK4 is secretly Euler — find the bug now, on a problem where you can see it.

**2. Limiting cases.** Set parameters to values where the physics is known. Small pendulum angles: period should approach 2π√(L/g) = 2.006 s for L = 1 m. Zero damping: energy should stay constant. Zero forcing: the system should sit at equilibrium. A simulation that fails a limit it must satisfy is wrong everywhere, not just in the limit.

**3. Conservation and invariants.** Track quantities the physics conserves — energy, momentum, total mass, charge — and plot or print their drift. For the pendulum, E = (1/2)(Lω)² − gL cos θ per unit mass. RK4 at h = 0.01 should hold E to many digits over tens of periods; visible drift means h is too large or the model has a sign error that pumps energy. Invariants are free, continuous auditing.

**4. Convergence study.** Run the actual problem at h, h/2, h/4 and compare the quantity you care about — period, peak temperature, range. Report the change between the two finest runs as your numerical uncertainty. If the quantity has not settled to the digits you are quoting, you do not have a result yet; you have a preliminary number. This is Topic 7's step doubling promoted to a habit.

> **Misconception:** "The plot looks smooth and physical, so the simulation is correct." Wrong. Smooth plots are produced by wrong models, wrong units and wrong parameters every day; the eye cannot audit digits. Correctness comes from the four checks above, each of which can fail loudly. A simulation you have not tried to break is a hypothesis, not a result.

## Worked example: pendulum period, honestly

L = 1.0 m, released from θ₀ = 0.1 rad (small angle), ω₀ = 0. Theory: period ≈ 2π√(1/9.81) ≈ 2.00607 s, with a small-amplitude correction factor about (1 + θ₀²/16) = 1.000625, giving about 2.00732 s. Simulate with RK4, h = 0.01, and measure the period from successive same-direction zero-crossings of θ (interpolating linearly inside the crossing step). Then repeat h = 0.005 and h = 0.0025. The periods should agree to five or more digits and land near 2.0073 s. If instead you get 2.00607 s exactly, suspect you simulated the linearised equation. If you get about 0.64 s, suspect a missing 2π or degrees-versus-radians. Each wrong answer has a signature; learn to read them. Energy drift over 100 s at h = 0.01 should be tiny; print max |E − E₀| as part of the run output, every run, not just when worried.

Projectile check, same pattern: v₀ = 20 m/s at 45°, no drag. Range theory: v₀²/g = 400/9.81 ≈ 40.77 m. Simulate the system x′ = vx, y′ = vy, vx′ = 0, vy′ = −g, stop when y crosses zero (root finding, Topic 2, on the last step), and confirm the range. Then add drag, where no exact answer exists, but the no-drag limit is already verified — the new physics is the only new risk. Build simulations by adding one verified piece at a time.

## Reproducibility: make the run repeatable

A result you cannot reproduce is a rumour. Minimum discipline: parameters and initial conditions in one visible place, not edited silently between runs; solver settings (method, h or rtol/atol) recorded with the output; random numbers only through a seeded generator, e.g. `rng = np.random.default_rng(42)`, with the seed reported — unseeded randomness makes every run a different experiment; library versions noted when results are shared (`numpy.__version__`); input data files kept with the code, outputs written to files with the parameters in the filename or header, never only printed to a terminal that scrolls away. Version control (git) for anything beyond a throwaway script: the commit hash plus the command is a complete recipe for the result. None of this is bureaucracy. It is the difference between "I got 2.0073 s" and evidence.

Performance, briefly: Python loops over steps are fine up to roughly 10⁵–10⁶ steps; beyond that, vectorise the model with NumPy, use solve_ivp's compiled internals, or reconsider h — an RK4 run needing 10⁸ steps is usually a stiffness problem (Topic 7) wearing a disguise. Profile before optimising; correctness first, speed second, and never trade the convergence study for speed.

## Exercises

1. Write the state, units and derivative function (in words or code) for an RC circuit with a time-varying source Vs(t): state, parameters, equation. What is the limiting case you would test first?
2. A solver test on y′ = −y gives errors 1.9×10⁻², 9.6×10⁻³, 4.8×10⁻³ at h = 0.1, 0.05, 0.025. What order is this, and what do you conclude if the code claims to be RK4?
3. Pendulum simulation, L = 1 m, small angle, returns period 12.6 s. Diagnose: what single mistake gives about that factor? (2π√(L/g) ≈ 2.006; compare 2π/√(g/L) and √(L/g) ≈ 0.319.)
4. Energy in an undamped oscillator simulation drifts upward steadily, 1% per period, with RK4 at moderate h. List three candidate causes in order of likelihood and a test for each.
5. Convergence study: quantity Q at h = 0.04, 0.02, 0.01 is 40.91, 40.80, 40.775 (projectile range, metres). Estimate the converged value and the uncertainty of the finest run, assuming RK4 order. Compare with theory 40.77 m.
6. A Monte Carlo simulation gives different answers every run and the author reports the best one. Name two distinct things wrong with this, and the fix for each.
7. Your driver stores states with `ys.append(y)` (no copy) while updating y in place. What does the stored history look like, and why?
8. List the minimum metadata to save alongside a simulation output file so that you could reproduce it in six months. Aim for six items.

## Solutions

1. State: capacitor voltage V (volts), scalar. Parameters R (ohms), C (farads). Equation: dV/dt = (Vs(t) − V)/(RC). First test: constant Vs, known exponential approach V(t) = Vs + (V₀ − Vs)e^(−t/(RC)); check value and convergence order before using a varying source.
2. Error halves as h halves: first order. The code is not RK4 in effect — likely k₂, k₃ or k₄ computed from the same point as k₁, weights wrong, or y updated in place so later k's see the new y. Fix on the test problem, where the truth is known.
3. 12.6/2.006 ≈ 6.28 ≈ 2π. The period formula or the dynamics likely has an extra 2π — e.g. using frequency in Hz where angular frequency belongs, ω² = g/L confused with f = √(g/L). Check where 2π enters the code.
4. Causes: (a) sign error in the restoring term making it anti-restoring in part of the cycle — test against the linear oscillator with known solution; (b) h too large for the frequency — halve h, drift should drop by about 16× for RK4; (c) state updated in place corrupting k evaluations — test solver on y′ = −y and check order. Physical damping would remove energy, not add it, so upward drift is numerical or a sign bug.
5. Differences: 40.91 − 40.80 = 0.11; 40.80 − 40.775 = 0.025. Ratio about 4.4, not 16 — h may not be in the asymptotic regime, or the range extraction (zero-crossing interpolation) is lower order. Extrapolating with the observed ratio: correction ≈ 0.025/(4.4 − 1) ≈ 0.0074, converged Q ≈ 40.768, uncertainty of finest run roughly 0.007 m. Agrees with theory 40.77 m within that uncertainty. Honest reporting: 40.77 ± 0.01 m, not 40.775000 m.
6. Unseeded randomness: runs are irreproducible — fix by seeding and reporting the seed. Selecting the best run: selection bias, the reported number is not representative — fix by reporting mean and spread over runs, with the run count.
7. Every stored entry references the same array object, so the history shows the final state repeated at every time. The copy is what snapshots the values; without it you stored pointers, not data.
8. Parameters with units; initial conditions; solver and step size or tolerances; model equations or code version (git commit); random seed if any; library versions; input data identity; date and the exact command. Any six of these, saved with the output, make reproduction possible.

## Essay prompts

1. Explain the four validation checks to a shopkeeper who trusts his spreadsheet because "the numbers look right". Which check catches a units error, and which catches a solver bug?
2. "Reproducibility is bureaucracy; I just need the answer." Argue against, using a concrete scenario where an unseeded, unrecorded simulation costs real money or safety.
3. Your simulation disagrees with a measurement by 15%. Lay out how you would separate numerical error, model error and measurement error, in what order, and what evidence settles each.

## Summary

Structure simulations as model, solver and driver, with state variables, units and parameters written down. Validate in order: known-solution test with convergence order, limiting cases, conservation invariants, and a halving convergence study on the real problem, reporting the change as uncertainty. Reproduce runs by recording parameters, solver settings, seeds, versions and code state. Smooth plots prove nothing; checks that can fail loudly prove a great deal.

What you can now do: write a structured Python simulation with RK4, verify it four ways, quote a result with a numerical uncertainty, and make the run reproducible.

Forward link: this workflow carries into mechanics, circuits, thermodynamics and every later modelling node; the methods of Topics 1–7 are its components, and this topic is how they become trustworthy.
