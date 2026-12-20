# 7. Poisson's Equation and Boundary-Value Problems

A uniformly heated plate with cold edges, a charged region's electric potential, a membrane pushed by uniform pressure: all satisfy Poisson's equation ∇²u = f, Laplace plus a source term f. A **boundary-value problem (BVP)** is a PDE plus boundary conditions on a domain, with no time. This topic is about solving BVPs by splitting them into pieces you already know: a particular solution for the source, a harmonic correction for the boundary, and eigenfunction expansion when the source is complicated. The strategy — decompose, solve simple pieces, superpose — is the most transferable skill in the sprint.

## Sign conventions, carefully

Physics writes Poisson differently by field. Heat with source Q: steady state k∇²u + Q = 0, so ∇²u = −Q/k. Electrostatics: ∇²φ = −ρ/ε₀. Membrane under pressure p with tension T: −T∇²u = p (deflection toward pressure). Mathematics often writes ∇²u = f or −∇²u = f. The sign flips answers' signs, so state your convention every time. In this topic: ∇²u = f, and check signs against physics at the end. Example: heated plate, edges 0, Q > 0 should give u > 0 inside. ∇²u = −Q/k < 0: a function positive inside, zero on boundary, has negative Laplacian near its peak (curvature down). Consistent.

## Strategy 1: particular plus homogeneous

General solution = one particular solution u_p of ∇²u = f, plus general harmonic function. For a BVP: find any u_p (ignore BCs), then solve Laplace's equation for w with boundary values (given data − u_p on boundary), answer u = u_p + w. Check: ∇²u = f + 0 = f; on boundary u = u_p + (data − u_p) = data. This reduction works whenever you can guess a particular solution: constant f suggests quadratic polynomials, since ∇²(x²) = 2, ∇²(x² + y²) = 4.

## Worked example 1: heated disk

Disk radius R, ∇²u = −Q/k ≡ −s (s > 0 constant), u = 0 on r = R. Guess radial quadratic u_p = −s r²/4: ∇²(r²) = 4 in 2D (u = x² + y² gave 4 in Topic 6), so ∇²u_p = −s. Correct particular. On r = R, u_p = −sR²/4, need harmonic w with w = sR²/4 on boundary: constant w = sR²/4 works (constants are harmonic). Answer u = (s/4)(R² − r²). Check: u(R) = 0; maximum at centre u(0) = sR²/4 > 0, as physics requires; ∇²u = (s/4)(−4) = −s. Units: s = Q/k has units (W/m³)/(W/(m·K)) = K/m², times R² gives K. Correct. This is the 2D sibling of Topic 2's heated rod parabola u = Qx(L − x)/(2k); note 8 versus 4 in denominators, dimension matters.

## Strategy 2: eigenfunction expansion

When f is not constant or the domain is a rectangle with zero BCs, expand everything in eigenfunctions. Rectangle 0 ≤ x ≤ a, 0 ≤ y ≤ b, u = 0 on all sides, ∇²u = f(x, y). Eigenfunctions sin(nπx/a)sin(mπy/b) with eigenvalues for −∇²: λ_nm = (nπ/a)² + (mπ/b)² (verify: ∂ₓₓ gives −(nπ/a)², ∂_yy gives −(mπ/b)²). Expand f = Σ f_nm sin(nπx/a)sin(mπy/b) (double Fourier sine series), seek u = Σ u_nm sin…sin…. Then ∇²u = Σ −λ_nm u_nm sin…sin… = f, so

u_nm = −f_nm/λ_nm.

Division by λ_nm is the whole solution. Large modes (fine detail in f) are damped by 1/λ ~ 1/(n² + m²): the solution is smoother than the source by two derivatives' worth. This is why potentials look smooth even for lumpy charge distributions, and why solving Poisson numerically is stable while differentiating noisy data is not.

## Worked example 2: constant source on a square

a = b = π (chosen for clean numbers), ∇²u = −1, u = 0 on boundary. Expand f = −1 in sine series: f_nm = (4/π²)∫₀^π∫₀^π (−1)sin(nx)sin(my)dx dy. ∫₀^π sin(nx)dx = (1 − cos nπ)/n = 2/n for odd n, 0 for even. So f_nm = −16/(π²nm) for n, m odd, else 0. Then u_nm = 16/(π²nm(n² + m²)), n, m odd.

Centre (π/2, π/2): sin(nπ/2) = ±1 alternating. Leading term n = m = 1: 16/(π²·1·1·2) = 8/π² ≈ 0.811. Next n=1,m=3 and n=3,m=1: each 16/(π²·3·10) × sin(π/2)sin(3π/2) = 0.0541 × (−1) = −0.0541; two of them: −0.108. Running total ≈ 0.703. n=m=3: 16/(π²·9·18) × (+1) ≈ 0.0100, total ≈ 0.713. Converging near 0.71. Sanity: 1D analogue on [0, π], u″ = −1, u = x(π − x)/2, max π²/8 ≈ 1.23. In 2D heat escapes through four sides instead of two ends, so lower maximum 0.71 is plausible. Sign positive as required for ∇²u = −1 with zero boundary. Checks pass.

> **Misconception:** "Poisson's equation needs initial conditions because it has a source." No: Poisson is elliptic, steady. Sources replace time-dependence; boundary conditions on the whole boundary are the data. If the source changes in time, you are back to heat/wave with a source term, a different (parabolic/hyperbolic) problem.

## Green's functions, in one paragraph

