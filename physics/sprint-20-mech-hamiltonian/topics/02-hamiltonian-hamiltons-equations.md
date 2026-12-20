# 2. The Hamiltonian and Hamilton's Equations

A spring-mass oscillator on a bench: stretch it, release it, and position and momentum chase each other — maximum stretch when momentum is zero, maximum momentum as it crosses equilibrium. Topic 1 built H(x, p) = p²/(2m) + (1/2)k x² for this system. Now the payoff: two first-order equations, read directly off H by partial differentiation, generate the entire motion. No forces, no accelerations, no second derivatives. This topic states those equations, derives them in a few lines from Lagrange's equations, and teaches the routine: build H, differentiate, solve or analyse.

## Hamilton's equations

For a system with coordinates qᵢ, canonical momenta pᵢ, and Hamiltonian H(q, p, t) from the Legendre transform, the equations of motion are

$$q̇ᵢ = ∂H/∂pᵢ, \qquad ṗᵢ = −∂H/∂qᵢ$$

for each i = 1, …, n. That is 2n first-order equations. Memorize the sign pattern: q̇ gets plus ∂H/∂p, ṗ gets minus ∂H/∂q. The asymmetry is essential; it is what makes the flow preserve phase-space area (Topic 7) and what becomes the commutator sign in quantum mechanics (Topic 8).

Quick derivation, so the equations are not magic. Start from H = Σ pⱼ q̇ⱼ − L(q, q̇, t), treating q, p, t as independent and q̇ as a function of them through p = ∂L/∂q̇. Differentiate H with respect to pᵢ: ∂H/∂pᵢ = q̇ᵢ + Σ pⱼ ∂q̇ⱼ/∂pᵢ − Σ (∂L/∂q̇ⱼ)(∂q̇ⱼ/∂pᵢ). But ∂L/∂q̇ⱼ = pⱼ, so the sums cancel, leaving ∂H/∂pᵢ = q̇ᵢ. Differentiate with respect to qᵢ similarly: ∂H/∂qᵢ = Σ pⱼ ∂q̇ⱼ/∂qᵢ − ∂L/∂qᵢ − Σ pⱼ ∂q̇ⱼ/∂qᵢ = −∂L/∂qᵢ. Lagrange's equation says ∂L/∂qᵢ = d/dt(∂L/∂q̇ᵢ) = ṗᵢ. Hence ∂H/∂qᵢ = −ṗᵢ. Done. The cancellations are exactly why the Legendre transform was the right construction.

Also differentiate with respect to time: ∂H/∂t = −∂L/∂t. Keep this; Topic 5 uses it for energy conservation.

## Worked example: harmonic oscillator, solved

H = p²/(2m) + (1/2)k x². Equations: ẋ = p/m, ṗ = −k x. Differentiate the first: ẍ = ṗ/m = −(k/m)x, the familiar oscillator with ω = √(k/m). But the Hamiltonian form gives more: the pair (x(t), p(t)) rotates. With x(0) = A, p(0) = 0: x = A cos(ωt), p = −m ω A sin(ωt). Check by substitution: ẋ = −Aω sin(ωt) = p/m. Correct. Numbers: m = 0.50 kg, k = 200 N/m gives ω = 20 rad/s, period T = 2π/20 ≈ 0.314 s. A = 0.10 m gives p_max = m ω A = 1.0 kg·m/s, and H = p_max²/(2m) = 1.0 J = (1/2)k A². Consistent.

## Worked example: pendulum and projectile

Pendulum: H = p_θ²/(2 m a²) − m g a cos θ. Equations: θ̇ = p_θ/(m a²), ṗ_θ = −m g a sin θ. Combine: θ̈ = −(g/a) sin θ. The nonlinear equation from the Lagrangian sprint, recovered in two lines. For small θ, sin θ ≈ θ and ω = √(g/a); a = 1.5 m gives ω ≈ 2.56 rad/s, period ≈ 2.45 s.

Projectile: coordinates x (horizontal), y (vertical up), H = (pₓ² + p_y²)/(2m) + m g y. Equations: ẋ = pₓ/m, ṗₓ = 0; ẏ = p_y/m, ṗ_y = −m g. So pₓ is constant — horizontal momentum conservation is visible before solving anything, because x does not appear in H. A coordinate absent from H is called **cyclic** (or ignorable), and its momentum is automatically conserved: ṗ = −∂H/∂q = 0. This one-line test replaces a page of force analysis, and Topic 5 generalizes it.

