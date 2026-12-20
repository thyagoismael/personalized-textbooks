# Topic 5 — PDEs II: Waves, Advection, and the Courant Condition

Diffusion smooths; waves and advection transport. The wave equation propagates disturbances at finite speed without (ideally) changing their shape, and the advection equation carries a profile along with a flow. Simulating transport brings a new stability law — the Courant–Friedrichs–Lewy (CFL) condition — and a new failure mode: numerical diffusion and dispersion, where the scheme itself smears or ripples the solution in ways that mimic physics.

## The advection equation and upwinding

The simplest transport model is linear advection,

$$ ∂u/∂t + a ∂u/∂x = 0 $$

whose exact solution is rigid translation: u(x, t) = u₀(x − at). A pulse moves at speed a, unchanged. Discretising ∂u/∂x with a central difference and time with forward Euler turns out to be unconditionally unstable — errors grow for every Δt. The fix is **upwinding**: difference in the direction the information comes from. For a > 0,

$$ uᵢⁿ⁺¹ = uᵢⁿ − C (uᵢⁿ − uᵢ₋₁ⁿ),    C = a Δt/Δx $$

where C is the **Courant number**. The scheme is stable for 0 ≤ C ≤ 1. Physically, C is the fraction of a grid cell the flow crosses per step; stability requires information not to skip over a cell, because the stencil can only see immediate neighbours. This is the CFL condition: the numerical domain of dependence must contain the physical one. If the true solution at a point depends on initial data the stencil never samples, no scheme of that form can be right.

Upwinding's price is **numerical diffusion**: the scheme behaves like advection plus a small diffusion term with coefficient approximately (aΔx/2)(1 − C). A sharp pulse gradually smears, exactly as if the medium had viscosity. With a = 1 m/s, Δx = 0.01 m, and C = 0.5, the numerical diffusivity is about 0.0025 m²/s — enormous compared with molecular diffusion in air (about 2 × 10⁻⁵ m²/s). At C = 1 exactly, numerical diffusion vanishes and the scheme translates the profile perfectly, cell by cell; but C = 1 everywhere is achievable only for constant a on a uniform grid. In real flows, numerical diffusion is a leading error, and mistaking it for physical viscosity has misled many simulation studies. Higher-order upwind and flux-limiting schemes exist precisely to reduce it while keeping stability.

## The wave equation

The wave equation ∂²u/∂t² = c² ∂²u/∂x² discretises naturally with centred differences in both time and space (leapfrog):

$$ uᵢⁿ⁺¹ = 2uᵢⁿ − uᵢⁿ⁻¹ + C² (uᵢ₊₁ⁿ − 2uᵢⁿ + uᵢ₋₁ⁿ),    C = c Δt/Δx $$

Two previous time levels are needed, reflecting that the PDE is second order in time and needs both initial displacement and initial velocity. Stability requires C ≤ 1: again CFL, the wave must not cross more than one cell per step. For sound in air, c = 343 m/s, a grid of Δx = 1 cm forces Δt ≤ 0.01/343 ≈ 2.9 × 10⁻⁵ s. For electromagnetic waves on a 1 mm grid, Δt ≤ 0.001/(3 × 10⁸) ≈ 3.3 × 10⁻¹² s — picosecond steps, which is why full-wave electromagnetic simulation of macroscopic objects is expensive, and why circuit and ray approximations exist.

Unlike upwind advection, leapfrog wave propagation has little numerical diffusion; instead it has **numerical dispersion**: waves of different wavelengths travel at slightly different numerical speeds, so a sharp pulse develops trailing ripples. The error is worst for wavelengths of a few grid cells; a common rule is at least 10–20 points per wavelength for acceptable phase accuracy. Dispersion errors do not decay — they accumulate as phase error, so long propagation distances demand finer grids even when stability is satisfied.

## Boundary conditions for waves: reflection and absorption

