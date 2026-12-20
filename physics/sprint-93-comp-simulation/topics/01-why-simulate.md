# Topic 1 — Why Simulate? Models, Discretisation, and the Shape of a Simulation

A pendulum, a heated rod, and a gas of interacting atoms share a problem: their equations are easy to write down and usually impossible to solve exactly. Simulation turns such equations into arithmetic a computer can perform, while keeping honest track of what the arithmetic has changed. This sprint teaches that discipline: ODEs and PDEs, finite differences, molecular dynamics, stability and convergence, and visualisation.

Simulation sits between theory and experiment: theory gives the equations, experiment gives nature's answer, simulation gives what the equations imply, including in regimes too expensive or extreme for a laboratory. When simulation and experiment disagree, something is wrong in the model, the numerics, or the measurement — and finding which is often where new physics hides.

## From a physical system to a model

Every simulation begins before any code is written, with a **model**: a deliberate simplification that keeps the mechanisms believed to matter and discards the rest. A falling ball becomes a point mass with gravity and quadratic drag; the ball's rotation, surface roughness, and the air's turbulence are discarded. A liquid becomes atoms interacting through a pair potential; electronic structure is discarded. The model is then expressed mathematically, most often as differential equations, algebraic constraints, or rules for discrete events.

The first question is therefore never "which algorithm?" but "what is the model, and what would count as it being wrong?" A simulation can solve the wrong equations to twelve decimal places. Precision in arithmetic cannot rescue a model that omits the dominant physical effect. Conversely, a crude model solved crudely can still be useful if it captures the right mechanism and its errors are understood. Keeping model error, numerical error, and statistical error conceptually separate is the central habit of this sprint.

## Ordinary and partial differential equations

An **ordinary differential equation (ODE)** relates a function of one variable — usually time — to its derivatives. Newton's second law for a particle is the archetype:

$$ m d²x/dt² = F(x, dx/dt, t) $$

Written as two first-order equations for position x and velocity v, it becomes dx/dt = v and dv/dt = F/m. Almost every ODE system in physics can be put in the standard form

$$ dy/dt = f(y, t) $$

where y is a vector of state variables: positions and velocities of particles, charges on capacitors, populations of species, or concentrations in a chemical network. Given y at one instant and a rule f, the future is determined — in the model. Simulating an ODE means marching that state forward in small time steps.

A **partial differential equation (PDE)** describes a field: a quantity defined at every point of space and time, such as temperature T(x, t), pressure p(x, y, z, t), or an electric field. The heat equation,

$$ ∂T/∂t = α ∂²T/∂x² $$

says the temperature at a point changes at a rate proportional to the curvature of the temperature profile there. The wave equation,

$$ ∂²u/∂t² = c² ∂²u/∂x² $$

says curvature produces acceleration, so disturbances propagate at speed c. PDEs need both initial conditions (the field at t = 0) and boundary conditions (what happens at the edges for all t). Simulating a PDE means replacing the continuous field by values on a grid of points, which converts one PDE into a large coupled system of ODEs — one per grid point.

## Discretisation: replacing calculus with arithmetic

Computers do not manipulate derivatives; they add, multiply, and compare numbers. **Discretisation** replaces continuous variables by discrete samples and derivatives by differences. Time becomes a ladder t₀, t₁, t₂, … with step Δt (also written h). Space becomes grid points separated by Δx. A derivative becomes a ratio of differences, for example

$$ dy/dt ≈ (y(t + h) − y(t))/h $$

This approximation is the seed of nearly everything in the sprint. It is exact only in the limit h → 0, so every simulation carries **truncation error**: the difference between the discrete arithmetic and the continuous equations it approximates. The art is choosing steps small enough that truncation error is acceptable, but not so small that the computation takes forever or accumulates rounding error from finite-precision arithmetic.

Two errors compete: truncation error shrinks as the step shrinks, while rounding error — the roughly 10⁻¹⁶ relative error of double-precision arithmetic, applied at every operation — grows with the number of steps. Usually truncation dominates, but "just take a tiny step" is not a universal answer.

## The anatomy of a simulation

Nearly every simulation, from a pendulum to a weather forecast, has the same skeleton. First, **initialisation**: set the state, parameters, grid, and step sizes. Second, the **time-stepping loop**: repeatedly compute derivatives or forces from the current state and update the state by one step. Third, **diagnostics**: quantities monitored to check the simulation is behaving — total energy, total momentum, maximum temperature, mass conservation. Fourth, **output**: snapshots of the state saved at intervals for analysis and visualisation, usually far less often than every step, because storage is finite. Fifth, **validation**: comparison against exact solutions, limiting cases, conservation laws, and experiment.

A minimal example in Python, simulating exponential decay dy/dt = −y, shows the skeleton without any library machinery:

```python
y = 1.0          # initial state
h = 0.1          # time step
for step in range(10):
    y = y + h * (-y)   # derivative is -y; update
    print((step + 1) * h, y)
```

After ten steps this prints y ≈ 0.349 at t = 1, whereas the exact answer is e⁻¹ ≈ 0.368. The simulation ran perfectly and still missed by about 5 percent. That gap — between code that runs and physics that is right — is what Topics 2 to 7 teach you to measure and close.

## Scales: what simulation can and cannot reach

