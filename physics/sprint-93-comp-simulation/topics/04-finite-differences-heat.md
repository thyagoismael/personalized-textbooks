# Topic 4 — Finite Differences and the Heat Equation

Partial differential equations describe fields, and fields must be sampled. Finite differences replace derivatives with ratios of neighbouring grid values, turning a PDE into arithmetic on a lattice. The heat (diffusion) equation is the ideal first PDE: it is linear, forgiving, and its explicit scheme displays, in miniature, every theme of PDE simulation — stencil, boundary conditions, stability limit, and convergence under refinement.

## Derivatives from neighbouring points

On a uniform grid with spacing Δx, Taylor expansion gives the forward difference

$$ f′(x) ≈ (f(x + Δx) − f(x))/Δx $$

with error proportional to Δx (first order), and the central difference

$$ f′(x) ≈ (f(x + Δx) − f(x − Δx))/(2Δx) $$

with error proportional to Δx² (second order), because the leading error terms cancel by symmetry. For f = eˣ at x = 0 with Δx = 0.1, the forward difference overshoots the exact derivative 1 by 0.0517, while the central difference overshoots by only 0.00167 — thirty times better at the same spacing. At Δx = 0.01 the errors are 0.00502 and 1.67 × 10⁻⁵: the forward error fell tenfold, the central a hundredfold, confirming the orders.

The second derivative, which the heat equation needs, comes from adding the expansions at x ± Δx:

$$ f′′(x) ≈ (f(x + Δx) − 2f(x) + f(x − Δx))/Δx² $$

also second-order accurate. For f = sin x at x = π/2, where f′′ = −1 exactly, Δx = 0.1 gives −0.99917 (error 8.3 × 10⁻⁴) and Δx = 0.01 gives −0.999992 (error 8.3 × 10⁻⁶): a hundredfold improvement for a tenfold refinement. The pattern of grid values a formula touches is called its **stencil**; this three-point stencil is the atom of diffusion simulation.

## The FTCS scheme

Write uᵢⁿ for the temperature at grid point i and time step n. Forward in time, centred in space (FTCS) discretises ∂u/∂t = α ∂²u/∂x² as

$$ uᵢⁿ⁺¹ = uᵢⁿ + r (uᵢ₊₁ⁿ − 2uᵢⁿ + uᵢ₋₁ⁿ),    r = α Δt/Δx² $$

The dimensionless number r controls everything. Physically, each step replaces uᵢ by a weighted average of itself and its neighbours: uᵢⁿ⁺¹ = (1 − 2r)uᵢⁿ + r(uᵢ₊₁ⁿ + uᵢ₋₁ⁿ). For this to be a genuine average — no new maxima or minima created, as diffusion demands — all weights must be non-negative, requiring r ≤ 1/2. In code, the whole scheme is three lines:

```python
import numpy as np
u = np.sin(np.pi * np.linspace(0, 1, 41))  # initial profile
r = 0.4
for step in range(40):
    u[1:-1] += r * (u[:-2] - 2*u[1:-1] + u[2:])
    u[0] = u[-1] = 0.0   # boundary conditions
```

Note the array slicing: the update uses only old values because the right-hand side is fully evaluated before assignment. Updating in place point-by-point in a loop, using already-updated neighbours, silently changes the scheme (that variant is Gauss–Seidel-like and has different properties — sometimes useful, never accidental).

## Stability: the checkerboard mode

What goes wrong for r > 1/2? Consider the roughest possible profile, alternating +1, −1, +1, −1 (the checkerboard or sawtooth mode). For this mode uᵢ₊₁ + uᵢ₋₁ = −2uᵢ, so each step multiplies it by (1 − 4r). At r = 0.4 the factor is −0.6: the mode flips sign and shrinks, gone after ten steps (0.6¹⁰ ≈ 0.006). At r = 0.5 the factor is −1: the mode flips forever, never decaying — marginal. At r = 0.6 the factor is −1.4: the mode grows 40 percent per step, reaching about 29 times its initial size after ten steps and destroying the solution with grid-scale oscillations. Any rounding noise seeds this mode, so r > 1/2 always explodes eventually. This is **von Neumann stability analysis** in its simplest form: test the scheme on Fourier modes, find the amplification factor, demand its magnitude not exceed 1. The resulting constraint,