Wave boundaries are where simulations most visibly lie. A fixed end (u = 0) reflects a pulse inverted; a free end (∂u/∂x = 0) reflects it upright; both are correct physics for a string. But often the computational domain is a window cut from a larger world — sound radiating to infinity, seismic waves leaving a region — and reflections from the artificial boundary contaminate the interior. **Absorbing boundary conditions** and perfectly matched layers (PML) are engineered to let waves exit with minimal reflection. Their quality is measured in reflection coefficients, and a careless boundary can dominate the error budget of an otherwise excellent scheme. The diagnostic habit: enlarge the domain or improve the boundary and check the interior answer does not change.

## Conservation form and shocks

When transport is nonlinear, as in gas dynamics, profiles can steepen into shocks: near-discontinuities across which density, pressure, and velocity jump. Pointwise finite differences fail at shocks; the correct framework is **conservation form**,

$$ ∂u/∂t + ∂F(u)/∂x = 0 $$

discretised by finite volumes: track cell averages, update by fluxes through cell faces. Conservative schemes guarantee the correct shock speed even when the shock is smeared over a few cells — a property non-conservative schemes lack, converging confidently to wrong answers. This is a deep lesson: for nonlinear PDEs, the form in which you discretise can matter more than the order of accuracy. Computational fluid dynamics, weather prediction, and astrophysical hydrodynamics all rest on conservative finite-volume methods with flux limiters to suppress oscillations near shocks.

## Putting transport and diffusion together

Real systems combine mechanisms: advection–diffusion, reaction–diffusion, Navier–Stokes flow. Each mechanism brings its own stability constraint — CFL for transport, Δt ≤ Δx²/(2α) for diffusion — and explicit schemes must obey the stricter. The dimensionless ratio deciding which mechanism dominates on a grid is the **cell Péclet number**, Pe = aΔx/α: large Pe means transport-dominated (upwind, watch numerical diffusion), small Pe means diffusion-dominated (centred differences fine, watch the diffusion time-step limit). Operator splitting — advancing each mechanism in turn with its own scheme — is a common strategy, at the price of splitting error. The mature workflow is always the same: identify mechanisms, nondimensionalise, choose schemes per mechanism, verify convergence.

```python
import numpy as np
# Upwind advection of a pulse, a = 1, C = 0.5, periodic domain
N = 200
u = np.exp(-((np.linspace(0, 1, N) - 0.25) / 0.05) ** 2)
C = 0.5
for step in range(200):
    u = u - C * (u - np.roll(u, 1))
# pulse centre has moved 200 * C cells = 100 cells = half the domain,
# and numerical diffusion has lowered and widened the peak
```

Running this shows the peak reduced and broadened relative to the exact rigid translation — numerical diffusion made visible, and quantifiable by comparing peak height and width against the exact solution.

> **Misconception:** Numerical diffusion is just a small smoothing, harmless if the picture still looks right. Numerical diffusion is indistinguishable in output from physical diffusion: it damps turbulence, thickens boundary layers, and decays vortices exactly as viscosity would. A simulation can match an experiment for the wrong reason — numerical viscosity standing in for missing physics — and then fail when resolution changes. The test is refinement: physical diffusion is resolution-independent; numerical diffusion shrinks as Δx shrinks.

## Worked examples

**Example 1 — CFL step for a river model.** Flow speed a = 2 m/s, grid Δx = 10 m. CFL requires Δt ≤ Δx/a = 5 s. Running at C = 0.8 gives Δt = 4 s. Simulating one day (86,400 s) needs 21,600 steps. Refining the grid to Δx = 2 m forces Δt ≤ 1 s and five times the points: work rises by a factor of 25 in one dimension, more in two or three.

