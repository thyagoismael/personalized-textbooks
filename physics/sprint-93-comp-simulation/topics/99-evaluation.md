# Evaluation — PHYS-093 Simulation of Physical Systems

Sprint UUID: 24a6ec3c-9643-4b20-b6ce-679b10078644

Only this evaluation is fed back. Answer all, show working and assumptions, no solutions in this PDF, submit with the UUID quoted exactly. Roughly ninety minutes, without notes first.

## Calculation questions

1. Euler for dy/dt = −y, y(0) = 1, h = 0.2: value at t = 1 after five steps? Exact value and percentage error?
2. An RK4 integration has global error 1.6 × 10⁻⁴ at h = 0.4. Estimate errors at h = 0.2 and h = 0.1 assuming fourth-order scaling, and state one reason scaling might fail.
3. Explicit Euler on x′′ = −4x (ω = 2 rad/s) with h = 0.05 s: amplitude growth factor per step, steps per period, and approximate amplitude growth per period.
4. Heat equation, α = 2.0 × 10⁻⁵ m²/s, Δx = 0.005 m: maximum stable explicit Δt? A colleague uses Δt = 1.0 s; compute r and predict the failure signature.
5. Sound waves, c = 343 m/s, grid Δx = 0.02 m: CFL limit on Δt? Points per wavelength at 5 kHz, and is that comfortable?
6. Lennard-Jones U(r) = 4ε[(σ/r)¹² − (σ/r)⁶]: compute U/ε at r = 1.2σ, state where the minimum is and its depth, and whether the force at 1.2σ is attractive or repulsive.
7. An MD simulation gives mean kinetic energy per atom 8.29 × 10⁻²¹ J. Estimate temperature. How many steps at Δt = 2 fs simulate 10 ns?
8. Direct pair forces for N = 20,000 atoms: how many pairs per step? With a cutoff giving about 60 neighbours per atom, roughly how many pair evaluations, and what speedup?
9. A second-order scheme gives Q = 50.8 at Δx = 0.04 and Q = 50.2 at Δx = 0.02. Richardson-extrapolate the exact Q and estimate the fine run's error.
10. Upwind advection, a = 3 m/s, Δx = 0.02 m, Courant number C = 0.75: find Δt and estimate numerical diffusivity. Compare with a physical diffusivity of 10⁻⁴ m²/s.
11. A three-dimensional grid is 400³ with four double-precision fields. Memory in gigabytes? If Δx halves in all directions, new memory and approximate work factor including the time step for an explicit diffusion scheme.
12. FTCS heat scheme run at r = 0.75: checkerboard amplification factor per step, growth after 10 steps, and the correct remedy (two options).

## Essay questions

1. Accuracy, stability, and geometric fidelity are different virtues. Explain each with an example from this sprint, and choose an integrator for (a) a million-period orbit, (b) a stiff chemical system, (c) a smooth trajectory over ten periods, justifying each.
2. Convergence under refinement proves verification, not validation. Explain the distinction, and design checks that would catch (a) a boundary-condition error, (b) a wrong physical model, in a heat-transfer simulation.
3. Numerical diffusion can masquerade as physical viscosity. Explain the mechanism in upwind advection, how you would detect it, and why calibrating viscosity at one resolution is dangerous.
4. A simulation figure can mislead through colour scale, interpolation, and animation choices. Give one concrete failure of each kind and the honest practice that prevents it, tying at least one to a diagnostic use of visualisation.

## Self-report

Rate 1–5: why simulate; Euler; RK4/Verlet; finite differences/heat; waves/advection; molecular dynamics; stability/convergence; visualisation. One idea to re-teach differently.
