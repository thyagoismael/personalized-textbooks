# Topic 7 — Stability, Convergence, and Knowing Whether to Believe a Simulation

A simulation that runs is not a simulation that is right. This topic collects the theory and practice of trust: stability (errors do not explode), consistency (the discrete equations approach the intended ones), convergence (the numerical solution approaches the true solution of the model), and validation (the model approaches reality). The Lax equivalence theorem ties the first three together for linear problems: for a consistent scheme, stability is equivalent to convergence. Everything else in this topic is how to demonstrate these properties in practice, on a deadline, with finite computer time.

## The error budget

Every number a simulation reports carries layered errors. **Model error**: the equations omit or approximate physics (pair potential instead of quantum mechanics, no turbulence closure, idealised geometry). **Discretisation error**: finite Δx and Δt (truncation). **Iterative error**: linear and nonlinear solvers stopped at finite tolerance. **Statistical error**: finite sampling in MD or Monte Carlo. **Rounding error**: finite-precision arithmetic. A credible simulation states an error budget: which term dominates, how each was estimated, and what precision the final claim can therefore support. Reporting six significant figures when model error is 5 percent is not precision; it is decoration. Conversely, polishing discretisation error far below model error wastes computer time that could explore parameter uncertainty instead.

## Convergence studies and Richardson extrapolation

The practical proof of discretisation control is the **refinement study**: run at successively finer resolution, measure a quantity of interest Q (peak temperature, drag coefficient, diffusion constant), and show Q settles. If the scheme is order p, then Q(h) ≈ Q_exact + C hᵖ. With runs at h and h/2, the error in the finer run is approximately (Q(h/2) − Q(h))/(2ᵖ − 1), and **Richardson extrapolation** estimates the exact value as Q(h/2) + (Q(h/2) − Q(h))/(2ᵖ − 1). With three resolutions, the observed order p can itself be measured from error ratios, checking that the scheme performs as theory promises — the heat-equation study in Topic 4 showed clean second order. Failure to show the expected order is a bug alarm: wrong boundary implementation, inconsistent stencil, or unresolved features (a shock or boundary layer thinner than the grid) all announce themselves this way.

Refinement must be done honestly: refine space and time together according to the scheme's scaling (for explicit diffusion, Δt ∝ Δx² at fixed r), keep the physical problem identical, and compare the same quantity extracted the same way. Changing the model while refining — a different cutoff, a different domain — confounds the study.

## Stability revisited: amplification factors

Von Neumann analysis, met in Topic 4, is the general tool: substitute a Fourier mode into the scheme, compute the amplification factor G per step, require |G| ≤ 1 for all wavenumbers. It yields the diffusion limit r ≤ 1/2, the CFL condition C ≤ 1, and Euler's h < 2/λ, all as instances of one principle. Two refinements matter in practice. First, stability of each mechanism separately does not guarantee stability of the combination; coupled and nonlinear problems can destabilise through interactions no single-mode analysis sees. Second, **conditional stability** is the norm for explicit schemes, and the binding constraint often comes from the smallest cell or fastest wave in a corner of the domain, dictating the global step. Adaptive mesh refinement and local time stepping exist to escape that tyranny, at considerable complexity cost.

## Verification versus validation

**Verification** asks: are we solving the equations right? Tools: convergence studies, comparison with exact solutions of simplified cases, conservation checks (mass, momentum, energy budgets closing to tolerance), symmetry checks, and code comparison against independent implementations. **Validation** asks: are we solving the right equations? Tools: comparison with experiment across regimes, sensitivity analysis over model parameters, and checking that calibrated parameters stay physical. The distinction matters because the remedies differ: verification failures need better numerics; validation failures need better physics. A simulation can be perfectly verified and completely invalid — solving Lennard-Jones argon flawlessly tells you nothing about water. It can also appear validated by luck, with numerical and model errors cancelling at the calibration point and diverging elsewhere, which is why validation demands out-of-sample tests: predict a condition not used in calibration, then measure.

## Conservation and sanity diagnostics

Cheap, powerful checks run inside every simulation. Conserved quantities should stay conserved to a stated tolerance: total energy in NVE MD, total mass in a flow solver, charge in a plasma code. Bounds should hold: concentrations non-negative, temperatures above absolute zero, probabilities summing to one. Symmetries should hold: a symmetric setup producing asymmetric output has a bug or a genuine symmetry-breaking instability, and distinguishing those is itself a check (refine: numerical asymmetry shrinks, physical instability persists and grows from any seed). Limiting cases should be recovered: turn off drag and recover the parabola; turn off interaction and recover the ideal gas; make the grid coarse and the step tiny and compare against theory. Each check is a tripwire laid for a specific failure class.

## Reproducibility

A result that cannot be rerun cannot be trusted or extended. Reproducible simulation records: code version, input parameters, grid and step sizes, solver tolerances, random seeds, and environment. Randomised methods (Monte Carlo, Langevin dynamics) must report seeds and sample counts; chaotic systems must report that trajectories are statistically, not pointwise, reproducible. Floating-point arithmetic is not associative, so parallel reductions can change last bits between runs and, in chaotic systems, eventually everything — another reason statistical products, not single trajectories, are the deliverable there. Archiving inputs and analysis scripts alongside results is not bureaucracy; it is what separates a measurement from a memory, and it makes later extension possible.

