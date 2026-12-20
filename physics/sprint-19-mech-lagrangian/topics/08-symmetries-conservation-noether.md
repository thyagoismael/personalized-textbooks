# 8. Symmetries and Conservation Laws (Noether Introduction)

Slide a frictionless puck experiment across the lab bench: same result. Rotate it: same result. Run it tomorrow: same result. Those three invariances — space translation, rotation, time translation — are why momentum, angular momentum, and energy are conserved. Emmy Noether proved in 1918 that this is a theorem, not coincidence: every continuous symmetry of the action gives a conserved quantity. This topic states the theorem at usable level, maps standard symmetries to conserved quantities with derivations you can reproduce, and marks boundaries: discrete symmetries, broken symmetries, friction, driven systems. It is the conceptual summit of the sprint; calculations remain concrete.

## Symmetry of L, precisely

A **continuous symmetry** is a family of transformations of coordinates (and possibly time), parameterised by small ε, that leaves action invariant (L unchanged, or changed only by total derivative dF/dt, which does not affect equations). Examples: x → x + ε (translation), θ → θ + ε (rotation about axis), t → t + ε (time shift). Discrete symmetries — reflection x → −x, swapping identical particles — have no small ε and give no Noether conserved quantity of this type, though they have other consequences (parity in quantum theory). Noether's theorem (mechanics version): for each continuous symmetry, there is quantity built from q, q', p = ∂L/∂q', constant along solutions of Euler–Lagrange equations.

Cyclic coordinate is simplest case: L independent of q_i means shift q_i → q_i + ε is symmetry, conserved quantity p_i (Topic 7). General symmetry may mix coordinates: rotation in plane mixes x and y, neither cyclic in Cartesian, yet angular momentum conserved. Coordinates adapted to symmetry (polar θ) make it cyclic; Noether works in any coordinates.

## The three standard maps

**Space translation → linear momentum.** System of particles with potentials depending only on relative positions (internal springs, mutual gravity): L invariant under shifting all positions by same ε vector. Conserved: total momentum P = Σ m_i v_i. Check with two masses, spring between: Topic 7 exercise, p_total conserved, centre of mass moves uniformly. External gravity breaks vertical translation symmetry (V = Σ m_i g y_i changes under y shift), so vertical momentum not conserved; horizontal translation remains symmetry if no horizontal external force, horizontal momentum conserved — wedge p_X is exactly this, with constraint respecting horizontal translation.

**Rotation → angular momentum.** Potentials depending only on distances/angles relative, no preferred direction: L invariant under rotating all positions about an axis. Conserved: angular momentum component about that axis, J_axis = Σ (r_i × p_i)_axis. Central force: full rotation symmetry, vector J conserved, orbit lies in plane perpendicular to J. Pendulum: gravity picks vertical, rotation about vertical axis remains symmetry for spherical pendulum (φ cyclic, J_z conserved, Topic 7), rotation about horizontal axes broken. Bead on rotating hoop with imposed Ω: motor breaks free rotation symmetry, J_z not conserved. Symmetry must be of whole setup including constraints and external fields, not just particle interactions.

**Time translation → energy.** If L has no explicit t dependence, shifting time origin changes nothing: equations autonomous. Conserved quantity h = Σ q_i' p_i − L. For scleronomic systems T quadratic in q', Σ q_i' p_i = 2T (Euler homogeneous function result: each p_i linear in q', contraction doubles T), so h = 2T − (T − V) = T + V = E. For rheonomic rotating hoop, T has terms of degree 2, 0 in θ' (rotation term independent of θ'), h = Jacobi integral ≠ E, still conserved because L no explicit t. Driven oscillator L contains cos(Ωt): explicit t, time-translation broken, energy not conserved, drive does work. Friction: no standard L = T − V; generalised force dissipates energy, time-translation argument fails because model includes environment implicitly. Fundamental microscopic laws are time-translation symmetric; macroscopic friction is coarse-grained description, energy goes to heat.

