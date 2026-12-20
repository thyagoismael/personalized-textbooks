# 1. Classification of PDEs, Boundary and Initial Conditions

Hold one end of a metal rod in a flame and the other end in ice water. After a while the temperature varies along the rod but stops changing in time. Before that, it varies with both position and time. One function, T(x, t), must describe the whole history. An ordinary differential equation (ODE) describes a function of one variable. A **partial differential equation (PDE)** is an equation involving partial derivatives of a function of two or more independent variables. This sprint is about the three PDEs that dominate physics and engineering: heat (diffusion), wave, and Laplace/Poisson (steady potential). Almost every field problem you will meet — temperature, vibration, electric potential, fluid pressure, stress — is one of these, or a close relative.

## What a PDE says

Write u(x, t) for an unknown quantity: temperature, displacement, potential. Subscripts denote partial derivatives: uₓ = ∂u/∂x, uₜ = ∂u/∂t, uₓₓ = ∂²u/∂x², uₓₜ = ∂²u/∂x∂t. A PDE is a local rule linking these derivatives at each point. Examples:

- Heat: uₜ = α²uₓₓ. Rate of change in time is proportional to curvature in space.
- Wave: uₜₜ = c²uₓₓ. Acceleration is proportional to curvature.
- Laplace: uₓₓ + u_yy = 0, written ∇²u = 0. No time at all; curvature in x cancels curvature in y.

