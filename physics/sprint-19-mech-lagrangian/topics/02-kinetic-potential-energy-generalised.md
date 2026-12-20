# 2. Kinetic and Potential Energy in Generalised Coordinates

Push a swing and its speed is set by how fast the angle changes: double the angular rate, quadruple the kinetic energy. The Lagrangian method needs exactly two scalar functions — kinetic energy T and potential energy V — written in generalised coordinates. No force diagrams, no components. This topic is the bookkeeping skill: take transformation equations from Topic 1, differentiate, form (1/2)m v² for each mass, add, simplify. Most errors in Lagrangian problems are made here, in algebra, not in the fancy equation that follows. So this topic is deliberately mechanical: a procedure, worked cases, and checks.

## The procedure

1. Choose generalised coordinates q₁…q_n; write each mass position in Cartesian form as a function of the q's (and t if rheonomic).
2. Differentiate with respect to time using the chain rule. Velocities will be linear combinations of the q' values (plus explicit t terms if rheonomic).
3. Form T = Σ (1/2) m_i v_i², where v_i² = x_i'² + y_i'² + z_i'². Simplify with trig identities (sin² + cos² = 1) — cross terms often cancel.
4. Write V from heights (m g h, h measured up from any fixed datum), spring extensions ((1/2) k (extension)²), or other conservative potentials. V depends on positions only, hence on q's (and t if rheonomic), never on q'.
5. Check: units of every term joules; T ≥ 0; T = 0 when all q' = 0 (for scleronomic systems); special configurations give sensible values.

The datum for V is arbitrary: adding a constant to V changes nothing physical. Choose the datum that makes algebra simplest, usually V = 0 at equilibrium or at the lowest point, and say which you chose.

## Worked example 1: simple pendulum

Rod length a, mass m, θ from downward vertical. From Topic 1: x = a sinθ, y = −a cosθ. Differentiate: x' = a cosθ · θ', y' = a sinθ · θ'. Then v² = a²θ'²(cos²θ + sin²θ) = a²θ'². So

$$T = (1/2) m a^2 \theta'^2, \qquad V = m g y = -m g a \cos\theta$$

taking V = 0 at pivot height. Check: θ' = 1 rad/s, a = 1 m, m = 2 kg gives T = 1 J; bob speed aθ' = 1 m/s, (1/2)(2)(1)² = 1 J. Consistent. Note T looks like (1/2)(moment of inertia)(angular rate)² with inertia m a² — rotation language and Lagrangian language agree, as they must.

## Worked example 2: particle in polar coordinates

x = r cosθ, y = r sinθ. Differentiate: x' = r' cosθ − r sinθ · θ', y' = r' sinθ + r cosθ · θ'. Square and add: cross terms −2 r r' θ' sinθ cosθ and +2 r r' θ' sinθ cosθ cancel, leaving

$$v^2 = r'^2 + r^2 \theta'^2, \qquad T = (1/2) m (r'^2 + r^2 \theta'^2)$$

Read it physically: radial motion contributes (1/2)m r'²; tangential motion has speed rθ', contributing (1/2)m r²θ'². If V depends only on r (central force, e.g. gravity V = −G M m / r), the setup for orbits is complete. Notice T is not simply (1/2)m(r'² + θ'²): the r² factor is geometry, and forgetting it is the classic error. Units catch it: θ' is 1/s, so θ'² alone cannot multiply mass to give joules; r²θ'² has units m²/s². Run unit checks on every term, every time.

## Worked example 3: Atwood machine and block on wedge

Atwood: q = y₁, speeds both |q'|. T = (1/2)(m₁ + m₂) q'². Heights: if y is depth below pulley, height = −y, so V = −m₁ g q − m₂ g (L − q) = −(m₁ − m₂) g q + constant. Drop the constant: V = −(m₁ − m₂) g q. Check sign: if m₁ > m₂, increasing q (m₁ descending) should decrease V; −(positive) g q does decrease. Correct.

Block on movable wedge (Topic 1): wedge mass M, coordinate X; block mass m, coordinate s down slope angle α. Block position x = X + s cosα, y = y₀ − s sinα. Velocities: x' = X' + s' cosα, y' = −s' sinα. Then

$$T = (1/2) M X'^2 + (1/2) m [(X' + s'\cos\alpha)^2 + s'^2 \sin^2\alpha] = (1/2)(M+m) X'^2 + m X' s' \cos\alpha + (1/2) m s'^2$$

$$V = -m g s \sin\alpha \quad (\text{datum at } s = 0)$$

The cross term m X' s' cosα couples the coordinates: block kinetic energy depends on wedge motion. Cross terms are normal when coordinates are not orthogonal directions of motion. Check α = 90°: cross term vanishes, T = (1/2)(M+m)X'² + (1/2)m s'² — vertical fall decoupled from horizontal wedge motion. Check α = 0: T = (1/2)M X'² + (1/2)m(X' + s')² — block speed is wedge speed plus relative speed, correct for flat top.

## Structure of T in general

For scleronomic systems T is always a quadratic form in the q' values:

$$T = (1/2) \Sigma_{ij} M_{ij}(q) \, q_i' q_j'$$

where the coefficients M_ij(q) form the **mass matrix** — symmetric, and such that T > 0 whenever any q' ≠ 0. Pendulum: M = m a², constant. Polar: diagonal entries m and m r², one depending on q. Wedge: M_XX = M + m, M_Xs = m cosα, M_ss = m. Rheonomic systems add terms linear in q' and terms independent of q' (from imposed motion), e.g. bead on rotating hoop, Topic 5. Recognising this structure helps later: equations of motion will be M(q) q'' + (velocity terms) = (forces from V), the form robot controllers and vehicle simulators actually integrate.