$$ Δt ≤ Δx²/(2α) $$

is the diffusion stability limit. Its quadratic dependence on Δx is punishing: halving the grid spacing quarters the allowed time step. In three dimensions the limit tightens to Δt ≤ Δx²/(6α).

## Boundary and initial conditions

A PDE simulation is specified by its initial field and its boundary conditions, and the boundary conditions are physics, not decoration. **Dirichlet** conditions fix the value at the boundary (rod ends held at 0 °C). **Neumann** conditions fix the derivative, i.e. the flux (an insulated end has ∂u/∂x = 0, implemented by mirroring: u at the ghost point equals u at the first interior point). **Periodic** conditions wrap the domain (the left neighbour of the first point is the last point), modelling an infinite or repeating medium. Choosing the wrong type changes the long-time answer completely: a rod with both ends at 0 °C cools to zero everywhere; the same rod insulated at both ends conserves total heat and settles to its initial average temperature. Many "simulation bugs" are boundary-condition mismatches between the code and the intended physics.

## A convergence study

The heat equation on 0 ≤ x ≤ 1 with α = 0.1, zero boundaries, and initial profile sin(πx) has exact solution u = sin(πx) exp(−απ²t). At t = 0.1 the centre value is exp(−0.0987) ≈ 0.90602. Running FTCS with r = 0.4 on grids of 11, 21, 41, and 81 points gives maximum errors of about 1.51 × 10⁻³, 2.59 × 10⁻⁴, 6.44 × 10⁻⁵, and 1.61 × 10⁻⁵. Each refinement (Δx halved, Δt quartered to keep r fixed) cuts error by roughly a factor of four once the grid is fine enough — clean second-order convergence, dominated by the spatial stencil since Δt ∝ Δx² makes the first-order time error also scale as Δx². This table, not a single run, is what evidence of correctness looks like. Note also the cost: the 81-point run took 160 steps against the 11-point run's 2, so total work grew by a factor of about 600 for a hundredfold error reduction.

## Implicit alternatives

The explicit stability limit can be ruinous when α is large or Δx small. Implicit schemes evaluate the spatial stencil at the new time level, requiring a linear solve each step (tridiagonal in 1D, hence cheap) but allowing Δt chosen for accuracy rather than stability. Backward Euler is unconditionally stable but first-order in time and over-damping; **Crank–Nicolson**, averaging old and new stencils, is second-order in both space and time and unconditionally stable, though it can produce non-physical oscillations for very large r with rough initial data. The explicit-versus-implicit trade — cheap steps with a stability leash versus expensive steps without one — recurs throughout PDE simulation.

> **Misconception:** If the solution blows up, the physics must be explosive. In diffusion simulation blow-up almost always means r > 1/2: a numerical instability of the checkerboard mode, in a system whose true behaviour is monotone smoothing. The signature is grid-scale zigzag growing step by step. Before questioning the physics, compute r.

## Worked examples

**Example 1 — Stability limit for a metal rod.** Steel has thermal diffusivity α ≈ 1.7 × 10⁻⁵ m²/s. With Δx = 1 cm = 0.01 m, the explicit limit is Δt ≤ (0.01)²/(2 × 1.7 × 10⁻⁵) ≈ 2.9 s. Refining to Δx = 1 mm cuts this to 0.029 s. Simulating one hour at millimetre resolution needs about 124,000 steps — trivial in 1D, but the same scaling in 3D, with 10⁹ grid points, is a serious computation.