**Example 2 — Numerical diffusion estimate.** Advection at a = 5 m/s on a grid Δx = 0.1 m with C = 0.5: numerical diffusivity ≈ (aΔx/2)(1 − C) = (0.5/2)(0.5) = 0.125 m²/s. A pollutant pulse simulated for 100 s spreads with width about √(2 × 0.125 × 100) = 5 m from numerics alone. If the physical diffusivity is 0.01 m²/s, the simulation's spreading is dominated twelvefold by the scheme — the plume width in the output says almost nothing about the river.

**Example 3 — Points per wavelength.** A 1 kHz sound wave in air has wavelength 0.343 m. A grid Δx = 1 cm gives about 34 points per wavelength, comfortable for leapfrog phase accuracy. At 10 kHz the wavelength is 3.43 cm, only about 3.4 points per wavelength: the wave is barely represented, dispersion is severe, and the simulated speed and shape will be visibly wrong despite C ≤ 1 stability. Stability is not accuracy, again.

## Exercises

1. A wave simulation has c = 1500 m/s (sound in water) and Δx = 0.5 m. Find the maximum stable Δt and the steps needed for 2 s of simulated time at C = 0.9.
2. Upwind advection with a = 3 m/s, Δx = 0.02 m, Δt = 0.004 s: compute C, check stability, and estimate numerical diffusivity.
3. Explain in words why central differencing of advection with forward Euler is unstable, in terms of domains of dependence or amplification, and why upwinding fixes it.
4. A pulse reflects from a fixed end and later from a free end. Sketch (describe) its sign after each reflection, starting positive.
5. A shock-capturing code uses a non-conservative scheme and converges under refinement to a shock moving 5 percent too slowly. Why does refinement not fix it, and what property must the scheme have?
6. Cell Péclet number: a = 0.1 m/s, Δx = 0.01 m, α = 10⁻⁵ m²/s. Compute Pe and state which mechanism dominates at grid scale and which stability limit is likely stricter.

### Solutions

1. Δt ≤ Δx/c = 0.5/1500 ≈ 3.33 × 10⁻⁴ s. At C = 0.9, Δt = 3.0 × 10⁻⁴ s, so 2 s needs about 6,700 steps.
2. C = aΔt/Δx = 3 × 0.004/0.02 = 0.6, stable (C ≤ 1). Numerical diffusivity ≈ (aΔx/2)(1 − C) = (0.06/2)(0.4) = 0.012 m²/s.
3. Centred differencing samples both neighbours symmetrically, so the scheme has no preferred direction and does not respect that information travels only downstream; von Neumann analysis gives amplification magnitude above 1 for all Δt, so grid-scale modes grow. Upwinding differences against the flow direction, so each new value is a weighted average of upstream values (for C ≤ 1), which cannot create new extrema and respects the physical domain of dependence.
4. Fixed end: reflection inverts, pulse becomes negative. Free end: reflection preserves sign, so after the second reflection it remains negative. (Equivalently, one inversion total.)
5. Refinement makes a scheme converge to the solution of the equations it actually discretises; a non-conservative discretisation of a nonlinear conservation law effectively solves a different weak formulation, whose shock speed violates the Rankine–Hugoniot jump condition. The scheme must be in conservation form — cell averages updated by flux differences — so that total conserved quantity is respected exactly and shock speed is correct.
6. Pe = aΔx/α = 0.1 × 0.01/10⁻⁵ = 100. Transport dominates at grid scale. CFL limit Δt ≤ Δx/a = 0.1 s; diffusion limit Δt ≤ Δx²/(2α) = 10⁻⁴/(2 × 10⁻⁵) = 5 s. The CFL (transport) limit is far stricter.

## Essay prompts

1. The CFL condition is often stated as a stability rule, but it is really a statement about information. Explain this interpretation, and discuss what it implies for the cost of simulating fast waves in large domains. When is it legitimate to circumvent CFL with implicit methods, and what accuracy is traded away?
2. Numerical diffusion can masquerade as physical viscosity. Design a numerical experiment that distinguishes the two in a given code, and discuss the danger of calibrating a physical parameter (such as viscosity or diffusivity) against experiment at a single resolution.
