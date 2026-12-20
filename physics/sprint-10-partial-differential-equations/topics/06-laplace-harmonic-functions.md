# 6. Laplace's Equation and Harmonic Functions

Stretch a soap film across a bent wire frame. The film settles into the surface of least area, and its height u(x, y) satisfies, approximately for small slopes, Laplace's equation ∇²u = uₓₓ + u_yy = 0. The same equation gives steady temperature in a plate, electric potential in a charge-free region, gravitational potential, velocity potential of incompressible irrotational flow, and the deflection shape that minimises energy in several elastic problems. Solutions are called **harmonic functions**. No time, no initial condition: the boundary all around determines everything inside.

## Where it comes from

Steady heat: uₜ = 0 in uₜ = α²∇²u gives ∇²u = 0. Electrostatics: potential φ with electric field E = −∇φ; Gauss's law ∇·E = ρ/ε₀ gives −∇²φ = ρ/ε₀, so where charge density ρ = 0, ∇²φ = 0. Incompressible flow: velocity v = ∇φ (irrotational) and ∇·v = 0 give ∇²φ = 0. One equation, many physics, because all are "flux = −gradient of potential, no sources, conservation" — the pattern of Topic 2 with the time derivative removed.

## Basic properties

**Mean value property:** a harmonic function equals its average over any circle (or disk) centred at the point, as long as the disk lies in the domain: u(P) = (1/2π)∫₀^{2π} u(P + r(cos θ, sin θ))dθ. Intuition: if u at the centre exceeded the surrounding average, heat would flow outward and the centre would cool — not steady. This property is equivalent to harmonicity and is often the fastest way to prove things.

