# Practical Project — PHYS-061 Numerical Schrödinger Solver and Observable Plots

This project is optional, for interest and embodiment only. It is not an assignment, is not evaluated or graded, does not unlock the next sprint, and is not fed back unless you voluntarily choose to discuss it.

## Goal

Build a small numerical solver, in any language or spreadsheet environment you already use, that discretizes the one-dimensional time-independent Schrödinger equation on a grid, finds bound-state energies and wavefunctions for a chosen potential, evolves a superposition in time, and plots probability density and observable averages. Compare every numerical result against exact box results from Topic 7 before trusting it on a finite well.

## Physics used

Stationary states obey −((h/(2π))²/(2m)) d²φ/dx² + V(x) φ = E φ. On a grid with spacing Δx_grid, second derivative at point j is approximated by (φ_(j+1) − 2φ_j + φ_(j−1))/(Δx_grid)². That turns the differential equation into a matrix eigenvalue problem: kinetic matrix plus diagonal V(x_j), eigenvalues are energies, eigenvectors are φ values on the grid. Normalization becomes sum over grid points |φ_j|² Δx_grid = 1. Expectation ⟨x⟩ = sum x_j |φ_j|² Δx_grid. Superposition ψ(x, t) = c₁φ₁e^(−iE₁t/(h/(2π))) + c₂φ₂e^(−iE₂t/(h/(2π))) gives oscillating |ψ|² and ⟨x⟩(t) at frequency (E₂ − E₁)/h. Uncertainty check: Δx from grid sums, Δp from kinetic energy or derivative sums, product at least h/(4π).

## Materials

- Computer or phone already owned, with any numerical tool: Python with standard scientific libraries, a spreadsheet, or an online matrix calculator
- Notebook or text file for recording parameters and results
- Optional: graph paper if plotting by hand from printed tables
- No purchased components required

## Estimated cost and time

R$ 0 if using equipment already owned. About 2–4 hours spread over two sittings: first box validation, then finite well and time evolution. Grid of 200–500 points is enough; larger grids add waiting, not insight, at this stage.

## Safety limits

Simulation only. Battery-powered computer or phone use as normal; no mains wiring, no opened equipment, no high voltage, no lasers, no chemicals. If the computer is plugged in, use its manufactured charger only and change nothing electrical. Stop and rest eyes hourly. This project deliberately replaces bench high-voltage electron apparatus with computation, because the physics target is the equation and observables, not vacuum hardware.

## Steps

1. Choose units that keep numbers human: x in nm, energy in eV, electron mass. Convert the kinetic prefactor (h/(2π))²/(2m) into eV·nm² once, carefully, and record it. Expected value near 0.038 eV·nm². Check: box L = 1 nm then gives E₁ = prefactor × (π/L)² ≈ 0.038 × 9.87 ≈ 0.375 eV, matching Topic 7.
2. Set domain x from 0 to L = 1.0 nm, V = 0 inside, boundary φ = 0 at both ends. Build the kinetic matrix from the three-point derivative rule, add V on the diagonal, compute lowest four eigenvalues and eigenvectors with your tool's eigenvalue routine, described here in words only.
3. Normalize each eigenvector with the grid sum rule. Plot or tabulate φ₁, φ₂, φ₃ and |φ|². Count nodes. Record energies against exact n² × 0.38 eV.
4. Refine grid: double the number of points, repeat, and record how energies move. Finer grid should approach exact values, typically from below or above consistently depending on scheme; note direction and size of change.
5. Compute ⟨x⟩, Δx for φ₁ from grid sums. Compute ⟨p²⟩ from 2m(E₁ − ⟨V⟩) with V = 0, then Δp, and check ΔxΔp against h/(4π).
6. Change potential to finite well: V = −5 eV inside a 1.0 nm region centred in a wider domain, say x from −2 nm to 3 nm, V = 0 outside. Find bound states with E < 0. Plot φ decaying outside the well. Record how many bound states exist and their energies.
7. Build superposition of lowest two box states with equal weights. At several times across one beat period, compute |ψ(x, t)|² on the grid and ⟨x⟩(t). Plot ⟨x⟩ against time and measure oscillation frequency against (E₂ − E₁)/h.
8. Optional variation inside the same solver: harmonic potential V = (1/2)mω²x² with chosen curvature giving level spacing near 0.1 eV, and check equal spacing of eigenvalues.

## What to observe and record

Record grid size, spacing, domain, potential definition, unit conversion prefactor, eigenvalues, node counts, normalization sums, ⟨x⟩, Δx, Δp, uncertainty product, bound-state count for finite well, decay behaviour outside, and ⟨x⟩(t) oscillation period. Save plots of φ, |φ|², and ⟨x⟩(t) with axes labelled in nm, eV, and femtoseconds where relevant. Note every disagreement with exact results and whether grid refinement shrinks it.

## Expected results

Box L = 1.0 nm: E₁ ≈ 0.38 eV, E₂ ≈ 1.51 eV, E₃ ≈ 3.4 eV, E₄ ≈ 6.0 eV, within a few percent on a 200-point grid and closer on refinement. φ₁ no interior node, peak |φ₁|² = 2/L = 2.0 nm⁻¹ at centre. ⟨x⟩ = 0.50 nm, Δx ≈ 0.18 nm, Δp ≈ 3.3 × 10⁻²⁵ kg·m/s, product ≈ 0.57 × (h/(2π)), above the 0.50 minimum. Finite well depth 5 eV, width 1 nm: expect a small number of bound states, roughly three to five depending on exact definition, energies above −5 eV, φ decaying outside with length near 0.1–0.2 nm for states well below zero. Superposition beat: ΔE ≈ 1.13 eV, frequency ≈ 2.7 × 10¹⁴ Hz, period ≈ 3.7 fs; ⟨x⟩ oscillates about 0.50 nm with amplitude of order 0.1 nm. Harmonic variation: near-equal spacing, ground energy near half the spacing.

## Troubleshooting

Energies wildly wrong: unit prefactor error is first suspect; recheck eV, nm, and h versus h/(2π) factors of 2π. Eigenvectors not normalized: eigenvalue routines return vectors normalized as sum |φ_j|² = 1, without Δx_grid; divide by √(Δx_grid) scaling to satisfy integral rule. No bound states in finite well: domain too narrow, well sign wrong, or V defined positive; bound means E below outside potential. Oscillations absent: superposition phases omitted or E₁, E₂ swapped in sign; density must use ψ*ψ with both phase factors. Results change strongly with grid: spacing too coarse for highest state, whose wavelength 2L/n needs many points per half-wave; refine or restrict to low states.

## Harder variation

Add a barrier: V = 3 eV over a 0.3 nm region inside a wider box, place a packet or low state on one side, and examine probability leaking through as barrier height and width vary, comparing decay with e^(−2κd) from Topic 5. Or implement time evolution of a Gaussian packet under V = 0 by expanding in box eigenfunctions and watch spreading against Topic 6 formulas. Either extension reuses the same solver and turns tunnelling or spreading from formulas into observed numerical behaviour.
