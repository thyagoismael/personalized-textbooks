# 4. Potential Energy and Conservative Forces

Carry a sack up a ladder, or up a long ramp, or up stairs with a detour: gravity's work is the same in all three, because it depends only on the height gained. Drag the sack across the floor by three different routes and friction's work differs each time, because it depends on distance slid. That contrast — path independence versus path dependence — is the doorway to potential energy, the most useful idea in this sprint. It lets us replace "work done by gravity along whatever path" with a stored quantity attached to position.

## Conservative forces

A force is **conservative** if the work it does between two points is independent of the path taken. Equivalent tests: the work around any closed loop is zero; the work depends only on endpoints. Gravity (near Earth) and the ideal spring force are conservative. Kinetic friction and air drag are not: longer path, more negative work; closed loop, nonzero (negative) work. A constant applied push is a borderline case treated as external work, not stored energy, because you control it.

For a conservative force we define **potential energy** U, a function of position, by

ΔU = U₂ − U₁ = −W_conservative (from 1 to 2).

The minus sign is the whole point: when the conservative force does positive work (gravity pulling a stone down), potential energy decreases — stored energy is spent. When you work against it (lifting), U increases — energy is stored. Because only differences ΔU appear, U is defined up to an arbitrary additive constant: choose a reference point where U = 0 wherever convenient. Forces and energy differences are unaffected by the choice. Anyone arguing about the "true" value of U at a point has missed this; only differences are physical.

## Force from potential energy

In one dimension, W = ∫F dx and ΔU = −W give F = −dU/dx: force is minus the slope of U. Where U rises steeply with x, force pushes back toward smaller x. In three dimensions, **F** = −∇U, minus the gradient: force points downhill on the potential-energy surface, perpendicular to contours of constant U. Equilibria sit where dU/dx = 0. If U has a minimum there (curving upward), the equilibrium is **stable** — displaced, the force pushes back. A maximum is **unstable** — displaced, it runs away. A ball in a bowl versus a ball balanced on a dome: same zero force, opposite fate, read off from the curvature of U. This stability test, sign of the second derivative, recurs in mechanics, chemistry, and control engineering.

## Worked example 1: reading a potential

U(x) = 3x² joules (x in metres). Force F = −dU/dx = −6x N: a spring-like restoring force with k = 6 N/m. Moving from x = 1 to x = 2: ΔU = 12 − 3 = 9 J, so the force does W = −9 J — it opposes the outward move, as expected. Equilibrium at x = 0, U minimum, stable. Check by integral: ∫₁² (−6x) dx = [−3x²]₁² = −12 + 3 = −9 J. Agrees with −ΔU.

## Worked example 2: two paths, one answer

Lift a 5 kg mass from floor to a shelf 2 m up, first straight up, then via a ramp of length 6 m (frictionless). Gravity's work, straight: −mgh = −5 × 9.8 × 2 = −98 J. Via ramp: gravity's component along the ramp is mg sin θ with sin θ = 2/6, opposing motion, work = −mg(2/6)(6) = −98 J. Identical. The ramp reduces the force you must exert but stretches the distance; the product is fixed. That trade — force for distance at constant work — is the principle of every ramp, lever, pulley, and screw jack. Machines do not save work (friction aside, they add to it); they reshape force and distance to match human or motor limits.

> **Misconception:** "Potential energy is stored in the object, like fuel in a tank." It is stored in the configuration of a system: mass-plus-Earth for gravity, spring-plus-its-ends for elastic energy. Remove the Earth and the raised mass has no gravitational potential. This is not pedantry — it decides what counts as inside your system when you do energy accounting in Topic 7, and it explains why U depends on relative positions, not on the object alone. Say "the system has potential energy," and your bookkeeping will stay honest.

## Why path independence is precious

If work depends only on endpoints, you may compute it along the easiest imaginary path, or skip paths entirely and evaluate U at endpoints. Speeds after complicated slides, swings, and orbits become one-line calculations (Topic 6). Path-dependent forces deny you this: you must know the actual route and integrate along it. The division of forces into conservative (store as U) and non-conservative (track as work) is the organising move of all energy methods, from roller coasters to electric circuits.

