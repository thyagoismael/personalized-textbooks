# 7. Cyclic Coordinates and Conserved Momenta

A planet orbits; nobody pushes it tangentially, so angular momentum stays constant and Kepler's second law follows. In Lagrangian language that conservation is visible before solving anything: L does not contain θ, only θ'. Such coordinates are called cyclic, and their conjugate momenta are conserved. This is the first payoff of the formalism beyond bookkeeping — symmetry in L (here, rotation invariance) becomes a constant of motion, reducing problem size. Topic 8 generalises; this topic makes cyclic coordinates a working tool: spot them, write conserved p, use it to eliminate variables and build effective potentials.

## Definition and theorem

Coordinate q_i is **cyclic** (also called ignorable) if L does not depend explicitly on q_i: ∂L/∂q_i = 0. L may depend on q_i' and on other coordinates. Euler–Lagrange for q_i then reads d/dt(∂L/∂q_i') = 0, so

$$p_i = \partial L / \partial q_i' = \text{constant}$$

That is all. No extra assumption. Caveats: if generalised force Q_i acts on that coordinate (friction torque, motor), then dp_i/dt = Q_i, not conserved. If L depends on t explicitly but still not on q_i, p_i remains conserved — check: equation d/dt(p_i) = ∂L/∂q_i = 0 regardless of t dependence elsewhere. Nice and occasionally useful.

Cyclicity depends on coordinate choice. Free particle in Cartesian: x, y, z all cyclic, p = m v vector conserved. Same particle in polar: θ cyclic (L = (1/2)m(r'² + r²θ'²)), r not cyclic. Choosing coordinates aligned with symmetry exposes conservation; poor coordinates hide it. Skill: look at system symmetry first — translation invariance suggests Cartesian component cyclic; rotation invariance suggests angle cyclic — then choose q accordingly.

## Worked example 1: central force and Kepler second law

L = (1/2)m(r'² + r²θ'²) − V(r). θ cyclic: p_θ = m r²θ' = constant = call it J (angular momentum magnitude). Areal velocity: area swept per time dA/dt = (1/2)r²θ' = J/(2m), constant. Kepler second law, three lines. Numbers: Earth orbit approximated circular r = 1.496×10¹¹ m, θ' = 2π/year ≈ 1.99×10⁻⁷ rad/s, m = 5.97×10²⁴ kg: J = m r²θ' ≈ 5.97×10²⁴ × 2.238×10²² × 1.99×10⁻⁷ ≈ 2.66×10⁴⁰ kg·m²/s. Elliptical orbit: r smaller at perihelion, θ' larger, product r²θ' fixed.

Use conservation to reduce radial motion to one dimension. Energy E = (1/2)m(r'² + r²θ'²) + V(r). Replace θ' = J/(m r²): tangential kinetic (1/2)m r²θ'² = J²/(2m r²). So

$$E = (1/2)m r'^2 + V_{eff}(r), \qquad V_{eff}(r) = V(r) + J^2/(2m r^2)$$

Radial motion like particle in effective potential V_eff, extra term called centrifugal barrier: as r → 0, J²/(2m r²) → +infinity (if J ≠ 0), preventing fall to centre. Circular orbit at minimum of V_eff; stability from curvature. For gravity V = −μ m/r (μ = G M): V_eff minimum where dV_eff/dr = μ m/r² − J²/(m r³) = 0, r_circ = J²/(μ m²). This is orbit theory from gravitation sprint, rederived in Lagrangian form; later node mech-central-forces goes further.

## Worked example 2: wedge horizontal momentum

Wedge L (Topic 2) does not contain X, only X', s, s'. X cyclic: p_X = (M+m)X' + m s' cosα = constant. Physical reading: total horizontal momentum. Wedge momentum M X' plus block horizontal momentum m(X' + s' cosα) sums to p_X. If released from rest, p_X = 0, so X' = −m s' cosα/(M+m): wedge recoils as block slides. Numbers M = m = 1, α = 30°, s' = 2 m/s: X' = −2 × 0.866/2 ≈ −0.866 m/s. Centre of mass horizontal position fixed — same statement in other language. Using p_X = 0 plus energy E = T + V eliminates X' and gives s' as function of s without solving coupled ODEs; accelerations in Topic 5 came from differentiating. Conservation laws are integration shortcuts: each cyclic coordinate removes one second-order ODE, replacing it with algebraic relation.

## Worked example 3: bead on rotating hoop — not cyclic, and why

