# Topic 2 — Noether's Theorem: From Symmetry to Conservation

In 1918 Emmy Noether published a theorem that reorganised physics. Its statement fits in one sentence: to every continuous symmetry of the action of a physical system there corresponds a conserved quantity, and the correspondence is constructive — given the symmetry, the theorem tells how to build the conserved quantity. Energy, momentum, angular momentum, and electric charge, previously separate empirical facts, became corollaries of one principle. This topic states the theorem carefully, sketches why it is true for a particle, and shows how it is used in both directions: from symmetry to conservation, and from a failure of conservation to a broken symmetry.

## The setting: action and Lagrangian

The theorem lives in the Lagrangian formulation. A system is described by coordinates q and velocities, combined into a Lagrangian L, usually kinetic minus potential energy, L = T − V. The action S is the integral of L over time between two fixed endpoints. The actual motion makes the action stationary under small variations of the path that keep the endpoints fixed; that condition yields the Euler–Lagrange equations, equivalent to Newton's laws for ordinary mechanical systems.

A symmetry, in this language, is a continuous family of transformations of the coordinates (and possibly of time) that leaves the action unchanged — or changes it only by a term depending on the endpoints, which does not affect the equations of motion. The word "continuous" is essential: the transformation must be reachable by arbitrarily small steps from the identity, so that it has an infinitesimal form. A rotation by a tiny angle ε, a shift by a tiny distance ε, a phase change by a tiny angle ε: these infinitesimal generators are what the theorem consumes.

## Statement and the shape of the proof

**Noether's theorem (first theorem, particle form).** If the action is invariant under a continuous one-parameter family of transformations, then there is a quantity, built from the coordinates, velocities, and the transformation, which is constant along every solution of the equations of motion.

The proof idea is short. Varying a path by the symmetry transformation changes the action by zero, by invariance. The general variation formula splits that change into a bulk term proportional to the equations of motion, which vanishes along an actual solution, and a boundary term. Since the total is zero for arbitrary endpoints, the boundary quantity must be the same at both ends: it is conserved. That quantity is the Noether charge.

Concretely, for a coordinate transformation with infinitesimal change δq, the conserved quantity is the sum over coordinates of (∂L/∂q̇) δq, possibly corrected by a term if the Lagrangian changes by a total time derivative. The quantity ∂L/∂q̇ is the momentum conjugate to q. So the recipe is: conserved charge equals conjugate momentum dotted into the direction in configuration space along which the symmetry moves the system. For a translation δx = ε in one dimension, the charge is p times ε: momentum is conserved. For a rotation about the z axis, δx = −εy and δy = εx, and the charge is ε(xp_y − yp_x): the z-component of angular momentum. The familiar quantities fall out of one formula.

## Time translation and energy

Time translation needs slightly more care because the transformation moves the endpoints in time as well as the path. Carrying out the same argument gives the conserved quantity

$$ E = q̇ (∂L/∂q̇) − L $$

summed over coordinates, whenever L has no explicit dependence on time. For L = (1/2)mq̇² − V(q), this gives E = mq̇² − [(1/2)mq̇² − V] = (1/2)mq̇² + V, the total mechanical energy. The theorem thus explains the otherwise mysterious fact that energy is conserved in systems whose rules do not change with time — and predicts that in a system with explicitly time-dependent rules, such as a particle in an oscillating external field, the particle's energy is not conserved, because the symmetry is absent. The energy has somewhere to go: into the external agent that drives the field. Include that agent in the system, restore time-translation symmetry of the whole, and total energy conservation returns.

Apparent non-conservation usually signals an omitted part of the system, not a broken ledger — the logic that led Pauli to propose the neutrino when beta decay seemed to violate energy conservation.

## Fields, currents, and local conservation

For fields, the conserved quantity becomes a conserved current: a charge density ρ and a current density j obeying the continuity equation

$$ ∂ρ/∂t + ∇·j = 0 $$

which says charge is never created or destroyed at a point; it only flows. Integrating ρ over all space gives a total charge Q whose time derivative equals minus the flux of j through the boundary at infinity; if nothing escapes, Q is constant. Local conservation is stronger than global conservation: it forbids charge vanishing here and reappearing there. Electric charge obeys the local version, which is why the continuity equation sits inside Maxwell's equations as a consistency condition.

Noether's second theorem concerns symmetries whose parameter can vary from point to point in spacetime — gauge symmetries, the subject of Topic 7. Those do not give ordinary conserved charges in the same way; instead they give identities among the equations of motion and constraints on the fields. The distinction between global symmetries (same transformation everywhere) and local symmetries (independent transformation at each point) is one of the deepest organising principles in modern theory.

## Using the theorem in both directions

Forward use: identify a symmetry, read off a conservation law. A Lagrangian independent of a particular coordinate q — a cyclic coordinate — is invariant under shifts of q, so the conjugate momentum ∂L/∂q̇ is conserved. In central-force motion the angle φ is cyclic, and the conserved conjugate momentum is angular momentum, which is why orbits lie in a plane and sweep equal areas in equal times.

Reverse use: observe a conservation law and infer a symmetry, or observe non-conservation and hunt for the breaking. If momentum of a subsystem changes, something external is exerting force, meaning the environment is not translationally uniform. A theory violating charge conservation lacks phase symmetry and is almost certainly wrong: any electron decay lifetime exceeds about 10²⁸ years.