Simulation reach is set by counting. A three-dimensional grid with 1000 points per side holds 10⁹ values; at 8 bytes each that is 8 gigabytes for a single field, before any workspace. A 256³ grid holds about 1.7 × 10⁷ values, roughly 134 megabytes per field. Halving Δx in three dimensions multiplies grid points by eight, and stability limits often force Δt to halve as well, so total cost rises by a factor of about sixteen. This brutal scaling is why resolution is always a negotiation, and why clever methods — adaptive grids, spectral methods, reduced models — matter as much as raw computer speed.

Time scales bite equally: molecular vibrations have periods near 10⁻¹³ s, so reaching one microsecond atomistically takes about 10⁹ femtosecond steps. The ratio of fastest process to resolve to slowest process of interest is the fundamental difficulty of multiscale physics.

> **Misconception:** A simulation is a small copy of reality, so a bigger computer automatically gives a truer answer. A simulation is a copy of a model, solved approximately. Doubling computer power spent on the same model with the same step size changes nothing; spent on smaller steps it reduces truncation error but leaves model error untouched. The right question is never "how big was the computer?" but "what was the model, what were the step sizes, and how was the error estimated?"

## Worked examples

**Example 1 — Counting grid points and memory.** A two-dimensional temperature field is stored on a 2000 × 2000 grid of double-precision numbers (8 bytes each). The grid holds 4 × 10⁶ values, occupying 32 megabytes. Refining to 4000 × 4000 quadruples this to 128 megabytes, and if the time step must also halve for stability, the total work rises by about a factor of eight. In three dimensions the same refinement multiplies memory by eight and work by roughly sixteen.

**Example 2 — Steps to reach a physical time.** A molecular dynamics simulation uses Δt = 1 femtosecond = 10⁻¹⁵ s. To simulate 1 nanosecond (10⁻⁹ s) needs 10⁶ steps; 1 microsecond needs 10⁹ steps. If each step for a system of 10⁵ atoms takes 1 millisecond of computer time, one microsecond of simulated time costs 10⁹ × 10⁻³ s = 10⁶ s, about 12 days. This is why atomistic simulation is a nanosecond-scale tool for most systems.

**Example 3 — Truncation versus rounding.** Approximating the derivative of eˣ at x = 0 by (eʰ − 1)/h: with h = 0.1 the result exceeds the exact derivative 1 by 0.0517; with h = 0.01 the excess is 0.00502 — ten times smaller, as expected for a first-order method. But pushing to h = 10⁻¹⁶ fails completely: eʰ rounds to exactly 1 in double precision, the numerator vanishes, and the computed derivative is 0. Smaller is better only until rounding takes over.

## Exercises

1. A simulation stores five fields (density, three velocity components, pressure) on a 512³ grid, 8 bytes per value. Estimate the memory in gigabytes.
2. A weather model steps every 60 s and forecasts 10 days. How many steps? If each step takes 0.5 s of computer time, how long does the forecast take, and is it useful?
3. Classify each as ODE, PDE, or neither, with one line of justification: (a) a pendulum's angle versus time; (b) temperature in a rod; (c) populations of predator and prey; (d) the electric potential in a capacitor at fixed charge.
4. For dy/dt = −2y with y(0) = 3, take two Euler steps of h = 0.25 by hand and compare with the exact value at t = 0.5.
5. A grid refinement halves Δx in two dimensions and halves Δt. By what factor do memory and total work increase?
6. Explain why output is usually saved far less often than every time step, giving a numerical estimate for a 256³ field saved every step for 10⁵ steps.

### Solutions

1. 512³ ≈ 1.34 × 10⁸ points. Five fields × 8 bytes = 40 bytes per point, giving about 5.4 × 10⁹ bytes, roughly 5.4 gigabytes.
2. 10 days is 864,000 s, so 14,400 steps. At 0.5 s each the forecast takes 7,200 s = 2 hours, comfortably faster than real time, so it is useful. A forecast slower than the weather it predicts is worthless.
3. (a) ODE: angle is a function of time alone. (b) PDE: temperature depends on position and time. (c) ODEs: two coupled functions of time. (d) PDE (Poisson's equation) but with no time dependence; it is a boundary-value problem rather than a marching problem.
4. Step 1: y = 3 + 0.25 × (−6) = 1.5. Step 2: y = 1.5 + 0.25 × (−3) = 0.75. Exact: 3e⁻¹ ≈ 1.104. Euler decays too fast, underestimating by about 32 percent — a large error because h is not small compared with the decay time 0.5.
5. Memory ×4 (twice the points in each of two directions). Work ×8: four times the points, twice the steps.
6. One snapshot is about 134 megabytes; 10⁵ snapshots would be about 13 terabytes, and writing them would dominate the run time. Saving every 1000th step gives 100 snapshots, about 13 gigabytes, while still resolving the slow evolution of interest.

## Essay prompts

1. "Simulation is a third way of doing physics, between theory and experiment." Defend or attack this claim, using the distinction between model error, truncation error, and rounding error, and at least one example where simulation revealed something neither theory nor experiment could reach alone.
2. A colleague says: "Our simulation matches the experiment to 0.1 percent, so the model must be correct." Dissect this inference. What other explanations exist, and what checks would you demand before believing the model?