The response to a point source is the **Green's function** G: ∇²G = δ (delta function, PHYS-009) with zero BCs. Then u(P) = ∫ G(P, Q)f(Q)dQ: superposition of point responses, integral version of eigenfunction expansion. In free space 3D, G = −1/(4π|P − Q|) for ∇²G = δ, giving φ = (1/4πε₀)∫ρ(Q)/|P−Q| dV, Coulomb's law as an integral. You do not need to construct G for bounded domains here; know the idea: linear PDE, point-source response, integrate. It is the same superposition principle, third costume.

## Well-posedness checklist

Before solving any BVP: (1) type and domain; (2) BCs on entire boundary, one condition per boundary point for second-order elliptic; (3) compatibility if pure Neumann (net flux = ∫f(x, y) dA); (4) expected sign/magnitude from physics; (5) after solving, substitute into PDE and BCs, check limits (source → 0 recovers Laplace; domain shrinks, u shrinks). Most BVP errors are specification errors caught by this list, not integration errors.

## Exercises

1. Solve ∇²u = 6 on disk radius 2, u = 0 on boundary, by particular-plus-homogeneous. Sign check: should u be positive or negative inside?
2. Rod version: u″ = −s, u(0) = u(L) = 0. Solve and compare maximum with disk result.
3. Rectangle a = b = π, ∇²u = sin x sin 2y, u = 0 on boundary. Find u in closed form.
4. Same square, ∇²u = −sin x sin y. Find u and its maximum.
5. Neumann compatibility: ∇²u = f in unit square, ∂u/∂n = 0 on all sides. What condition must ∫f(x, y) dA satisfy? Physical meaning for heated plate?
6. u_p = x² is a particular solution of which Poisson equation? On unit square with u = 0 on boundary, set up (do not fully solve) the harmonic correction problem.
7. Estimate: charge density has fine structure at scale d in a region size L. By what factor is that structure damped in potential relative to coarse structure? Use u_nm = −f_nm/λ_nm scaling.
8. Verify u = (1/4)(1 − x² − y²) solves ∇²u = −1 in unit disk, u = 0 on r = 1. Where is max, value?

## Solutions

1. u_p = (6/4)r² = 1.5r² (∇²r² = 4). Boundary r = 2: u_p = 6, so w = −6 constant. u = 1.5r² − 6 = 1.5(r² − 4). Negative inside, zero on boundary. Sign: ∇²u = +6 > 0 means curvature up, interior below boundary values, like a bowl. Correct.
2. Integrate: u = −sx²/2 + C₁x + C₂; u(0) = 0 gives C₂ = 0; u(L) = 0 gives C₁ = sL/2. u = sx(L − x)/2, max sL²/8 at centre. Disk max sR²/4 with diameter 2R: if L = 2R, rod max = sR²/2, double the disk's — heat escapes in more directions in 2D, lower peak. Consistent with Worked Example 2.
3. f is one eigenfunction, λ₁₂ = 1 + 4 = 5. u = −(1/5)sin x sin 2y. Check ∇²u = −(1/5)(−5)sin x sin 2y = sin x sin 2y. BCs: sin 0 = sin π = sin 2π = 0 on respective sides. Correct.
4. λ₁₁ = 2, u = (1/2)sin x sin y. Maximum 1/2 at centre. Positive, as ∇²u = −sin x sin y < 0 inside requires.
5. Integrate PDE: ∫f(x, y) dA = ∫_boundary ∂u/∂n ds = 0. So ∫f(x, y) dA must vanish. Heated plate (f = −Q/k < 0) with insulated edges: no steady state, temperature rises without bound (in model). Correct physics.
6. ∇²(x²) = 2, so ∇²u = 2. Correction w harmonic in unit square, w = −x² on boundary (so u_p + w = 0 there). Solve w by separation after splitting boundary data into four side problems and superposing — decomposition again.
7. λ ~ (π/d)² for fine, (π/L)² for coarse. Damping ratio (d/L)². Structure at d = L/10 is damped 100-fold in potential relative to equal-amplitude coarse structure. Potentials are smooth; fields (gradient, one derivative back) damped only by d/L.
8. ∇²u = (1/4)(−2 − 2) = −1. On r = 1: x² + y² = 1, u = 0. Max at origin, u = 1/4. Matches Worked Example 1 with s = 1, R = 1: sR²/4 = 1/4.

## Essay prompts

1. Explain decomposition (particular + harmonic correction) as an engineering habit: what does it buy you versus attacking the full problem at once? Give a non-PDE example of the same habit.
2. Why is potential smoother than charge density? Connect u_nm = −f_nm/λ_nm to something observable, e.g. why gravity anomalies from small buried objects are faint at the surface.
3. A simulation of a heated, insulated plate reaches a steady state. Using compatibility, argue the simulation must contain a hidden heat sink or an error. What would you check first?

## Summary

Poisson's equation ∇²u = f is Laplace plus source. Solve by particular solution plus harmonic boundary correction, or by eigenfunction expansion with u_nm = −f_nm/λ_nm, which shows solutions are smoother than sources. Pure Neumann problems need flux-source compatibility. Green's functions package point-source response for superposition by integration.

What you can now do: set up and solve BVPs on disks and rectangles, check sign and compatibility, and estimate smoothing of fine source structure.

Forward link: Topic 8 unifies heat, wave, Laplace, and Poisson as one eigenfunction machine; Poisson returns in electrostatics and gravitation.
