# 1. Generalised Coordinates and Constraints

A bead slides on a bent wire in a workshop jig. In Cartesian coordinates you need x, y, and z to say where it is, plus an equation saying it must stay on the wire, plus a normal force from the wire whose size you do not know. Yet the bead can only move one way: along the wire. One number — distance along the wire from a mark — says everything. Lagrangian mechanics is built on that observation: choose coordinates that already obey the constraints, write energies in those coordinates, and let one standard equation produce the motion. Constraint forces you do not care about never appear. This sprint assumes Newtonian mechanics, work and energy, and calculus; it rebuilds mechanics in a form that scales to machines with many moving parts.

## Notation used in this sprint

A prime means derivative with respect to time: q' = dq/dt, q'' = d²q/dt². Partial derivatives are written ∂L/∂q. Masses are m, gravity g = 9.81 m/s² unless stated. Angles in formulas are in radians.

## Degrees of freedom

A **degree of freedom** is one independent number needed to specify the configuration (the positions of all parts) of a system. A free particle in space needs three numbers: 3 degrees of freedom. Two free particles need six. A rigid body in space needs six: three for a reference point, three for orientation.

**Constraints** are restrictions on positions or velocities imposed by rods, strings, surfaces, hinges, and the like. Each independent constraint equation removes one degree of freedom. A bead on a fixed wire in space: 3 − 2 = 1 degree of freedom, because staying on a curve imposes two conditions. A pendulum bob on a rigid rod of length a, swinging in a plane: 2 − 1 = 1. A double pendulum (two rods, two bobs, planar): 4 − 2 = 2. An Atwood machine, two masses over a pulley joined by an inextensible string: if y₁ and y₂ are depths below the pulley, y₁ + y₂ = constant, so 1 degree of freedom.

## Generalised coordinates

**Generalised coordinates** q₁, q₂, …, q_n are any n independent numbers that completely specify the configuration, where n is the number of degrees of freedom. They need not be lengths: an angle is often best. For the planar pendulum, q = θ, the angle from vertical. For the Atwood machine, q = y₁ (then y₂ is fixed by the string). For a particle in a plane, q = (r, θ) polar coordinates are generalised coordinates with no constraint at all. For a bead on a hoop of radius R, q = θ around the hoop.

The test of a good choice: every Cartesian position must be expressible as a function of the q's (and possibly time), and different allowed configurations must give different q values, at least locally. Writing those transformation equations is step one of every problem in this sprint:

Pendulum, pivot at origin, θ from downward vertical, rod length a:

$$x = a \sin\theta, \qquad y = -a \cos\theta$$

(with y up). Check θ = 0: x = 0, y = −a, bob directly below pivot. Correct. θ = π/2: x = a, y = 0, bob level with pivot. Correct. Always run two such checks; sign errors in transformations poison everything downstream.

## Types of constraint

A **holonomic constraint** can be written as an equation f(positions, t) = 0: x² + y² = a² for the pendulum, y₁ + y₂ = constant for Atwood. Holonomic constraints can be eliminated by choice of coordinates — that is the whole trick. A **non-holonomic constraint** restricts velocities in a way that cannot be integrated into a position equation: a rolling wheel that cannot slip sideways, a skate blade. This sprint treats holonomic constraints; rolling without slipping in one dimension (x = Rθ) is effectively holonomic and appears in exercises.

A constraint is **scleronomic** if it does not explicitly involve time (fixed wire, fixed pivot) and **rheonomic** if it does (bead on a hoop rotating at imposed rate, pivot shaken up and down). Rheonomic constraints do work on the system — the motor rotating the hoop supplies energy — so energy need not be conserved. Scleronomic ideal constraints (frictionless, rigid) do no work, because the constraint force is perpendicular to the allowed motion. That is why we can ignore them: they steer but do not feed or drain energy.

**Ideal constraint** means exactly that: the constraint force does no work in any allowed displacement. A frictionless surface, a rigid rod, an inextensible string over a massless frictionless pulley are ideal. Friction is not a constraint in this sense; it is a force to be added separately (Topic 4 notes how).

## Why bother: counting unknowns

Newtonian treatment of the pendulum: unknowns x, y, and rod tension T; equations: m x'' = −T sinθ-type components (two equations) plus x² + y² = a². Three unknowns, three equations, and you must eliminate T to get the motion. Lagrangian treatment: one coordinate θ, one equation, no T. If you later need T (to size the rod), compute it afterwards from the known motion (Topic 6 shows the systematic way with multipliers). The saving grows with complexity: a robot arm with six joints has six generalised coordinates (the joint angles) and six equations; Cartesian treatment would carry dozens of constraint forces at bearings. Engineers who simulate mechanisms, vehicles, and spacecraft all use generalised coordinates, usually generated by software, but the logic is the one in this topic.

## Worked example: counting and choosing