Derivation sketch for coordinate symmetry: transform q_i → q_i + ε δq_i (δq_i given functions, e.g. rotation δx = −y, δy = x for small angle ε). Invariance of L to first order in ε, combined with Euler–Lagrange equations, yields d/dt(Σ p_i δq_i) = 0. Conserved charge Q = Σ p_i δq_i. Translation δx = 1: Q = p_x. Rotation about z: δx = −y, δy = x: Q = −y p_x + x p_y = J_z. Cyclic shift δq_i = 1 for one coordinate: Q = p_i. One formula, all cases. Verify rotation: free particle L = (1/2)m(x'²+y'²), Q = m(x y' − y x'), differentiate: m(x y'' − y x'') = 0 since x'' = y'' = 0. With central potential V(r), x'' = −(V'(r)/m)(x/r), similarly y, same cancellation. Try it; two lines.

## Worked example: what is conserved, system by system

| System | Symmetries | Conserved | Not conserved, why |
|---|---|---|---|
| Projectile, gravity | x-translation, time | p_x, E | p_y (gravity), J generally |
| Central force orbit | rotation (all axes), time | J vector, E | p vector (force toward centre) |
| Wedge + block | x-translation, time | p_X total horiz., E | vertical momentum (gravity, floor) |
| Spherical pendulum | rotation about vertical, time | J_z, E | J_x, J_y (gravity picks vertical) |
| Rotating hoop, imposed Ω | time (L no explicit t) | Jacobi h | E (motor work), J_z (motor torque) |
| Driven oscillator | none of time type | — | E (drive) |
| Damped oscillator | — (friction Q) | — | E → heat |

Reading table as design tool: list symmetries, write conserved quantities, count reduction before solving. If simulation shows conserved quantity drifting, numerics are bad or model includes symmetry-breaking term you forgot (drag, motor, moving support); energy drift in orbital integrator signals timestep too large long before positions look wrong.

## Broken and approximate symmetries

Real systems approximate symmetries: Earth orbit, Sun gravity dominates, other planets perturb — J and E approximately conserved over short spans, slowly varying over long. Pendulum with small friction: E decays slowly, approximate conservation useful for estimates (quality factor Q measures decay per cycle). Symmetry breaking is information: rate of change of would-be conserved quantity equals strength of breaking term, e.g. dp_x/dt = external horizontal force, dE/dt = power input. Noether plus breaking terms organise perturbation theory across physics, from planetary perturbations to particle physics, where symmetries (gauge symmetries, internal rotations in abstract spaces) yield charge conservation and dictate interaction forms. Standard Model is built by choosing symmetries and writing L invariant under them; mechanics sprint version is same logic at kitchen scale.

> **Misconception:** "Conservation laws are separate empirical rules pasted onto mechanics, and Noether is philosophy." Opposite: given L and its symmetries, conservation is theorem, checkable in each system above. If experiment found momentum non-conservation in isolated system, conclusion would be L lacks translation symmetry — space itself would have preferred location — revolutionary, testable claim. Noether turns conservation into statement about structure of laws.

## Exercises

1. For each system list conserved quantities and symmetry responsible: (a) mass on spring horizontal, frictionless; (b) same vertical in gravity; (c) two planets gravitating, no external forces (treat as isolated); (d) bead on fixed hoop vertical plane; (e) charged particle in uniform magnetic field (state qualitatively; L has velocity term, translation symmetry subtle — what would you check?).
2. Derive J_z conservation for central force in Cartesian using Q = m(x y' − y x') and equations m x'' = −V'(r) x/r, m y'' = −V'(r) y/r.
3. L = (1/2)m(x'² + y'²) − (1/2)k(x² + y²). Symmetries? Conserved quantities? Relate to Topic 4 isotropic oscillator motion.
4. L depends on x − y only in potential: L = (1/2)m(x'² + y'²) − V(x − y). Find symmetry direction, conserved Q via δq formula, physical meaning.
5. Damped oscillator m q'' + c q' + k q = 0. Compute dE/dt with E = (1/2)m q'² + (1/2)k q², show equals −c q'². Interpret symmetry breaking.
6. Rotating hoop: verify h = (1/2)mR²θ'² − (1/2)mΩ²R²sin²θ − m g R cosθ is conserved using equation θ'' = sinθ(Ω²cosθ − g/R). Differentiate h and substitute.
7. Discrete symmetry: L invariant under x → −x (even potential V(x) = V(−x)). Does Noether give conserved quantity? What does symmetry imply for solutions (if x(t) solution, what else is)?
8. Satellite simulation conserves E well but J drifts steadily. Suggest model/numerical causes: which symmetry breaking or error affects J but not much E? What checks would you run?

## Solutions

1. (a) E (time translation); p not conserved, spring anchor picks origin, translation broken. (b) E (gravity included in V, L no explicit t); p not. (c) Total P, total J, E: translation, rotation, time symmetries of isolated system; centre of mass uniform. (d) E only; gravity breaks rotation, hoop fixes location. (e) Energy conserved (magnetic force does no work, L no explicit t in standard form); momentum subtle because vector potential A choice hides translation symmetry, conserved quantity is canonical momentum combination, not simply m v. Check L form and gauge before claiming.
2. dQ/dt = m(x' y' + x y'' − y' x' − y x'') = m(x y'' − y x'') = m[x(−V' y/(m r)) − y(−V' x/(m r))] = 0. J_z conserved.
3. Rotation symmetry (potential depends r² = x²+y²), time symmetry. Conserved J_z = m(x y' − y x'), E = T + V. Motion ellipses centred origin, consistent Topic 4.
4. Shift x → x+ε, y → y+ε leaves x−y unchanged: δx = δy = 1. Q = p_x + p_y = m(x' + y') conserved. Centre-of-mass-like motion along diagonal free; relative coordinate feels V.
5. dE/dt = m q' q'' + k q q' = q'(m q'' + k q) = q'(−c q') = −c q'² ≤ 0. Energy loss rate equals friction power. Friction term breaks time-translation invariance of closed-system L; energy transferred to environment/heat.
6. dh/dt = mR²θ'θ'' − mΩ²R²sinθcosθ θ' + m g R sinθ θ' = mR²θ'[θ'' − Ω²sinθcosθ + (g/R)sinθ] = 0 by equation of motion. Conserved, while E = T + V = h + mΩ²R²sin²θ varies as θ changes, motor work accounted.
7. No continuous parameter, no Noether charge. Implication: if x(t) solves equations, −x(t) also solves (mirror solution); equilibria symmetric; small oscillations about symmetric minima mirror. Discrete symmetry constrains solution set, not constant of motion.
8. Possibilities: torque-like perturbation in model (third body, oblateness J2, radiation pressure) breaks rotation symmetry while weakly affecting E; numerical integrator not angular-momentum preserving, anisotropic timestep/error; coordinate frame rotating inconsistently. Checks: turn off perturbations one by one, halve timestep see drift scaling, monitor E and J in pure two-body case, verify force is exactly central in code (direction toward centre). Drift scaling with timestep indicates numerics; drift persisting indicates model torque.

## Essay prompts

1. State Noether's theorem in your own words, with one derivation (cyclic or rotation) and one boundary case (discrete, broken, driven). Why is theorem more than bookkeeping?
2. "Energy conservation fails for rotating hoop, so Noether fails." Refute carefully: which quantity is conserved, which symmetry holds, which is broken by motor, where does energy difference go?
3. Choose engineering system (vehicle, robot arm, satellite, governor) and map symmetries to conserved quantities or diagnostics. Where do approximate symmetries help, and what breaks them in practice?

## Summary

Continuous symmetry of action gives conserved quantity: translation → momentum, rotation → angular momentum, time translation → energy (or Jacobi h). Cyclic coordinates are adapted-coordinate case; general charge Q = Σ p_i δq_i. Broken/driven/dissipative systems: would-be conserved quantity changes at rate set by breaking term. List symmetries before solving; use conservation as reduction and as simulation check.

What you can now do: identify symmetries of a system including constraints and drives, write conserved quantities, derive standard cases, and diagnose non-conservation as symmetry breaking.

Forward link: next node mech-hamiltonian rebuilds dynamics on q and p with Hamilton's equations and phase space; symmetries and conserved quantities carry over unchanged (mech-lagrangian → mech-hamiltonian).
