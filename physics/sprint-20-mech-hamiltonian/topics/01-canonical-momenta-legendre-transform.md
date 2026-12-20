# 1. Canonical Momenta and the Legendre Transform

Push a loaded cart and what resists you is not only its mass: it is mass times how fast its position changes. For a pendulum the natural coordinate is an angle, and the quantity that plays the role of momentum is not mass times angle-rate but moment of inertia times angle-rate. Hamiltonian mechanics starts by making that observation systematic. From the Lagrangian of the previous sprint we extract, for each coordinate, a **canonical momentum**, then trade velocities for momenta as the independent variables. That trade, the Legendre transform, is the whole doorway into this sprint. Everything later — phase space, Poisson brackets, conservation laws, quantum mechanics — is built on the pair (coordinate, canonical momentum).

## Canonical momentum: definition

Recall the Lagrangian setup: generalized coordinates q₁, …, qₙ describe the configuration, their time derivatives q̇ᵢ (read "q-dot") are generalized velocities, and L(q, q̇, t) = T − V in the standard cases. The **canonical momentum** (also called conjugate momentum) belonging to qᵢ is defined by

$$pᵢ = ∂L/∂q̇ᵢ$$

That is the entire definition. It is a partial derivative: hold all coordinates, the other velocities, and time fixed; ask how L changes when q̇ᵢ changes. For a free particle in Cartesian coordinates, L = (1/2)m(ẋ² + ẏ² + ż²) − V(x, y, z), so pₓ = m ẋ, the familiar momentum. The definition earns its keep when coordinates are not Cartesian or the kinetic energy is not the simple form.

Worked check — pendulum. A bob of mass m on a rigid rod of length a, angle θ from vertical. Its speed is aθ̇, so T = (1/2)m a² θ̇² and, taking V = −m g a cos θ, L = (1/2)m a² θ̇² + m g a cos θ. Then

$$p_θ = ∂L/∂θ̇ = m a² θ̇$$

Units: kg·m²/s, the units of angular momentum — indeed p_θ is the bob's angular momentum about the pivot. The coordinate is an angle (dimensionless, in radians), so its momentum cannot have units kg·m/s. General rule: [pᵢ] × [qᵢ] always has units of action, kg·m²/s = J·s. Check this whenever you compute a canonical momentum; it catches most errors instantly.

Worked check — bead on a rotating wire, or any system where T contains a term linear in a velocity, gives p ≠ (mass)(velocity). The sharpest standard case is a charged particle in an electromagnetic field, where L contains a term q_charge **A**·**v** and the canonical momentum is m**v** + q_charge **A**, not m**v**. We will not need that case in calculations here, but remember it exists: canonical momentum is defined by the derivative, not by intuition about mass times velocity.

## Why trade velocities for momenta?

Lagrange's equations are n second-order equations for q(t). Hamiltonian mechanics rewrites them as 2n first-order equations for q(t) and p(t) together. First-order systems have a geometric picture — a point moving in a 2n-dimensional space, Topic 3 — and that picture is where conservation laws, stability, statistical mechanics, and quantum mechanics become transparent. The price is doubling the variables; the gain is structure. In engineering terms this is a change of state description: instead of position and velocity of a machine, you track position and momentum, and the equations become symmetric in the two.

## The Legendre transform: the idea

Forget mechanics for a moment. Suppose a function f(v) — think of (1/2)m v². There are two ways to describe its graph. The usual way: give v, get f. The Legendre way: give the slope s = f′(v), and record the intercept-like quantity g = s·v − f(v). If f is convex (curving upward, f″ > 0), each slope occurs at exactly one v, so slope is a valid label, and no information is lost: applying the same construction to g returns f. The transform is its own inverse.

Concrete picture: the tangent line to the graph at v has slope s and crosses the vertical axis at f(v) − s·v = −g. So g is minus that intercept. Describing a convex curve by its tangent lines (slope, intercept) instead of its points (v, f) is the Legendre transform. Thermodynamics uses the same move to pass between internal energy and free energies; mechanics uses it to pass between L and H.

For f(v) = (1/2)m v²: slope s = m v, and g = s v − f = m v² − (1/2)m v² = (1/2)m v² = s²/(2m). Note g, written as a function of s, is s²/(2m) — the kinetic energy in momentum language. That is not a coincidence; it is the Hamiltonian of a free particle, as Topic 2 shows.