There are limits: the theorem needs an action principle and a continuous symmetry. In an expanding universe, spacetime lacks time-translation symmetry, so no global conserved energy is expected — photons lose energy as space expands, and Noether's theorem explains why no ledger need balance. The theorem withholds a law whose premise is missing; it does not fail.

> **Misconception:** Noether's theorem says every conserved quantity comes from a symmetry, full stop. The precise claim requires a continuous symmetry of the action of a system described by an action principle. Discrete symmetries yield selection rules, not Noether charges. Nor does the theorem promise that every symmetry of the equations of motion gives a conservation law: the symmetry must be of the action (up to a boundary term), which is a stronger condition. Finally, conservation is always relative to a defined system: a subsystem exchanging energy with its environment violates no theorem.

## Worked examples

**Example 1 — Momentum from translation.** A particle moves with L = (1/2)mẋ² − V(x − a), where a is a fixed anchor position. Shifting x alone changes V, so x-momentum is not conserved; the force is −dV/dx. Now let the anchor be a second particle of mass M with coordinate a, and L = (1/2)mẋ² + (1/2)Mȧ² − V(x − a). Shifting both x and a by ε leaves L unchanged. The Noether charge is ε(mẋ + Mȧ), so total momentum mẋ + Mȧ is conserved. The symmetry belonged to the whole system all along.

**Example 2 — Angular momentum numerically.** A particle of mass 2.0 kg moves in a circle of radius 0.50 m with tangential speed 4.0 m/s. Its angular momentum about the centre is L = mvr = 2.0 × 4.0 × 0.50 = 4.0 kg m²/s. If the radius is slowly reduced to 0.25 m by a central force (which preserves rotational symmetry), conservation gives v = L/(mr) = 4.0/(2.0 × 0.25) = 8.0 m/s. Kinetic energy rises from (1/2)(2.0)(16) = 16 J to (1/2)(2.0)(64) = 64 J; the extra 48 J is work done by whatever pulls the particle inward. Angular momentum conservation and energy non-conservation coexist because only one symmetry is present.

**Example 3 — Charge continuity.** A region contains charge Q = 3.0 μC. A current of 2.0 μA flows out through its boundary and no other current flows. The continuity equation integrated over the region gives dQ/dt = −2.0 μA, so after 0.50 s the charge is 3.0 − 1.0 = 2.0 μC. Charge did not vanish; it left through the boundary, exactly as local conservation demands.

## Exercises

1. A Lagrangian L = (1/2)m(ẋ² + ẏ²) − (1/2)k(x² + y²) describes a two-dimensional oscillator. Which continuous symmetries does it have, and what is conserved? Is x-momentum conserved?
2. For L = (1/2)mẋ² + bxẋ with constant b, compute the conjugate momentum and the Noether energy E = ẋ(∂L/∂ẋ) − L. Comment on the result.
3. A particle of mass 0.50 kg orbits with angular momentum 3.0 kg m²/s at radius 1.5 m. Find its tangential speed. The radius shrinks to 0.50 m under a central force; find the new speed and the change in kinetic energy.
4. A capacitor plate holds 8.0 μC. Charge flows onto it at 4.0 μA for 0.25 s, then off it at 2.0 μA for 1.0 s. What is the final charge? State the principle used.
5. An external field makes a particle's Lagrangian explicitly time-dependent, L = (1/2)mẋ² − (1/2)k(t)x². Is the Noether energy conserved? What physical agent supplies or absorbs the difference?
6. State one discrete symmetry, explain why Noether's theorem does not assign it a conserved charge, and give the kind of physical consequence it does have.

### Solutions

1. Rotations in the plane and time translation; translations are broken by the potential centred at the origin. Conserved: angular momentum xp_y − yp_x and total energy. x-momentum is not conserved, since the force −kx depends on x.
2. ∂L/∂ẋ = mẋ + bx. Then E = ẋ(mẋ + bx) − (1/2)mẋ² − bxẋ = (1/2)mẋ². The extra term is a total time derivative, (b/2)d(x²)/dt, so it changes neither the equations of motion nor the energy; the conserved energy is just the kinetic energy, as for a free particle.
3. v = L/(mr) = 3.0/(0.50 × 1.5) = 4.0 m/s. At r = 0.50 m, v = 3.0/(0.50 × 0.50) = 12 m/s. Kinetic energy rises from (1/2)(0.50)(16) = 4.0 J to (1/2)(0.50)(144) = 36 J, an increase of 32 J supplied by the agent pulling inward.
4. Final charge = 8.0 + (4.0 × 0.25) − (2.0 × 1.0) = 8.0 + 1.0 − 2.0 = 7.0 μC, by local charge conservation (the continuity equation).
5. No. Explicit time dependence breaks time-translation symmetry, so dE/dt is generally nonzero. The external agent that changes k(t) does work on or receives work from the particle; including the agent restores total conservation.
6. Parity (mirror reflection) is discrete: there is no infinitesimal version, so no Noether charge arises. Its consequence is a selection rule — transitions between states of the wrong relative parity are forbidden (where parity is conserved).

## Essay prompts

1. Explain Noether's theorem to a reader who knows Newton's laws but not Lagrangians. Why is the theorem more than a summary of known conservation laws — what does it let physics do that a list of empirical rules does not?
2. In an expanding universe there is no global conserved energy. Use Noether's theorem to explain why this is expected rather than paradoxical, and state what would have to be true for energy conservation to hold.