Springs: V = (1/2) k (extension)² where extension is measured from natural length. If q is displacement from equilibrium of a vertical spring under gravity, gravity and static stretch combine into V = (1/2) k q² + constant — the constant and linear terms cancel at equilibrium. That is why vertical and horizontal spring oscillators have the same frequency √(k/m). You may use that shortcut, but know it is a cancellation, not a law.

> **Misconception:** "T = (1/2) m (sum of q'²) always, and V = m g × (the coordinate)." Both false in general. T carries geometry factors (a², r²) and cross terms; V is m g times height, and height is a function of q such as −a cosθ, not q itself. The units check and the special-configuration check catch both errors before they propagate.

## Exercises

1. Pendulum, a = 0.50 m, m = 0.20 kg. Write T and V (datum at lowest point). Compute T when θ' = 2.0 rad/s, and V at θ = 60°.
2. Particle in polar coordinates, m = 3 kg, r = 2 m, r' = 1 m/s, θ' = 0.5 rad/s. Compute T, splitting radial and tangential parts.
3. Atwood, m₁ = 5 kg, m₂ = 3 kg. Write T and V in q = y₁. If q' = 1.5 m/s, compute T. How much does V change when q increases by 2 m?
4. Mass on horizontal spring, q = extension from natural length, spring constant k. Write T and V. Repeat for vertical spring with q measured down from natural-length position, including gravity; find where V is minimum.
5. Bead on fixed hoop radius R, θ from downward vertical (hoop in vertical plane). Write T and V. Compare with the pendulum: what is different, physically?
6. Double pendulum, equal masses m, equal rod lengths a, angles θ₁, θ₂ from vertical. Write positions, differentiate, and show T contains a cross term proportional to cos(θ₁ − θ₂). (Algebra; take your time.)
7. Block on fixed wedge angle α, q = s down slope. Write T, V. Then movable wedge: identify M_XX, M_Xs, M_ss from the worked example and verify T > 0 for α = 30°, X' = 1, s' = −1 (units m/s, M = m = 1 kg).
8. A particle constrained to a circle radius R in a horizontal plane (no gravity effect), q = θ. Write T. A second particle slides on a straight horizontal wire, q = x. Why do the two T expressions differ in form if both are "one coordinate"?

## Solutions

1. T = (1/2)(0.20)(0.25)θ'² = 0.025 θ'². V = m g a (1 − cosθ) = 0.20 × 9.81 × 0.50 × (1 − cosθ) = 0.981(1 − cosθ). θ' = 2: T = 0.10 J. θ = 60°: V = 0.981 × 0.5 ≈ 0.49 J.
2. Radial: (1/2)(3)(1) = 1.5 J. Tangential speed rθ' = 1 m/s: (1/2)(3)(1) = 1.5 J. T = 3.0 J.
3. T = (1/2)(8)q'² = 4q'²; q' = 1.5 gives 9.0 J. V = −(5−3)(9.81)q = −19.62 q (plus constant); Δq = 2 gives ΔV ≈ −39 J. Energy check for later: that 39 J becomes kinetic energy if released from rest.
4. Horizontal: T = (1/2)m q'², V = (1/2)k q². Vertical, q down from natural length: V = (1/2)k q² − m g q, minimum where k q − m g = 0, q = m g/k, the static stretch. Expanding about that point gives V = (1/2)k (displacement from equilibrium)² + constant.
5. T = (1/2)m R²θ'², V = −m g R cosθ. Same formulas as pendulum with a = R; physically the hoop can push either way (bead threaded) while a string pendulum can only pull — same energies, different constraint-force sign limits.
6. Bob 1: (a sinθ₁, −a cosθ₁). Bob 2: (a sinθ₁ + a sinθ₂, −a cosθ₁ − a cosθ₂). Differentiating and squaring gives T = m a²θ₁'² + (1/2)m a²θ₂'² + m a²θ₁'θ₂' cos(θ₁ − θ₂). Cross term present unless θ₁ − θ₂ = 90°.
7. Fixed wedge: T = (1/2)m s'², V = −m g s sinα. Movable: M_XX = M + m = 2, M_Xs = m cosα ≈ 0.866, M_ss = 1. T = (1/2)(2)(1) + (0.866)(1)(−1) + (1/2)(1)(1) = 1 − 0.866 + 0.5 ≈ 0.63 J > 0. Good.
8. Circle: T = (1/2)m R²θ'²; wire: T = (1/2)m x'². θ is dimensionless (radians), so a length scale R must appear to make joules; x is already a length. Coordinates carry different units, and T must still come out in joules — the geometry factor is compulsory, not decoration.

## Essay prompts

1. Explain why T is quadratic in the q' values for fixed constraints, and what physical ingredient (imposed motion) breaks that simple form. Give an example.
2. "Potential energy datum is arbitrary, so V is meaningless." Refute precisely: what is arbitrary, what is not, and how does the arbitrariness show up (or not) in equations of motion?
3. Cross terms in T couple coordinates. Explain with the wedge why the block's kinetic energy must depend on wedge velocity, and what goes wrong if you drop the cross term "for simplicity".

## Summary

Write positions as functions of q, differentiate, form T = Σ(1/2)m v², simplify, and write V from heights and spring extensions. T is a quadratic form in q' with a q-dependent mass matrix for scleronomic systems; geometry factors and cross terms are expected. Check units, T ≥ 0, and special configurations every time.

What you can now do: produce T and V for pendulums, polar motion, Atwood, wedge, springs, and double pendulum, with checks that catch sign and geometry errors.

Forward link: Topic 3 combines T and V into the Lagrangian L = T − V and the action; Topic 4 turns them into equations of motion (mech-lagrangian; mass matrices return in mech-rigid-body and robotics).