Conditions matter. The transform needs the map v → s = f′(v) to be invertible. For mechanical Lagrangians this is the requirement that the matrix ∂²L/∂q̇ᵢ∂q̇ⱼ (the mass matrix, roughly) be non-singular. For ordinary particles and rigid bodies it is. Systems where it fails — some field theories, gauge theories — need extra machinery beyond this sprint. When you do a Legendre transform by hand, the invertibility check is: can you solve p = ∂L/∂q̇ for q̇ as a function of p? If yes, proceed.

## The mechanical Legendre transform, step by step

Given L(q, q̇, t), the recipe is mechanical:

- Step 1: compute pᵢ = ∂L/∂q̇ᵢ for each i.
- Step 2: solve those equations for q̇ᵢ as functions of (q, p, t).
- Step 3: form H = Σᵢ pᵢ q̇ᵢ − L, and substitute the q̇(p) from Step 2 everywhere, so H is a function of (q, p, t) only. This H is the **Hamiltonian**, defined fully in Topic 2.

The substitution in Step 3 is where beginners fail: H must not contain any q̇. If a q̇ survives, you have not finished the transform and partial derivatives of H later will be wrong, because they are taken holding p fixed, not q̇.

Worked example — harmonic oscillator. L = (1/2)m ẋ² − (1/2)k x². Step 1: p = m ẋ. Step 2: ẋ = p/m. Step 3: H = p(p/m) − [(1/2)m(p/m)² − (1/2)k x²] = p²/m − p²/(2m) + (1/2)k x², so

$$H(x, p) = p²/(2m) + (1/2)k x²$$

Kinetic plus potential, in momentum language. Worked check with numbers: m = 0.50 kg, k = 200 N/m, x = 0.10 m, ẋ = 1.2 m/s. Then p = 0.60 kg·m/s, H = 0.36/1.0 + 100 × 0.01 = 0.36 + 1.00 = 1.36 J. Direct energy: (1/2)(0.5)(1.44) + (1/2)(200)(0.01) = 0.36 + 1.00 = 1.36 J. Agreement here is expected; Topic 2 examines when H equals total energy and when it does not.

Worked example — pendulum again. p_θ = m a² θ̇, so θ̇ = p_θ/(m a²), and H = p_θ²/(2 m a²) − m g a cos θ. With m = 2.0 kg, a = 1.5 m, θ̇ = 0.80 rad/s: p_θ = 2.0 × 2.25 × 0.80 = 3.6 kg·m²/s. Kinetic part: p²/(2 m a²) = 12.96/(9.0) = 1.44 J, matching (1/2)m a² θ̇² = 0.5 × 2.0 × 2.25 × 0.64 = 1.44 J.

> **Misconception:** "Canonical momentum is just mass times velocity with a fancy name, and the Legendre transform is just substituting p = m v." Both fail as soon as coordinates are angles, or T couples velocities, or velocity-dependent potentials appear. p_θ = m a² θ̇ is angular momentum, not m times anything linear; and the transform is defined by slope-and-intercept, H = Σ p q̇ − L, which for coupled systems gives cross terms that naive substitution misses. Always start from pᵢ = ∂L/∂q̇ᵢ.

## Coupled velocities: a warning example

Two masses with T = (1/2)m(q̇₁² + q̇₂²) + c q̇₁ q̇₂ (a coupling constant c, as in linked machinery). Then p₁ = m q̇₁ + c q̇₂ and p₂ = c q̇₁ + m q̇₂. Neither momentum belongs to one velocity alone. Inverting: q̇₁ = (m p₁ − c p₂)/(m² − c²), and H = (m(p₁² + p₂²) − 2c p₁ p₂)/(2(m² − c²)) + V. The pattern to remember: p is a linear map of q̇ (the mass matrix), H's kinetic part uses the inverse matrix, and invertibility is m² ≠ c². You will meet this again with rigid bodies and coupled oscillators.

## Exercises