**Example 2 — One FTCS step by hand.** Grid values (0, 10, 20, 10, 0) °C, r = 0.25. Interior updates: point 1: 10 + 0.25(0 − 20 + 20) = 10. Point 2: 20 + 0.25(10 − 40 + 10) = 15. Point 3: 10 + 0.25(20 − 20 + 0) = 10. New profile (0, 10, 15, 10, 0): the peak has diffused downward, total (sum) fell from 40 to 35 because heat left through the fixed-zero boundaries. With insulated boundaries the sum would be conserved.

**Example 3 — Choosing Δt for accuracy, not just stability.** α = 0.1, Δx = 0.025 (41 points). Stability allows Δt up to Δx²/(2α) = 0.003125 s. Running at r = 0.4 means Δt = 0.0025 s. From the convergence study, the resulting error at t = 0.1 is about 6 × 10⁻⁵, far below any plausible experimental uncertainty in α. Refining further would polish numerics while model error dominates — a waste the error budget should catch.

## Exercises

1. Compute forward and central difference approximations to the derivative of f(x) = x³ at x = 1 with Δx = 0.1, and their errors against the exact 3.
2. A material has α = 1.4 × 10⁻⁷ m²/s (a poor conductor). With Δx = 1 mm, find the explicit stability limit on Δt. How many steps to simulate one hour?
3. For r = 0.55, find the checkerboard amplification factor per step and its growth after 50 steps.
4. Grid values (5, 5, 5, 5, 5) with insulated boundaries: what does FTCS produce, for any r? What with Dirichlet boundaries fixed at 0, qualitatively?
5. In the convergence study, error fell by about 4× per refinement. Estimate the error on a 161-point grid, and the step count to reach t = 0.1 at r = 0.4.
6. Explain why updating grid points in place, left to right, using new neighbour values, is a different scheme from FTCS, and name one property that changes.

### Solutions

1. Forward: ((1.1)³ − 1)/0.1 = (1.331 − 1)/0.1 = 3.31, error +0.31. Central: ((1.1)³ − (0.9)³)/0.2 = (1.331 − 0.729)/0.2 = 3.01, error +0.01. Central is 31 times better.
2. Δt ≤ (0.001)²/(2 × 1.4 × 10⁻⁷) = 10⁻⁶/(2.8 × 10⁻⁷) ≈ 3.6 s. One hour needs about 1000 steps. Poor conductors are kind to explicit schemes; good conductors at fine resolution are not.
3. Factor 1 − 4 × 0.55 = −1.2. After 50 steps growth is 1.2⁵⁰ ≈ 2.9 × 10⁴. Even a 10 percent violation of the stability limit is catastrophic within tens of steps.
4. Insulated: the profile is already uniform with zero flux everywhere, so it stays (5, 5, 5, 5, 5) forever; total heat conserved. Dirichlet at 0: boundary-adjacent points cool first, a thermal boundary layer eats inward, and the whole rod eventually approaches 0.
5. Error ≈ 1.61 × 10⁻⁵/4 ≈ 4 × 10⁻⁶. Steps scale as 1/Δx² at fixed r: 160 × 4 = 640 steps.
6. In-place updating makes the new value at point i depend on the already-updated i − 1, so information propagates across the whole grid within one step in the sweep direction, breaking the symmetry and the explicit stencil. The scheme becomes a Gauss–Seidel-type iteration with different stability and accuracy properties (it is related to implicit methods and is in fact more stable, but it is no longer the second-order-in-space FTCS you analysed).

## Essay prompts

1. The diffusion stability limit Δt ≤ Δx²/(2α) makes explicit simulation of fast diffusion at fine resolution expensive. Explain the physical intuition behind the quadratic scaling, and discuss when you would switch to an implicit scheme, including what new problems implicitness brings.
2. Boundary conditions are physics, not decoration. Using Dirichlet, Neumann, and periodic examples, argue that a simulation's long-time behaviour is often determined more by its boundaries than by its interior scheme, and say how you would test that your boundaries match the intended system.