Hoop L (Topic 5): L = (1/2)mR²θ'² + (1/2)mΩ²R²sin²θ + m g R cosθ. θ appears explicitly: not cyclic, p_θ = mR²θ' not conserved; gravity and rotation geometry exert generalised torque. Rotation angle of hoop itself, call φ, is not a free coordinate — imposed φ = Ωt by motor. If hoop were free to rotate with moment of inertia I_hoop and no motor, φ would be coordinate, L would contain φ' but not φ (rotation symmetry about vertical axis), and total angular momentum about vertical, I_hoop φ' + mR²sin²θ φ', would be conserved. Imposing Ω breaks that: motor supplies torque and work to hold rate. Lesson: conservation holds for free symmetry directions, not driven ones. Check what is imposed versus free before claiming conserved momentum.

Similarly pendulum θ not cyclic (gravity picks vertical), Atwood q not cyclic (gravity picks direction, ∂L/∂q = (m₁−m₂)g constant, p grows linearly — momentum change equals impulse). Free particle, central-force θ, wedge X: cyclic. Pattern recognition drill is exercises below.

## Energy as companion conservation

If L has no explicit t dependence (scleronomic, conservative), energy E = T + V conserved; more precisely conserved quantity is h = Σ q_i' p_i − L, which equals T + V when T is quadratic homogeneous in q' (scleronomic case). Rotating hoop: L no explicit t (Ω constant parameter) so h conserved, but h ≠ E because T contains rheonomic terms; h was Jacobi integral in Topic 5. Topic 8 derives both from symmetries (time translation → energy/h; coordinate translation/rotation → momentum). For problem solving: list conserved quantities first (cyclic p's, E or h), count remaining unknowns, then decide if ODE solving still needed. Many exam-style questions (speed at a point, equilibrium, turning points) are pure conservation algebra.

> **Misconception:** "Cyclic means coordinate does not move, or q' is constant." Neither. θ for planet moves plenty; θ' varies as r changes; conserved object is p_θ = m r²θ'. Likewise wedge X moves, X' varies, p_X constant. Conservation attaches to conjugate momentum, which includes geometry factors — same warning as Topic 4, now with payoff.

## Exercises

1. Identify cyclic coordinates: (a) free particle polar; (b) projectile Cartesian with gravity; (c) pendulum; (d) mass on spring q extension; (e) two masses with spring between them on frictionless line, coordinates x₁, x₂ (V depends x₂−x₁). For (e), find conserved momentum and change variables to centre-of-mass X and separation.
2. Central force, m = 2 kg, J = p_θ = 12 kg·m²/s. At r = 3 m find θ' and tangential speed. At r = 1.5 m find θ', tangential speed. Check areal velocity both.
3. Gravity V = −μ m/r, μ = 3.984×10¹⁴ m³/s² (Earth), satellite m = 1000 kg, circular orbit r = 7.0×10⁶ m. Find J, θ', speed, period via cyclic/energy relations or known formulas; verify V_eff minimum condition.
4. Wedge M = 2 kg, m = 1 kg, α = 45°, released from rest, block slides s = 1 m down slope. Use p_X = 0 and energy to find s' and X' at that point. (T in terms of s' after eliminating X'.)
5. Bead on rotating hoop, free-hoop variant: hoop moment of inertia I about vertical diameter, coordinates θ, φ. Write L, identify cyclic coordinate, conserved p. What changes if motor imposes φ' = Ω?
6. L = (1/2)m(x'² + y'²) − (1/2)k y² (particle free in x, harmonic in y). Cyclic? Conserved p? Equations and motion description.
7. Atwood: show p_q = (m₁+m₂)q' obeys dp_q/dt = (m₁−m₂)g. Integrate from rest: p_q(t), q'(t). Why is q not cyclic despite L linear in q?
8. Spherical pendulum (mass on rod length a, free in 3D, angles θ from vertical, φ azimuth): given T = (1/2)m a²(θ'² + sin²θ φ'²), V = −m g a cosθ. Write L, cyclic coordinate, conserved p_φ, effective potential for θ. Equilibria/conical motion condition sketch.

## Solutions

1. (a) θ cyclic, r not. (b) x cyclic (p_x = m x' constant), y not. (c) None. (d) None (V depends q). (e) Neither x₁ nor x₂ alone cyclic, but L depends only on difference: translation symmetry. p_total = m₁x₁' + m₂x₂' conserved. With X = (m₁x₁+m₂x₂)/(m₁+m₂), separation r = x₂−x₁: X cyclic, r oscillator-like.
2. θ' = J/(m r²) = 12/(2×9) ≈ 0.667 rad/s; tangential speed rθ' = 2.0 m/s. At r = 1.5: θ' = 12/(2×2.25) ≈ 2.67 rad/s; speed = 4.0 m/s. Areal velocity (1/2)r²θ' = 3.0 m²/s both cases.
3. Circular speed v = √(μ/r) = √(3.984×10¹⁴/7.0×10⁶) = √(5.691×10⁷) ≈ 7544 m/s. θ' = v/r ≈ 1.078×10⁻³ rad/s. Period 2π/θ' ≈ 5828 s ≈ 97 min. J = m r v = 1000 × 7.0×10⁶ × 7544 ≈ 5.28×10¹³ kg·m²/s. V_eff minimum: r = J²/(μ m²) = (2.79×10²⁷)/(3.984×10¹⁴ × 10⁶) ≈ 7.0×10⁶ m. Checks.
4. p_X = 0: (M+m)X' + m s'cosα = 0 → 2X' + 0.707 s' = 0, X' = −0.354 s'. T = (1/2)(2)X'² + (1)s'X'cosα + (1/2)(1)s'² = 0.125 s'² − 0.250 s'² + 0.5 s'² = 0.375 s'². Energy: T = m g s sinα = 1 × 9.81 × 1 × 0.707 ≈ 6.94 J. s'² = 6.94/0.375 ≈ 18.5, s' ≈ 4.30 m/s. X' ≈ −1.52 m/s. Check fixed-wedge limit would give s' = √(2 g s sinα) ≈ 3.72 m/s; movable wedge, block falls faster along slope, consistent Topic 5.
5. L = (1/2)mR²θ'² + (1/2)(I + mR²sin²θ)φ'² + m g R cosθ. φ cyclic: p_φ = (I + mR²sin²θ)φ' constant, total vertical angular momentum. Motor imposing φ' = Ω destroys conservation; motor torque adjusts p_φ, does work.
6. x cyclic, p_x = m x' constant. Equations x'' = 0, m y'' + k y = 0: uniform drift plus oscillation, wavy path.
7. p_q = (m₁+m₂)q', dp_q/dt = (m₁+m₂)q'' = (m₁−m₂)g using Atwood acceleration. From rest p_q = (m₁−m₂)g t, q' = [(m₁−m₂)/(m₁+m₂)]g t. q not cyclic because ∂L/∂q = (m₁−m₂)g ≠ 0; linear dependence still dependence.
8. L = (1/2)m a²θ'² + (1/2)m a²sin²θ φ'² + m g a cosθ. φ cyclic: p_φ = m a²sin²θ φ' = J_z constant. Effective potential V_eff(θ) = J_z²/(2m a²sin²θ) − m g a cosθ. Conical motion θ = constant ≠ 0 at V_eff extremum: balance gives cosθ = g/(a φ'²) form; requires φ'² ≥ g/a. Same bifurcation family as rotating hoop.

## Essay prompts

1. "Conservation laws are just symmetries in disguise." Explain using cyclic coordinates, coordinate choice, and one case where symmetry is broken by driving or gravity. What does coordinate choice have to do with physical symmetry?
2. Effective potentials turn 2D motion into 1D graph reading. Explain centrifugal barrier, circular orbit as minimum, turning points, and limits of method (what information about θ(t) is temporarily set aside, how recovered?).
3. A student claims wedge X' must be constant because "nothing pushes wedge horizontally". Correct them with p_X, block horizontal momentum, and numbers. Where does horizontal push on wedge come from?

## Summary

Cyclic coordinate q_i (∂L/∂q_i = 0) gives conserved conjugate momentum p_i = ∂L/∂q_i'. Examples: central-force angular momentum and Kepler second law, wedge horizontal momentum, free directions. Use conservation plus energy/effective potential to reduce dimensionality before solving ODEs. Driven coordinates break conservation.

What you can now do: spot cyclic coordinates from symmetry, write conserved momenta with geometry factors, build effective potentials, and solve speed/equilibrium questions by conservation algebra.

Forward link: Topic 8 states Noether's theorem generally — every continuous symmetry of L yields conserved quantity — and maps translation, rotation, time symmetries to momentum, angular momentum, energy (mech-lagrangian).