> **Misconception:** Convergence under refinement proves the simulation is correct. It proves the numerical solution approaches the exact solution of the discrete model's equations — verification. It says nothing about whether those equations describe the real system, whether boundary conditions match the apparatus, or whether parameters are right. Validation against independent data is a separate obligation, and skipping it is how beautifully converged wrong answers are published.

## Worked examples

**Example 1 — Richardson extrapolation.** A second-order scheme gives peak temperature Q = 412.8 K at Δx = 0.04 m and Q = 410.9 K at Δx = 0.02 m. Error in the fine run ≈ (410.9 − 412.8)/(2² − 1) = −1.9/3 ≈ −0.63 K, so the extrapolated exact value is about 410.9 − 0.63 = 410.3 K. Reporting "410.9 ± 0.6 K (discretisation)" is honest; reporting 410.900 K is not. A third run at Δx = 0.01 m should give about 410.45 K if second order holds; if it gives 408 K, something else is wrong.

**Example 2 — Observed order.** Errors at Δx = 0.1, 0.05, 0.025 are 8.0 × 10⁻³, 2.1 × 10⁻³, 5.4 × 10⁻⁴. Ratios: 8.0/2.1 ≈ 3.8 and 2.1/0.54 ≈ 3.9, so observed order p = log₂(3.9) ≈ 1.96 — clean second order. If instead errors were 8.0, 7.5, 7.2 (×10⁻³), the scheme is barely converging: suspect a first-order boundary treatment, an inconsistent term, or error dominated by something refinement does not touch, such as iterative tolerance or model error in the reference solution.

**Example 3 — Error budget.** An MD diffusion coefficient is reported as D = 2.31 × 10⁻⁹ m²/s. Statistical error from block averaging: ±0.04. Finite-size correction estimate: ±0.05. Potential model error, judged by comparing two reputable potentials: ±0.25 (all ×10⁻⁹). The budget is dominated by the potential; total uncertainty is about ±0.26, so D = (2.3 ± 0.3) × 10⁻⁹ m²/s is the honest statement, and running ten times longer to shrink statistical error would be wasted effort. Improving the potential is the only lever that matters.

## Exercises

1. A first-order method gives Q(h) = 10.40 and Q(h/2) = 10.20. Estimate the exact Q and the fine run's error. Repeat assuming second order with the same numbers, and comment.
2. Errors at three resolutions (halving each time) are 1.6 × 10⁻², 4.0 × 10⁻³, 1.0 × 10⁻³. What is the observed order? Predict the error at the next refinement.
3. Classify each check as verification or validation: (a) energy conservation in NVE MD; (b) comparing simulated melting point with experiment; (c) grid refinement study; (d) predicting a new alloy's conductivity before measuring it.
4. A flow simulation conserves mass to 10⁻¹² relative error but its drag disagrees with wind-tunnel data by 20 percent at all resolutions. Where does the problem most likely lie, and what do you examine first?
5. A chaotic system has Lyapunov exponent λ = 1.0 s⁻¹. Initial uncertainty 10⁻¹² grows as exp(λt). When does it reach order 1? What does this imply for reporting trajectories?
6. Draft an error budget (invented but plausible numbers) for a simulated projectile range with quadratic drag, listing at least four error sources and identifying the dominant one.

### Solutions

1. First order: fine error ≈ (10.20 − 10.40)/(2 − 1) = −0.20, exact ≈ 10.00. Second order: fine error ≈ −0.20/3 ≈ −0.067, exact ≈ 10.13. Same data, different assumed order, materially different extrapolation — which is why three resolutions, measuring the order, beat two resolutions assuming it.
2. Each halving quarters the error: second order. Next error ≈ 2.5 × 10⁻⁴.
3. (a) Verification. (b) Validation. (c) Verification. (d) Validation, and the strongest kind: an out-of-sample prediction.
4. Verification looks sound (conservation, resolution-independence), so suspect validation: the model. Examine turbulence modelling, boundary conditions versus the tunnel (blockage, inflow turbulence), geometry fidelity, and whether the flow regime (Reynolds number, transition) matches. More refinement will not fix a modelling error.
5. exp(t) = 10¹² gives t = ln(10¹²) ≈ 27.6 s. Beyond a few tens of seconds, pointwise trajectory prediction is meaningless regardless of integrator quality; report statistics — means, distributions, spectra — with sampling error bars.
6. Example: discretisation (RK4, verified by step halving) ±0.01 m; drag coefficient uncertainty ±5 percent giving ±8 m; wind variation ±3 m; launch speed measurement ±0.5 percent giving ±2 m; air density model ±1 m. Dominant: drag coefficient. The remedy is measuring drag better, not refining the integrator.

## Essay prompts

1. "Verification is mathematics; validation is physics." Explain the distinction with examples, and argue where the boundary blurs in practice — for instance, when experimental data are used to choose grid resolution or calibrate a potential.
2. A simulation group has budget for one more run: either double resolution, or the same resolution with a perturbed physical parameter. Using error-budget reasoning, discuss how they should decide, and what each choice teaches that the other cannot.