The **order** of a PDE is the highest derivative present: all three above are second order. A PDE is **linear** if u and its derivatives appear only to the first power, with coefficients depending at most on the independent variables. uₜ = α²uₓₓ is linear; uₜ = u·uₓ is not, because u multiplies a derivative. Linearity matters enormously: for a linear homogeneous PDE, sums of solutions are solutions (**superposition**). That single fact is what makes separation of variables and Fourier series work. A PDE is **homogeneous** if every term contains u or a derivative; uₓₓ + u_yy = f(x, y) with a given source f is inhomogeneous (Poisson's equation).

## The three types

Second-order linear PDEs in two variables fall into three types, named after conic sections because the algebra is the same. For A uₓₓ + B uₓy + C u_yy + (lower terms) = 0, compute the discriminant B² − 4AC:

| Type | Sign | Prototype | Behaviour |
|---|---|---|---|
| Parabolic | B² − 4AC = 0 | heat uₜ = α²uₓₓ | smoothing, irreversible, infinite signal speed in the model |
| Hyperbolic | B² − 4AC > 0 | wave uₜₜ = c²uₓₓ | propagation at finite speed c, reversible |
| Elliptic | B² − 4AC < 0 | Laplace uₓₓ + u_yy = 0 | steady, determined by boundary all around, maximum principle |

Check the prototypes. Heat: write α²uₓₓ − uₜ = 0, so in variables (x, t), A = α², B = 0, C = 0 (no uₜₜ term), discriminant 0. Wave: c²uₓₓ − uₜₜ = 0, A = c², C = −1, discriminant 0 − 4(c²)(−1) = 4c² > 0. Laplace: A = C = 1, discriminant −4 < 0. The classification is not decoration: it tells you what data you must supply and what behaviour to expect before solving anything.

## Domain, boundary conditions, initial conditions

A PDE alone has infinitely many solutions. A well-posed problem specifies a **domain** (the region of space, and time interval, where u is wanted) plus conditions on its edge. **Initial conditions (ICs)** give u (and, for second-order-in-time equations, uₜ) at t = 0. **Boundary conditions (BCs)** give information at the spatial boundary for all t. Three standard kinds:

- **Dirichlet:** u is prescribed on the boundary. Rod end held at 0 °C: u(0, t) = 0. String end fixed: u(0, t) = 0.
- **Neumann:** the normal derivative ∂u/∂n is prescribed. Insulated rod end: uₓ(0, t) = 0, because heat flux is proportional to −uₓ. A free string end also gives uₓ = 0.
- **Robin (mixed):** a combination, a·u + b·∂u/∂n = g. Newton's cooling at a surface: −k uₓ = h(u − u_air). Heat loss proportional to temperature excess.

How many conditions? Rule of thumb: one IC per order in time, and BCs covering the spatial boundary. Heat (first order in t): one IC, u(x, 0) = f(x). Wave (second order in t): two ICs, u(x, 0) = f(x) and uₜ(x, 0) = g(x) — position and velocity, exactly as in mechanics. Laplace (no t): no ICs, BCs on the whole closed boundary. Supplying the wrong amount is not a technicality: too few leaves the problem undetermined, too many generally makes it unsolvable.

> **Misconception:** "A PDE problem is just the equation; conditions are details." Wrong. uₜ = α²uₓₓ by itself admits u = 0, u = x, u = x² + 2α²t, and infinitely many others. The physics is in the conditions: what the ends are held at, what the initial profile was. Two problems with the same PDE and different BCs are different physical systems with different answers.

## Worked example 1: verifying a solution

Claim: u(x, t) = x² + 2α²t solves uₜ = α²uₓₓ. Compute: uₜ = 2α². uₓ = 2x, uₓₓ = 2. Right side: α²·2 = 2α². Equal, so yes, on any domain. But does it satisfy u(0, t) = 0 and u(L, t) = 0? At x = 0: u = 2α²t, not 0 unless t = 0. So it is a solution of the PDE but not of that boundary-value problem. Always check both. Units check: if u is temperature [K], x is [m], t is [s], then α² must have units m²/s for α²uₓₓ to have units K/s like uₜ. Indeed thermal diffusivity is measured in m²/s. This unit check will catch many algebra errors later.

## Worked example 2: classifying and counting conditions

Classify uₜₜ + 2uₜ = c²uₓₓ (a damped wave equation) and state the data needed on 0 < x < L. Highest derivatives: uₜₜ and uₓₓ, so second order, linear, homogeneous. In form c²uₓₓ − uₜₜ = 2uₜ: A = c², B = 0, C = −1, discriminant 4c² > 0, hyperbolic; the damping term 2uₜ is lower order and does not change the type. Data: two ICs u(x, 0), uₜ(x, 0), plus one BC at each end x = 0 and x = L (Dirichlet, Neumann, or Robin). Limiting behaviour: with damping, expect oscillations that decay; without the 2uₜ term they persist. That expectation is a check on any solution you later compute.

## Why type predicts behaviour

Parabolic: a sharp initial temperature spike instantly becomes smooth and nonzero everywhere (the model has infinite propagation speed; real physics corrects this at very short times). Running heat flow backwards is ill-posed: tiny measurement errors explode. Hyperbolic: disturbances travel along **characteristics**, lines x ± ct = constant, at speed c; the solution at (x, t) depends only on initial data in [x − ct, x + ct], the domain of dependence. Elliptic: the value inside is an average-like blend of boundary values; a harmonic function cannot have an interior maximum unless constant (maximum principle, Topic 6). Keep these pictures; each topic below is one row of the table made concrete.

## Exercises

1. Classify uₜ = 3uₓₓ + uₓ, and state order and linearity.
2. Classify 4uₓₓ − u_yy = 0. Compute the discriminant.
3. Classify uₓₓ + 2uₓy + u_yy = 0.
4. Is uₜ + u·uₓ = 0 linear? Homogeneous? What breaks if you try superposition?
5. Verify u = e^(−α²π²t/L²)·sin(πx/L) satisfies uₜ = α²uₓₓ and u(0, t) = u(L, t) = 0. Give u(x, 0).
6. A rod 0 < x < L has left end insulated, right end held at 100 °C, initial temperature 20 °C everywhere. Write the full problem for uₜ = α²uₓₓ.
7. A string is plucked: initial shape f(x), released from rest, ends fixed. Write ICs and BCs for uₜₜ = c²uₓₓ.
8. Units: u is displacement [m], uₜₜ = c²uₓₓ. What are the units of c? If tension is T [N] and mass per length is μ [kg/m], check c = √(T/μ).

## Solutions

1. Second order (uₓₓ), linear, homogeneous. A = 3, C = 0 in (x, t): discriminant 0, parabolic. The uₓ term is advection, lower order.
2. A = 4, B = 0, C = −1: B² − 4AC = 16 > 0, hyperbolic. It is a wave equation with speed 2 if y plays the role of t.
3. A = 1, B = 2, C = 1: 4 − 4 = 0, parabolic. Indeed (∂ₓ + ∂_y)²u = 0.
4. Nonlinear (u·uₓ), homogeneous. Sum of two solutions is generally not a solution because the cross terms u₁∂ₓu₂ + u₂∂ₓu₁ do not vanish. This is Burgers' equation without viscosity; shocks can form.
5. uₜ = −(α²π²/L²)u. uₓ = (π/L)e^(…)cos(πx/L), uₓₓ = −(π²/L²)u. So α²uₓₓ = −(α²π²/L²)u = uₜ. sin 0 = sin π = 0, so both BCs hold. u(x, 0) = sin(πx/L). This is the fundamental decaying mode of Topic 3.
6. uₜ = α²uₓₓ, 0 < x < L, t > 0; uₓ(0, t) = 0 (Neumann); u(L, t) = 100 (Dirichlet); u(x, 0) = 20. Steady state will be u ≡ 100 eventually, since no heat escapes at x = 0 and the right end feeds heat in — a limiting check.
7. uₜₜ = c²uₓₓ; u(0, t) = u(L, t) = 0; u(x, 0) = f(x); uₜ(x, 0) = 0.
8. uₜₜ is m/s², uₓₓ is m/m² = 1/m, so c² has units m²/s² and c is m/s, a speed. T/μ = (kg·m/s²)/(kg/m) = m²/s². Consistent.

## Essay prompts

1. Explain to a shopkeeper why "the temperature equation" is not a complete description of a rod, using the flame-and-ice example. What extra facts must he give you before you can predict anything?
2. Heat flow is irreversible and wave motion is reversible. Connect this to the order in t of each equation and to what happens if you replace t by −t.
3. Why does linearity make a PDE vastly easier? Give one concrete thing superposition lets you do that fails for uₜ + u·uₓ = 0.

## Summary

A PDE is a local rule for a function of several variables. Second-order linear PDEs are parabolic (heat), hyperbolic (wave), or elliptic (Laplace), and the type dictates the data needed: ICs matching the time order, BCs on the spatial boundary, of Dirichlet, Neumann, or Robin kind. Solutions must be checked against the PDE and the conditions, and units must balance.

What you can now do: classify a second-order linear PDE, write down a complete well-posed problem for a rod or string, and verify a claimed solution by substitution.

Forward link: Topic 2 derives the heat equation from energy conservation; classification returns in every later topic and in fluid mechanics and electromagnetism (graph nodes after math-partial-differential-equations).