Central force in polar coordinates (Topic 1, Exercise 2): H = p_r²/(2m) + p_θ²/(2 m r²) + V(r). θ is cyclic, so p_θ = m r² θ̇ = constant: Kepler's second law, angular momentum conservation, read off by inspection. The radial equation ṗ_r = p_θ²/(m r³) − V′(r) shows the centrifugal term explicitly. This is why Hamiltonian form is the working language of orbital mechanics and accelerator physics.

## Is H the total energy?

Often, not always. Topic 1 showed H = T + V when T is quadratic in velocities with coefficients depending only on q, and V depends only on q. That covers most bench mechanics. H ≠ E when: (a) coordinates move with time (a bead on a wire rotating at imposed rate — the constraint does work, H is conserved but is not T + V); (b) velocity-dependent potentials (electromagnetism: H still equals T + q_charge φ, actually, but p ≠ m v, so care needed); (c) L has explicit time dependence, in which case H is generally not conserved either. The safe habit: H is defined by the Legendre transform; equality with energy is a theorem with conditions, not a definition. And conservation is a separate question again: dH/dt = ∂H/∂t (proved in Topic 5), so H is conserved exactly when it has no explicit time dependence, whether or not it equals T + V.

Worked check — driven oscillator: H = p²/(2m) + (1/2)k x² − F₀ x cos(Ωt) (an imposed oscillating force). Then ẋ = p/m, ṗ = −k x + F₀ cos(Ωt), correct Newton form, and ∂H/∂t = F₀ x Ω sin(Ωt) ≠ 0, so H changes: the driver does work. Numbers: F₀ = 10 N, x = 0.05 m, Ω = 30 rad/s, at sin(Ωt) = 1: dH/dt = 15 W instantaneously. Plausible for a small shaker table.

> **Misconception:** "Hamilton's equations are just F = ma rewritten, so nothing is gained." The equations are equivalent in content for ordinary systems — they must be, same physics — but the gain is structural: first-order symmetric form, cyclic coordinates visible by inspection, a geometric flow in phase space, and the template that quantum and statistical mechanics copy. Equivalence of predictions is not equivalence of usefulness; a map and a list of GPS coordinates describe the same city.

## The routine, and failure modes

Routine for any problem: (1) choose coordinates, write L; (2) pᵢ = ∂L/∂q̇ᵢ, invert; (3) H = Σ p q̇ − L with q̇ eliminated; (4) differentiate for q̇ᵢ, ṗᵢ; (5) check: cyclic coordinates, units, limiting cases, energy. Failure modes: leaving q̇ inside H (Step 3 incomplete); sign error in ṗ; differentiating H holding q̇ fixed instead of p; forgetting that ∂H/∂qᵢ holds all p fixed. Each is caught by the oscillator test: run your method on H = p²/(2m) + (1/2)k x² and confirm ẍ = −(k/m)x before trusting it on anything harder.

A note on counting: n coordinates give 2n equations and need 2n initial conditions — q(0) and p(0) for each i, equivalent to q(0) and q̇(0). Determinism is unchanged: the state (q, p) at one instant fixes the future (for well-behaved H). Topic 3 draws this state as a point moving in phase space.

## Exercises

1. H = p²/(2m) + m g x. Write Hamilton's equations, solve for x(t) given x(0) = 0, p(0) = m v₀, and find the maximum height for v₀ = 14 m/s.
2. Rotor H = p_φ²/(2I) + (1/2)κ φ², I = 0.040 kg·m², κ = 10 N·m/rad. Find ω, period, and p_φ,max if φ_max = 0.20 rad.
3. Two uncoupled oscillators: H = p₁²/(2m) + p₂²/(2m) + (1/2)k(x₁² + x₂²). Write all four equations. Which quantities are conserved?
4. H = p²/(2m) − (1/2)k x² (inverted oscillator). Equations? Solve x(t) with x(0) = x₀, p(0) = 0, and describe the motion. k/m = 100 s⁻², x₀ = 0.01 m: x at t = 0.30 s?
5. Central force V(r) = −α/r, α > 0. Write H and all equations in polar coordinates; identify the cyclic coordinate and the conserved quantity; write the radial equation as m r̈ = (effective force) and name the terms.
6. H = (p − b x)²/(2m) + (1/2)k x², constant b (a model with shifted momentum). Find ẋ and ṗ. Is p = m ẋ? Find the equation for ẍ.
7. Pendulum m = 2.0 kg, a = 1.5 m, released from θ = 0.10 rad at rest. Using small-angle ω, estimate θ̇_max and p_θ,max, and H. Check H at release and at bottom agree.
8. H depends explicitly on time: H = p²/(2m) + (1/2)k(t) x² with k(t) slowly increasing (stiffening spring). Write the equations and compute dH/dt. Physically, who does the work?

