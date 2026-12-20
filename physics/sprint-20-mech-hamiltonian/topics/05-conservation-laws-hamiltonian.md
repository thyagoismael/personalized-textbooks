# 5. Conservation Laws in Hamiltonian Form

A satellite in orbit keeps its energy and angular momentum for years; a pendulum in a vacuum would keep its energy forever. Conservation laws are the closest thing mechanics has to free information: quantities you can compute once, at the start, that constrain all future motion without solving equations. Hamiltonian form makes them systematic. Every conservation law in this topic is one of three tests: a coordinate absent from H, a function with {F, H} = 0, or H itself when ∂H/∂t = 0. Learn to run the tests before solving anything; in research and engineering alike, conserved quantities are also the audit trail that tells you whether a simulation or a machine is behaving.

## Test 1: cyclic coordinates

If qᵢ does not appear in H, then ṗᵢ = −∂H/∂qᵢ = 0: pᵢ is conserved. Already seen: projectile pₓ, central-force p_θ. The physical content is symmetry: H unchanged under shifts of qᵢ (translation in x, rotation in θ) implies the conjugate momentum is conserved. This is Noether's theorem in Hamiltonian dress.

Worked example — particle in a uniform gravitational field, coordinates (x, y, z), z up: H = (pₓ² + p_y² + p_z²)/(2m) + m g z. x and y cyclic: pₓ, p_y conserved. z not cyclic: ṗ_z = −m g. Three conservation statements read off by inspection, zero equations solved.

Worked example — free rigid body aside, consider a particle constrained to a cylinder, coordinates (θ, z), radius fixed R: H = p_θ²/(2 m R²) + p_z²/(2m) + V(z). θ cyclic: p_θ = m R² θ̇ conserved. If also V = 0, p_z conserved and motion is a helix at constant rates. Numbers: m = 0.20 kg, R = 0.50 m, θ̇ = 4.0 rad/s gives p_θ = 0.20 × 0.25 × 4.0 = 0.20 kg·m²/s, constant even if V(z) accelerates the particle vertically.

Choice of coordinates decides which symmetries are visible. Central force in Cartesian coordinates hides angular momentum conservation inside algebra; in polar coordinates θ is cyclic and it is obvious. Skilled mechanics is largely choosing coordinates that expose symmetries. When a problem resists you, ask: what is this system symmetric under, and which coordinates make that a cyclic coordinate?

## Test 2: {F, H} = 0

For F(q, p) without explicit time dependence, dF/dt = {F, H}. So F is conserved if and only if {F, H} = 0. This test works in any coordinates and finds conserved quantities that are not single momenta: energy itself ({H, H} = 0), angular momentum components in Cartesian coordinates, and exotic cases like the Laplace–Runge–Lenz vector for Kepler orbits (conserved only for 1/r potential; it is why Kepler ellipses do not precess).

Worked example — L_z for central force was computed in Topic 4: {L_z, H} = −(x ∂V/∂y − y ∂V/∂x) = 0 when V = V(r). Now break the symmetry: V = (1/2)(kₓ x² + k_y y²) with kₓ ≠ k_y (anisotropic oscillator, like a mass on springs of different stiffness). {L_z, H} = −(x k_y y − y kₓ x) = (kₓ − k_y) x y ≠ 0. Angular momentum is not conserved; the torque (kₓ − k_y)xy is exactly dL_z/dt. Numbers: kₓ = 300, k_y = 100 N/m, x = 0.10 m, y = 0.05 m: dL_z/dt = 200 × 0.005 = 1.0 N·m. The bracket quantifies non-conservation, not only conservation.