System: a block of mass m slides frictionlessly on a wedge of mass M and angle α; the wedge slides frictionlessly on a horizontal floor. Cartesian: block (x, y), wedge X: 3 coordinates. Constraint: block stays on wedge face, one equation linking y to (x − X). Degrees of freedom: 2. Good generalised coordinates: X (wedge position) and s (distance of block down the slope from a mark). Then block position: x = X + s cosα, y = y₀ − s sinα. Every allowed configuration is one (X, s) pair; no constraint equation remains. Topic 5 solves systems like this end to end.

Check the limits: α = 0 (flat top) gives x = X + s, y constant — block and wedge move independently horizontally, as they should. α = 90° gives x = X, y = y₀ − s — block falls vertically while wedge is free; physically the block would lose contact unless guided, a reminder that coordinates describe the assumed constraint, and you must check contact is maintained (normal force positive) afterwards.

> **Misconception:** "Generalised coordinates are just x, y, z renamed, and constraints still have to be enforced by forces in the equations." No. The point is elimination: with q chosen to satisfy the constraint identically, there is no constraint equation left and no constraint force in the equations of motion. If your setup still contains an unknown tension or normal force, you have not finished choosing coordinates — or you deliberately want that force, which is Topic 6.

## Exercises

1. Count degrees of freedom: (a) particle on a fixed spherical surface; (b) planar double pendulum; (c) rigid body with one point fixed (ball-and-socket); (d) two masses joined by a rigid rod, moving in a plane; (e) a door on hinges.
2. A bead slides on a straight wire inclined at angle α, fixed. Choose a generalised coordinate and write x(t), y(t) in terms of it, origin at the top of the wire, y up.
3. Pendulum with pivot moving horizontally at imposed position X(t) = A cos(Ωt). Write x, y of the bob in terms of θ and t. Is the constraint rheonomic? Is energy conserved?
4. Atwood machine: y₁ + y₂ = L (constant). Choose q = y₁. Write both positions and velocities in terms of q. What is the sign relation between the two velocities?
5. A disc of radius R rolls without slipping on a fixed horizontal surface, centre height constant. Choose q and write the centre position. How many degrees of freedom?
6. Classify each constraint as holonomic or not, scleronomic or rheonomic: (a) bead on fixed hoop; (b) bead on hoop rotating about a vertical diameter at imposed constant rate; (c) ice skate blade (no sideways slip); (d) string of fixed length over a pulley.
7. Block on wedge from the worked example, but wedge fixed to the floor. How many degrees of freedom now? Choose q and write the block position.
8. A particle moves in a plane under no constraint. Compare Cartesian (x, y) and polar (r, θ) as generalised coordinates: where does polar fail to be one-to-one, and why might you still prefer it for a central force?

## Solutions

1. (a) 3 − 1 = 2. (b) 4 − 2 = 2. (c) 6 − 3 = 3 (orientation only). (d) 4 − 1 = 3 (two for centre, one angle). (e) 1 (hinge angle).
2. q = s, distance down the wire from origin. x = s cosα, y = −s sinα. One degree of freedom.
3. x = A cos(Ωt) + a sinθ, y = −a cosθ. Rheonomic: transformation contains t explicitly. Energy not conserved; the agent moving the pivot does work.
4. y₁ = q, y₂ = L − q; velocities q' and −q': equal speed, opposite direction, as the string demands.
5. q = θ, rotation angle; centre x = Rθ (choose origin so this holds), y = R. One degree of freedom.
6. (a) Holonomic, scleronomic. (b) Holonomic, rheonomic. (c) Non-holonomic (velocity constraint, not integrable to a position equation). (d) Holonomic, scleronomic.
7. One degree of freedom: q = s down the slope; x = x₀ + s cosα, y = y₀ − s sinα.
8. Polar fails at r = 0 (θ undefined) and θ is periodic. Prefer polar when the physics is rotationally symmetric (central force): θ may become cyclic (Topic 7), giving conservation of angular momentum for free.

## Essay prompts

1. Explain to a mechanic why describing a pendulum by one angle beats x, y, and tension, and what you give up (when would you want the tension back, and how would you get it?).
2. "Constraints are just forces we refuse to calculate." Assess this claim using ideal constraints, work, and one case where the constraint force is the quantity that matters for design.
3. A rolling wheel and a skate both have no-slip conditions, but only one is holonomic in the simple sense. Explain the difference and why it matters for choosing coordinates.

## Summary

Degrees of freedom = coordinates minus independent constraint equations. Generalised coordinates q₁…q_n, one per degree of freedom, satisfy holonomic constraints identically, so constraint forces disappear from the equations of motion. Transformations x(q, t) must be written and checked at special values. Scleronomic ideal constraints do no work; rheonomic ones can inject energy.

What you can now do: count degrees of freedom, choose generalised coordinates for standard mechanisms, write and sanity-check transformation equations, and classify constraints.

Forward link: Topic 2 writes kinetic and potential energy in generalised coordinates — the only two ingredients the Lagrangian needs (mech-lagrangian; later mech-hamiltonian and rigid-body dynamics reuse the same coordinates).