## Solutions

1. ẋ = p/m, ṗ = −m g. p = m(v₀ − g t), x = v₀ t − (1/2)g t². Max height v₀²/(2g) = 196/19.62 ≈ 10.0 m.
2. ω = √(κ/I) = √250 ≈ 15.8 rad/s; T ≈ 0.397 s. Energy (1/2)κ φ_max² = 0.20 J = p_max²/(2I), so p_max = √(2 × 0.04 × 0.20) ≈ 0.126 kg·m²/s.
3. ẋᵢ = pᵢ/m, ṗᵢ = −k xᵢ. Each oscillator's energy Hᵢ = pᵢ²/(2m) + (1/2)k xᵢ² is separately conserved, hence total H too. No coupling, no exchange.
4. ẋ = p/m, ṗ = +k x, so ẍ = +(k/m)x. x = x₀ cosh(ωt), ω = 10 s⁻¹. At t = 0.30: cosh(3) ≈ 10.07, x ≈ 0.10 m. Exponential runaway: the equilibrium at 0 is unstable.
5. H = p_r²/(2m) + p_θ²/(2 m r²) − α/r. ṙ = p_r/m; θ̇ = p_θ/(m r²); ṗ_r = p_θ²/(m r³) − α/r²; ṗ_θ = 0. θ cyclic, p_θ = angular momentum conserved. m r̈ = p_θ²/(m r³) − α/r²: centrifugal term minus gravitational attraction.
6. ẋ = (p − b x)/m, so p = m ẋ + b x ≠ m ẋ. ṗ = b(p − b x)/m − k x = b ẋ − k x. Then m ẍ = ṗ − b ẋ = −k x. Ordinary oscillator; the shift was a coordinate artefact in momentum space. Lesson: p is not always m ẋ, yet dynamics can still be simple.
7. ω = √(9.81/1.5) ≈ 2.56 rad/s. θ̇_max ≈ ω θ_max = 0.256 rad/s. p_θ,max = m a² θ̇_max = 2 × 2.25 × 0.256 ≈ 1.15 kg·m²/s. H at release: −m g a cos(0.10) ≈ −29.43 × 0.995 ≈ −29.28 J. At bottom: p²/(2 m a²) − m g a = 1.3225/9 − 29.43 ≈ 0.147 − 29.43 ≈ −29.28 J. Agree.
8. ẋ = p/m, ṗ = −k(t) x. dH/dt = ∂H/∂t = (1/2)k̇ x². Whoever stiffens the spring — an external agent — does work (1/2)k̇ x² per unit time; if k̇ > 0 and x ≠ 0, energy flows in.

## Essay prompts

1. Derive Hamilton's equations from the Legendre transform in your own words, explaining why the cross terms cancel. Where exactly is Lagrange's equation used?
2. A cyclic coordinate gives a conserved momentum by inspection. Explain why this is the Hamiltonian face of symmetry (translation/rotation invariance), with the projectile and central-force examples.
3. "H is the energy" — state precisely when this is true, when H is conserved but not the energy, and when neither holds. Give one example of each.

## Summary

Hamilton's equations q̇ᵢ = ∂H/∂pᵢ, ṗᵢ = −∂H/∂qᵢ follow from the Legendre transform plus Lagrange's equations, with the sign asymmetry essential. Oscillator, pendulum, projectile, and central-force motions all drop out by differentiation; cyclic coordinates (absent from H) give conserved momenta immediately. H equals T + V under standard conditions and is conserved exactly when ∂H/∂t = 0; neither property is automatic.

What you can now do: build H from L, write and solve Hamilton's equations for standard systems, spot cyclic coordinates and conserved momenta, and test H-versus-energy claims instead of assuming them.

Forward link: Topic 3 plots the state (q, p) as a moving point in phase space; the same first-order form drives numerical integrators and, later, quantum evolution (mech-hamiltonian).