1. L = (1/2)m ẋ² − m g x (vertical coordinate x upward). Find p, ẋ(p), and H(x, p). Evaluate H for m = 3.0 kg, x = 2.0 m, ẋ = −4.0 m/s.
2. A particle in plane polar coordinates: L = (1/2)m(ṙ² + r²θ̇²) − V(r). Find p_r and p_θ, their units, and H(r, θ, p_r, p_θ).
3. Pendulum: m = 0.80 kg, a = 0.60 m, θ̇ = 2.5 rad/s. Compute p_θ and the kinetic part of H two ways.
4. Legendre-transform f(v) = (1/2)m v² + b v (constant b). Find s(v), v(s), and g(s) = s v − f. What mechanical system has a linear velocity term like this?
5. L = (1/2)m ẋ² + (1/2)k x² (note the plus sign; an inverted potential). Find p and H. Is H bounded below?
6. For the coupled system in the text with m = 2.0 kg, c = 0.50 kg, q̇₁ = 3.0, q̇₂ = −1.0 (units m/s): compute p₁, p₂, then recover q̇₁, q̇₂ from the inverse formulas as a check.
7. A rotor: L = (1/2)I φ̇² − (1/2)κ φ², I = 0.040 kg·m², κ = 10 N·m/rad. Find p_φ and H; evaluate H at φ = 0.20 rad, φ̇ = 5.0 rad/s.
8. Show that if L = T − V with T = (1/2)Σ aᵢⱼ(q) q̇ᵢ q̇ⱼ (quadratic in velocities, coefficients depending on q only), then Σ pᵢ q̇ᵢ = 2T, and hence H = T + V. Where does the argument break if T has a term linear in q̇?

## Solutions

1. p = m ẋ; ẋ = p/m; H = p²/(2m) + m g x. p = −12 kg·m/s; H = 144/6 + 3 × 9.81 × 2 = 24 + 58.9 ≈ 82.9 J.
2. p_r = m ṙ (kg·m/s); p_θ = m r² θ̇ (kg·m²/s, angular momentum). H = p_r²/(2m) + p_θ²/(2 m r²) + V(r). Note θ itself does not appear.
3. p_θ = 0.80 × 0.36 × 2.5 = 0.72 kg·m²/s. Kinetic: p²/(2 m a²) = 0.5184/(0.576) = 0.90 J; directly (1/2)(0.80)(0.36)(6.25) = 0.90 J.
4. s = m v + b, v = (s − b)/m. g = s v − (1/2)m v² − b v = (s − b)²/(2m). A charged particle in a magnetic field, or a bead on a rotating wire, produces linear velocity terms; canonical momentum is shifted by b.
5. p = m ẋ; H = p²/(2m) − (1/2)k x². Not bounded below: at fixed p, H → −∞ as |x| grows. The Legendre step is fine; the dynamics is unstable, which is a different statement.
6. p₁ = 2(3) + 0.5(−1) = 5.5; p₂ = 0.5(3) + 2(−1) = −0.5 (kg·m/s). Denominator m² − c² = 3.75. q̇₁ = (2 × 5.5 − 0.5 × (−0.5))/3.75 = 11.25/3.75 = 3.0. q̇₂ = (2 × (−0.5) − 0.5 × 5.5)/3.75 = −3.75/3.75 = −1.0. Recovered.
7. p_φ = I φ̇ = 0.20 kg·m²/s. H = p_φ²/(2I) + (1/2)κ φ² = 0.04/0.08 + 5 × 0.04 = 0.50 + 0.20 = 0.70 J.
8. pᵢ = Σⱼ aᵢⱼ q̇ⱼ (with a symmetric), so Σᵢ pᵢ q̇ᵢ = Σᵢⱼ aᵢⱼ q̇ᵢ q̇ⱼ = 2T. Then H = 2T − (T − V) = T + V. With a linear term Σ bᵢ q̇ᵢ in T, Σ pᵢ q̇ᵢ = 2T_quad + T_linear, and H = T_quad − T_linear... precisely H = (T_quad + V) with the linear part cancelling differently; H ≠ T + V in general.

## Essay prompts

1. Explain to a mechanic why the pendulum's momentum p_θ has different units from a cart's momentum, and why that is forced by the choice of coordinate, not by new physics.
2. The Legendre transform describes a curve by tangent lines instead of points. Why does convexity matter, and what goes wrong — mechanically — if p = ∂L/∂q̇ cannot be solved for q̇?
3. "Trading velocities for momenta is just relabelling." Attack or defend, using the coupled-velocity example and the first-order versus second-order structure.

## Summary

Canonical momentum pᵢ = ∂L/∂q̇ᵢ generalizes mass-times-velocity to any coordinates: for angles it is angular momentum, and [p][q] always has units of action. The Legendre transform H = Σ pᵢ q̇ᵢ − L, with q̇ eliminated in favour of p, trades velocity-description for momentum-description without losing information, provided p(q̇) is invertible. For standard T quadratic in velocities, H = T + V written in (q, p).

What you can now do: compute canonical momenta for Cartesian, polar, pendulum, and rotor systems; carry out the three-step Legendre transform; check units and invertibility; spot where p ≠ m v.

Forward link: Topic 2 derives Hamilton's equations from H; the (q, p) pair becomes the state, used later in mech-rigid-body, statistical mechanics, and quantum mechanics (mech-hamiltonian).