**Maximum principle:** a harmonic function on a bounded domain attains its maximum and minimum on the boundary, unless it is constant. No interior peaks or pits. Proof idea from mean value: at an interior maximum, u equals the average around it, forcing u constant nearby, and connectedness spreads constancy everywhere. Engineering meaning: steady temperature inside a plate with no internal heating cannot exceed the hottest boundary point. If your numerical solution shows an interior hot spot with no source, your code or your model is wrong. Similarly electric potential in empty space has no interior extremum — a fact with a famous consequence: no stable equilibrium for a charge in a purely electrostatic field (Earnshaw's theorem). Ion traps must use time-varying fields to cheat this.

**Uniqueness:** Dirichlet problem (u prescribed on whole boundary) has at most one solution. If u₁, u₂ both solve it, w = u₁ − u₂ is harmonic with w = 0 on boundary, so by maximum principle max w ≤ 0 and min w ≥ 0, hence w = 0. Neumann problem (∂u/∂n prescribed) determines u up to an additive constant, and needs compatibility: ∫_boundary ∂u/∂n ds = ∫_domain ∇²u dA = 0. Net flux out must be zero in steady state with no sources — conservation again. Prescribe net outward flux nonzero and no steady solution exists; temperature would drift forever.

> **Misconception:** "Harmonic means sinusoidal, like harmonics on a string." Related history, different meaning here: a harmonic function satisfies ∇²u = 0. sin x · sinh y is harmonic and not sinusoidal in y; ln r is harmonic away from the origin and not periodic at all. The link: separated solutions of Laplace's equation involve sines in one variable because the other variable supplies the cancelling curvature.

## Separation on a rectangle

Plate 0 ≤ x ≤ a, 0 ≤ y ≤ b. Suppose u = 0 on x = 0, x = a, y = 0, and u(x, b) = f(x) on top. Try u = X(x)Y(y): X″Y + XY″ = 0, so X″/X = −Y″/Y = −λ. Then X″ + λX = 0 with X(0) = X(a) = 0: λₙ = (nπ/a)², Xₙ = sin(nπx/a), as always. And Y″ − λₙY = 0 with Y(0) = 0: Yₙ = sinh(nπy/a). Note hyperbolic, not oscillatory: curvature in y must cancel curvature in x, so if X curves one way, Y curves the other. Superpose:

u(x, y) = Σₙ₌₁^∞ cₙ sin(nπx/a) sinh(nπy/a), with cₙ sinh(nπb/a) = bₙ, the Fourier sine coefficients of f.

So cₙ = bₙ/sinh(nπb/a). The sinh denominator grows exponentially in n: boundary detail (high n) decays exponentially fast away from the top edge. At distance d below the top, mode n is damped by roughly e^(−nπd/a). Fine boundary structure only affects a thin layer near the boundary. This is elliptic smoothing, the spatial analogue of heat's temporal smoothing, and it is why Laplace problems are stable: boundary noise does not penetrate.

## Worked example 1: checking harmonic functions

u = x² − y²: uₓₓ = 2, u_yy = −2, sum 0. Harmonic on whole plane. It is the potential of a quadrupole field; level curves are hyperbolas. u = e^x sin y: uₓₓ = e^x sin y, u_yy = −e^x sin y, sum 0. Harmonic. u = ln√(x² + y²) = ln r: in polar, ∇²u = u_rr + (1/r)u_r = −1/r² + 1/r² = 0 for r > 0. Harmonic away from origin, singular at origin — the potential of a line charge / line heat source. The singularity is the source, concentrated at a point. u = x² + y²: ∇²u = 4 ≠ 0, not harmonic; it has an interior minimum at origin, violating the maximum principle, as it must since it solves Poisson's equation ∇²u = 4 instead.

## Worked example 2: rectangle with constant top temperature

a = b = 1, f(x) = 100. bₙ = 400/(nπ) for odd n (Topic 3), else 0. u(x, y) = Σ_odd (400/(nπ)) sin(nπx) sinh(nπy)/sinh(nπ). Centre (0.5, 0.5): n = 1 term: (400/π)(1)(sinh(π/2)/sinh π) = 127.3 × (2.301/11.549) ≈ 127.3 × 0.199 ≈ 25.4. n = 3 term: (400/(3π)) sin(3π/2) sinh(3π/2)/sinh(3π) ≈ 42.4 × (−1) × 0.00898 ≈ −0.38. Total ≈ 25.0 °C. Sanity: three sides at 0, one at 100, centre should be well below 50; 25 is plausible, and by symmetry arguments for a square with one hot side the centre is exactly 25 (average of four rotations). The series agrees. Limiting check: y → 1 recovers f in Fourier sense; y → 0 gives 0. Correct.

## Exercises

1. Which are harmonic: (a) xy, (b) x³ − 3xy², (c) sin x cosh y, (d) e^(x²−y²)? Verify by computing ∇²u.
2. u harmonic in a disk, u = 10 + 5cos θ on boundary r = 1. Find u at centre without solving fully. (Mean value.)
3. A plate's boundary temperatures range between 20 and 80 °C, no internal heating. Bound the interior temperature. What if there is internal heating?
4. Neumann problem on a square: ∂u/∂n = 1 on all sides. Does a solution exist? Why?
5. Rectangle a = 2, b = 1, sides and bottom 0, top f(x) = sin(πx/2). Write u(x, y) in closed form (one mode). Verify BCs.
6. Show u = arctan(y/x) (angle θ) is harmonic where defined. Hint: polar Laplacian, u depends only on θ, u_θθ = 0. Where does it fail to be a good single-valued function?
7. Two harmonic functions agree on the boundary of a domain. Prove they agree inside, citing the right principle.
8. Estimate damping: boundary mode n = 5 on plate width a, at distance d = a/2 from that boundary. Factor e^(−nπd/a) ≈ ?

## Solutions

1. (a) uₓₓ = 0, u_yy = 0: harmonic. (b) uₓₓ = 6x, u_yy = −6x: harmonic (real part of z³). (c) uₓₓ = −sin x cosh y, u_yy = +sin x cosh y: harmonic. (d) uₓ = 2x u, uₓₓ = (2 + 4x²)u; u_yy = (−2 + 4y²)u; sum = 4(x² + y²)u ≠ 0: not harmonic.
2. Centre value = boundary average = (1/2π)∫(10 + 5cos θ)dθ = 10. The cos term averages out.
3. Interior between 20 and 80 °C by maximum principle. With internal heating, ∇²u = −Q/k < 0 (Poisson), interior can exceed boundary maximum — a heated rod with cold ends, Topic 2 Exercise 7, is the 1D picture.
4. No. Compatibility requires total outward flux ∫∂u/∂n ds = 0; here it is perimeter × 1 > 0. Physically heat leaves everywhere with no source: temperature falls, no steady state.
5. f is already mode n = 1 with a = 2: b₁ = 1. u = sin(πx/2)·sinh(πy/2)/sinh(π/2). Check: x = 0, 2: sin 0 = sin π = 0. y = 0: sinh 0 = 0. y = 1: sin(πx/2) = f. PDE: uₓₓ = −(π/2)²u, u_yy = +(π/2)²u, sum 0.
6. ∇²u = u_rr + (1/r)u_r + (1/r²)u_θθ = 0 since u = θ has u_r = 0, u_θθ = 0. Fails at origin and across a branch cut: θ jumps by 2π around any loop enclosing origin, so no single-valued continuous θ on a punctured plane. Locally harmonic, globally obstructed — the mathematics behind vortices and phase winding.
7. Difference w harmonic, zero on boundary. Maximum principle: max w on boundary = 0, min w = 0, so w ≡ 0.
8. e^(−5π/2) = e^(−7.85) ≈ 3.9×10⁻⁴. Mode 5 detail is essentially gone half a width in. Boundary roughness is a surface effect.

## Essay prompts

1. Explain the maximum principle to an engineer checking a thermal simulation. What interior feature would prove the simulation or model wrong, and what are two possible causes?
2. Why can a charge not sit in stable equilibrium in a static electric field in empty space? Connect Earnshaw's theorem to the maximum principle, and say how ion traps evade it.
3. Compare smoothing in heat (time) and Laplace (space): in each case, what happens to fine detail, and what exponential factor controls it?

## Summary

Laplace's equation ∇²u = 0 describes steady, source-free potential fields. Harmonic functions obey the mean value property and maximum principle, giving uniqueness for Dirichlet problems and a compatibility condition for Neumann problems. Separation on a rectangle pairs sines in one direction with sinh in the other; boundary detail decays exponentially into the interior.

What you can now do: test harmonicity, bound interior values from boundary data, solve rectangle problems by separation, and spot impossible steady-state specifications.

Forward link: Topic 7 adds sources — Poisson's equation — and assembles full boundary-value problems; Laplace returns in electromagnetism and fluid mechanics.