A test you can apply: if a force depends only on position and, in one dimension, any F(x) is conservative with U(x) = −∫F dx. In higher dimensions, position-dependence is not enough — the worked example in Topic 2, **F** = (3x, 2), is position-dependent yet path-dependent, because its components fail the cross-derivative condition ∂F_y/∂x = ∂Fₓ/∂y (here 0 ≠ 3). Vector calculus (already covered) gives the full criterion: curl **F** = 0 on a simply connected region. For this sprint, gravity and springs are the conservative forces that matter; friction and drag are the non-conservative ones.

## Potential-energy diagrams as a reading skill

Plotting U(x) turns algebra into inspection. Slope gives force (negated), minima and maxima give equilibria and stability, and a horizontal line at total energy E (Topic 6) marks turning points where it crosses U. A particle in a U-shaped well oscillates between crossings; raise E above a neighbouring peak and it escapes the well entirely — the picture behind chemical activation energy, where molecules need enough energy to cross a barrier, and behind a ball needing enough speed to crest a hill. The depth of a well relative to its rim is the energy needed to escape, a number engineers quote for traps, latches, and metastable states. Even without numbers, the diagram answers qualitative questions fast: where is force largest (steepest slope), where is speed largest (lowest U for given E), is this equilibrium stable (valley or peak). When a problem gives U as a graph rather than a formula, these readings are the intended method, and estimating slopes from the graph replaces differentiation.

## Exercises

1. U(x) = 5x² J. Force as a function of x, and its value at x = 2 m.
2. U(x) = 10 − 4x J. Force? Is it conservative? Equilibrium?
3. U(x) = x³ − 6x J. Find equilibria and classify stable/unstable using U'' = 6x.
4. A conservative force does 30 J of work from A to B along one path. Work along another path A to B? Work from B back to A? Work around the closed loop?
5. ΔU = −40 J for a conservative force during a move. Work done by that force?
6. U(x, y) = 2x² + 3y² J. Force components, and force at (1, −1).
7. U is redefined as U + 100 J everywhere. What happens to force and to ΔU between two points?
8. Kinetic friction force is 10 N. Work sliding 3 m in a straight line versus 5 m by a detour between the same endpoints. Conservative?

## Solutions

1. F = −10x N; at x = 2, F = −20 N (toward origin).
2. F = −dU/dx = +4 N, constant. Yes, conservative (any F(x) in 1D is). No equilibrium; force never zero.
3. F = −(3x² − 6) = 0 at x = ±√2 ≈ ±1.41 m. U'' = 6x: at +√2, U'' > 0, minimum, stable; at −√2, maximum, unstable.
4. Same 30 J by path independence. Return trip: −30 J. Closed loop: 0.
5. W = −ΔU = +40 J. Stored energy spent.
6. Fₓ = −4x, F_y = −6y. At (1, −1): **F** = (−4, +6) N, pointing back toward the origin region — downhill on the U surface.
7. Nothing: derivative of a constant is zero, and differences cancel. Reference choice is free.
8. Straight: −30 J. Detour: −50 J. Path-dependent, so not conservative; no potential energy exists for kinetic friction.

## Essay prompts

1. Explain potential energy to a shopkeeper using a sack on a shelf, including why the shelf height reference is arbitrary but the energy to lift from floor to shelf is not.
2. A ball in a bowl and a ball on a dome both sit at zero force. Use U and its curvature to explain their different responses to a nudge, and give one engineering system where this distinction is a design requirement.
3. Why does path independence make a force "conservative" — what is being conserved, and what goes wrong with energy storage when friction is involved?

## Summary

A conservative force does path-independent work, zero around closed loops. Its potential energy U obeys ΔU = −W, is defined up to a constant, and gives the force by F = −dU/dx (or **F** = −∇U). Minima of U are stable equilibria, maxima unstable. Friction and drag are non-conservative and have no potential energy.

What you can now do: test forces for conservativeness, get forces and equilibria from U, and explain reference-level freedom.

Forward link: Topic 5 builds the two working potentials, gravity and spring; the gradient form returns for electric potential in electromagnetism.