Also note: if F and G are both conserved, so is {F, G} (Poisson's theorem, from Jacobi identity). Angular momentum components: {Lₓ, L_y} = L_z, so conservation of Lₓ and L_y forces L_z. Conserved quantities form an algebra; new ones can be manufactured from old.

## Test 3: energy and explicit time dependence

dH/dt = ∂H/∂t. If H has no explicit t, H is conserved. Combined with Topic 2's conditions (T quadratic in velocities, V(q) only), H = E and mechanical energy is conserved. If H depends explicitly on t — driven oscillator, stiffening spring, moving constraint — H changes at rate ∂H/∂t, which is the power injected by whatever external agent the time dependence represents. Worked check from Topic 2: H = p²/(2m) + (1/2)k x² − F₀ x cos(Ωt), ∂H/∂t = F₀ x Ω sin(Ωt). At F₀ = 10 N, x = 0.05 m, Ω = 30 rad/s, sin = 1: 15 W in. Sign flips half a cycle later if x were fixed; in reality x responds, and net energy transfer over a cycle is resonance physics (wave-damped-driven).

Distinguish three statements that are often merged: (i) H is conserved (∂H/∂t = 0); (ii) H equals T + V (conditions on L); (iii) mechanical energy E = T + V is conserved. For standard autonomous systems all three hold. Bead on a uniformly rotating wire: H conserved, H ≠ E, E not conserved (motor maintaining rotation does work). Driven oscillator: none of the three in general. State which you mean.

## Using conservation laws to solve motion

Conservation reduces dimension. Central force: p_θ = L constant lets you write radial motion as 1D problem with effective potential V_eff(r) = L²/(2 m r²) + V(r), and E = p_r²/(2m) + V_eff(r). Turning points where E = V_eff; circular orbit at minimum of V_eff. This was the gravitation sprint's machinery; now you see its Hamiltonian root: cyclic coordinate plus energy.

Worked example — oscillator turning points from E alone: m = 0.5, k = 200, E = 1.0 J: x_max = √(2E/k) = 0.10 m, p_max = √(2mE) = 1.0 kg·m/s, without solving x(t). For many engineering questions — clearance, peak force k x_max = 20 N, peak speed p_max/m = 2.0 m/s — conservation plus algebra is the whole answer, and the time dependence is irrelevant detail.

Integrability remark, for orientation: a system with n degrees of freedom is called integrable if it has n independent conserved quantities in involution (pairwise brackets zero). Then motion is quasi-periodic on tori (Topic 3, Exercise 8) and solvable by action-angle variables (Topic 6). Oscillator, Kepler, pendulum are integrable; most real systems are not, and the failure mode is chaos (mech-chaos). Counting conserved quantities is therefore a strategic assessment: how much of this system's behaviour is locked down by symmetry, and how much must be simulated?

> **Misconception:** "Conservation of energy means H is always constant, and if a simulation's energy drifts the physics is wrong." H is constant only if ∂H/∂t = 0; driven systems legitimately gain and lose H. And in simulation, energy drift usually indicts the numerical integrator, not the physics: non-symplectic integrators (plain Euler, even Runge–Kutta over long times) drift in energy, while symplectic integrators (Topic 7, Appendix) keep a nearby H nearly exact for very long runs. Conservation laws are diagnostics for both nature and numerics — but only after you check which conservation statement actually applies.

## Symmetry summary table

| Symmetry of H | Conserved quantity | Test |
|---|---|---|
| No explicit t | H (energy, usually) | ∂H/∂t = 0 |
| Translation in x (x cyclic) | pₓ | ∂H/∂x = 0 |
| Rotation about z (θ cyclic in polar) | L_z = p_θ | {L_z, H} = 0 |
| General F with {F, H} = 0 | F | bracket test |

Read the table both ways: symmetry gives conservation, and a conserved F generates a symmetry of H (Topic 4). That two-way street is the Hamiltonian Noether theorem.

## Exercises

1. H = (pₓ² + p_y²)/(2m) + (1/2)k y² (particle free in x, oscillator in y). List cyclic coordinates, conserved quantities, and solve x(t), y(t) qualitatively. Is L_z conserved? Compute {L_z, H} to decide.
2. Pendulum H = p_θ²/(2 m a²) − m g a cos θ. Which tests apply? Is p_θ conserved? Is H? Justify each in one line.
3. H = p²/(2m) + V(x) with V(x) = V₀ cos(2πx/a) (periodic potential, crystal-like). Fixed points, conserved quantities, motion types by E relative to V₀. Sketch V and describe portrait.
4. Central force, m = 1.0 kg, L = p_θ = 2.0 kg·m²/s, V(r) = −10/r (SI units). Write V_eff(r), find circular orbit radius and E there. (Minimize V_eff.)
5. Anisotropic oscillator kₓ = 300, k_y = 100 N/m, m = 1.0 kg. Energies Eₓ, E_y separately conserved? L_z? Compute dL_z/dt at x = 0.10, y = 0.05 m and compare with torque reasoning.
6. H = p²/(2m) + (1/2)k x² − F₀ x cos(Ωt). Compute dH/dt; at an instant x = −0.02 m, F₀ = 5 N, Ω = 40 rad/s, sin(Ωt) = −1: value and meaning (energy in or out?).
7. Show that if F, G conserved (no explicit t) then {F, G} conserved, using Jacobi with K = H. Then apply to Lₓ, L_y given {Lₓ, L_y} = L_z.
8. A system has H = p₁²/(2m) + p₂²/(2m) + (1/2)k(x₁ − x₂)² (two masses, spring between them, no wall). Find a cyclic coordinate by change of variables suggestion: which combination is cyclic, what is conserved, and what oscillates?

## Solutions

1. x cyclic: pₓ conserved, x drifts uniformly. y oscillates harmonically. H conserved. {L_z, H} = −(x ∂V/∂y − y ∂V/∂x) = −x k y ≠ 0: L_z not conserved. (Torque from spring force −k y in y-direction, lever arm x.)
2. θ appears in H (cos θ): p_θ not conserved. No explicit t: H conserved. Tests 1 fails, 3 passes.
3. V′ = −V₀(2π/a) sin(2πx/a): fixed points at x = n a/2, p = 0; minima (centres) at x = n a if V₀ < 0... take V₀ > 0: minima V = −V₀ at x = a/2 + n a, maxima +V₀ at x = n a (saddles). H conserved; p not. E < V₀: trapped oscillation in one well. E > V₀: running motion over barriers, speed modulated periodically. E = V₀: separatrix. Portrait: repeating cells, like pendulum unrolled.
4. V_eff = L²/(2 m r²) − 10/r = 2/r² − 10/r. dV_eff/dr = −4/r³ + 10/r² = 0 gives r = 0.40 m. E = V_eff(0.4) = 2/0.16 − 25 = 12.5 − 25 = −12.5 J. Check: circular orbit condition m v²/r = 10/r² with L = m v r = 2: v = 2/(0.4) = 5 m/s, centripetal m v²/r = 25/0.4 = 62.5; force 10/0.16 = 62.5. Agree.
5. Eₓ = pₓ²/(2m) + (1/2)kₓ x² and E_y separately conserved (uncoupled). L_z not: dL_z/dt = (kₓ − k_y) x y = 200 × 0.005 = 1.0 N·m. Torque: F_y = −k_y y = −5 N, torque z-component x F_y − y Fₓ = 0.1 × (−5) − 0.05 × (−30) = −0.5 + 1.5 = 1.0 N·m. Agree.
6. dH/dt = F₀ x Ω sin(Ωt) = 5 × (−0.02) × 40 × (−1) = 4.0 W. Positive: energy flowing in at that instant.
7. d{F, G}/dt = {{F, G}, H}. Jacobi: {F, {G, H}} + {G, {H, F}} + {H, {F, G}} = 0. First two vanish (F, G conserved), so {H, {F, G}} = 0, hence {{F, G}, H} = 0: {F, G} conserved. With F = Lₓ, G = L_y: L_z conserved whenever Lₓ, L_y are.
8. H depends on x₁, x₂ only through (x₁ − x₂): translation x₁ → x₁ + c, x₂ → x₂ + c is a symmetry. Centre-of-mass coordinate X = (x₁ + x₂)/2 is cyclic; total momentum P = p₁ + p₂ conserved. Relative coordinate r = x₁ − x₂ oscillates with reduced mass μ = m/2, ω = √(k/μ) = √(2k/m).

## Essay prompts

1. "Choose coordinates that expose symmetries." Defend with central force (Cartesian vs polar) and the two-mass spring. What do you do when no coordinates expose all symmetries at once?
2. Distinguish H conserved, H = T + V, and E conserved, with one system for each combination you can realize. Why does merging them cause real errors?
3. Conservation laws as audit: a simulation of an autonomous oscillator slowly gains energy. What do you conclude, what do you check first, and what integrator property fixes it? (Preview Topic 7.)

## Summary

Three tests find conservation laws in Hamiltonian form: cyclic coordinate qᵢ (absent from H) gives conserved pᵢ; {F, H} = 0 gives conserved F; ∂H/∂t = 0 gives conserved H. Symmetries and conserved quantities generate each other. Conservation reduces problems (effective potentials, turning points, peak loads) and audits simulations. H-conservation, H = T + V, and E-conservation are distinct statements with distinct conditions.

What you can now do: run all three tests on a given H, compute dF/dt for non-conserved F, build effective potentials from cyclic momenta, and state precisely which energy statement holds for a system.

Forward link: Topic 6 changes variables while preserving Hamiltonian structure, manufacturing cyclic coordinates; conservation counting returns in integrability and chaos (mech-chaos).
