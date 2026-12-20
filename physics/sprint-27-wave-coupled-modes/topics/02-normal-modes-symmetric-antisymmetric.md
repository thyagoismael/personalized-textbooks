# 2. Normal Modes: Symmetric and Antisymmetric Motion

Take the two coupled pendulums and start them carefully. Push both bobs the same distance in the same direction and release together: they swing in unison forever, the coupling spring never stretches, and the pair behaves like one pendulum. Now pull them equal distances in opposite directions and release: they swing mirror-fashion, toward and away from each other, the spring stretching and compressing twice as much as either bob moves, and the rhythm is slightly faster. These two choreographed motions are the **normal modes** of the system. The central claim of this sprint: *every* motion of the coupled pair, including the messy energy swap of Topic 1, is exactly a sum of these two modes, each oscillating at its own fixed frequency, neither gaining nor losing energy to the other.

## Definitions

A **normal mode** is a motion in which every part of the system oscillates sinusoidally at the same frequency, with fixed relative amplitudes and phases, so the shape of the displacement pattern never changes — only its overall size and sign, following cos(ωt + φ). The pattern of relative amplitudes is the **mode shape** (or eigenvector, Topic 3); the frequency is the **normal frequency** (or eigenfrequency). A system with N degrees of freedom has exactly N normal modes. Here N = 2.

For two identical oscillators the modes are forced by symmetry. The **symmetric (in-phase) mode** has x₁ = x₂ at all times; mode shape (1, 1). The **antisymmetric (out-of-phase) mode** has x₁ = −x₂ at all times; mode shape (1, −1). "Symmetric" refers to swapping the two oscillators: the symmetric pattern is unchanged by the swap, the antisymmetric pattern flips sign. Whenever a system has a symmetry, its modes can be chosen to respect it, which is why guessing these two patterns works.

## Frequencies of the two modes

Symmetric mode: set x₁ = x₂ = x. The coupling term κ(x₁ − x₂) vanishes, and each equation becomes x'' + ω₀²x = 0. So

$$ \omega_s = \omega_0 $$

The coupling spring is a passenger. For the bench system ω_s = 10 rad/s, f_s = 1.59 Hz.

Antisymmetric mode: set x₁ = x, x₂ = −x. Then x₁ − x₂ = 2x, and the first equation becomes x'' + ω₀²x + 2κx = 0, so

$$ \omega_a = \sqrt{\omega_0^2 + 2\kappa} $$

The spring is stretched by twice the displacement, so it adds stiffness 2k_c to each mass. Bench system: ω_a = √(100 + 20) = √120 ≈ 10.95 rad/s, f_a ≈ 1.74 Hz. The **mode splitting** is Δω = ω_a − ω_s ≈ 0.95 rad/s. For weak coupling, expand the square root: ω_a ≈ ω₀(1 + κ/ω₀²), so Δω ≈ κ/ω₀ = 10/10 = 1.0 rad/s, close to the exact 0.95. Splitting measures coupling strength in frequency units: no coupling, no splitting, both modes degenerate at ω₀.

Note the ordering: antisymmetric is faster here because the coupling spring resists separation. With a different coupling geometry (for example masses linked so the spring stretches when they move together) the order can flip. What is general is that coupling splits the single frequency into two.

## Every motion is a sum of modes

Write the general motion as a superposition, with amplitudes A_s, A_a and phases φ_s, φ_a set by initial conditions:

$$x_1 = A_s \cos(\omega_s t + \varphi_s) + A_a \cos(\omega_a t + \varphi_a)$$
$$x_2 = A_s \cos(\omega_s t + \varphi_s) - A_a \cos(\omega_a t + \varphi_a)$$

The minus sign is the antisymmetric shape. This is not an approximation. The equations are linear, so sums of solutions are solutions, and with four constants (two amplitudes, two phases) we can match any initial positions and velocities — four numbers. Nothing else is needed, and nothing else is possible.

The clean way to extract mode content is to add and subtract the coordinates. Define the **normal coordinates**

$$q_s = (x_1 + x_2)/2, \qquad q_a = (x_1 - x_2)/2$$

Adding the two equations of motion, the coupling terms cancel: q_s'' + ω₀²q_s = 0. Subtracting them, coupling doubles: q_a'' + (ω₀² + 2κ)q_a = 0. In normal coordinates the system *decouples*: two independent simple harmonic oscillators, each solvable by the methods of the earlier sprints. That is the whole trick of normal modes — find coordinates in which a coupled problem falls apart into uncoupled ones. Then x₁ = q_s + q_a and x₂ = q_s − q_a rebuild the physical motion.

## Worked check 1: one mass displaced

Bench system, x₁(0) = 0.040 m, x₂(0) = 0, both released from rest. Then q_s(0) = 0.020 m and q_a(0) = 0.020 m, both with zero initial velocity, so q_s = 0.020 cos(10t) and q_a = 0.020 cos(10.95t). Hence

$$x_1 = 0.020[\cos(10t) + \cos(10.95t)], \quad x_2 = 0.020[\cos(10t) - \cos(10.95t)]$$

Check t = 0: x₁ = 0.040, x₂ = 0. Correct. Each mode carries half the initial displacement; neither mode alone looks like the starting condition, but their sum does. Topic 4 rewrites this with trig identities to expose the beats and the energy swap. Energy check: total initial energy is in springs: wall spring 1: (1/2)(50)(0.040)² = 0.040 J; coupling spring stretched 0.040: (1/2)(5)(0.040)² = 0.004 J; total 0.044 J. Mode energies (Topic 4) sum to the same; modes do not trade energy with each other, ever, in the undamped linear system.

## Worked check 2: pure modes from initial conditions

To excite only the symmetric mode, displace both masses equally: x₁(0) = x₂(0) = 0.030 m gives q_a(0) = 0, so q_a stays zero and both masses execute 0.030 cos(10t). To excite only the antisymmetric mode, x₁(0) = 0.030, x₂(0) = −0.030 gives q_s = 0 and x₁ = 0.030 cos(10.95t), x₂ = −0.030 cos(10.95t). Practical moral: how you start (or drive, Topic 6) a system selects which modes appear. A structure shaken symmetrically will not respond in its antisymmetric mode, no matter how hard you shake — a fact used both to protect buildings and to diagnose faults.

> **Misconception:** "The normal modes are the two pendulums, one mode each." No. Each mode involves *both* masses moving. A single mass displaced is not a mode; it is an equal mixture of both modes. Confusing coordinates (x₁, x₂) with modes (q_s, q_a) is the most common error in this subject, and it makes the energy swap look mysterious when it is only interference.

## What if the oscillators are not identical?

Symmetry guessing then fails: shapes are no longer exactly (1, 1) and (1, −1), and neither mode leaves the coupling spring unstretched. But modes still exist — two of them, with definite shapes and frequencies — and Topic 3's eigenvalue method finds them without guessing. The identical case is the training ground because symmetry makes the answer visible before the machinery arrives.

## Exercises

Calculation (solutions at the end):

1. Bench system: find ω_s, ω_a, f_s, f_a, Δω.
2. k_c reduced to 1.25 N/m. Find ω_a and Δω; compare Δω with κ/ω₀.
3. x₁(0) = 0.050, x₂(0) = 0.010 m, from rest. Find q_s(0), q_a(0), and write x₁(t), x₂(t).
4. x₁(0) = 0, x₂(0) = 0, but v₁(0) = 0.40 m/s, v₂(0) = 0. Find mode amplitudes (use q = A cos(ωt+φ), velocity amplitude Aω).
5. What initial displacements excite only the antisymmetric mode with amplitude 0.020 m? Only symmetric?
6. Pendulums L = 0.50 m, κ = 0.98 s⁻². Find ω_s, ω_a, Δω.
7. If k_c = 0, what are the modes and frequencies? Why is the mode shape then not unique?
8. In Worked check 1, find x₁ and x₂ at t = π/Δω ≈ 3.30 s approximately (use cos values roughly; state what you expect physically).

Essay:

1. Explain why a normal mode keeps its shape forever, and why a general motion does not keep any shape.
2. A bridge deck has a symmetric vertical mode and an antisymmetric twisting mode. Which one would a crowd jumping in unison across the whole deck excite, and which one did the wind excite at Tacoma Narrows (look up only the mode character, from memory of the sprint text is enough to reason)?
3. Why does the antisymmetric mode have the higher frequency for spring coupling, and describe a coupling arrangement where the symmetric mode would be faster.

### Solutions

1. ω_s = 10, ω_a = 10.95 rad/s; f_s = 1.59, f_a = 1.74 Hz; Δω = 0.95 rad/s.
2. κ = 2.5 s⁻². ω_a = √105 = 10.25 rad/s, Δω = 0.25 rad/s; κ/ω₀ = 0.25. Weak-coupling formula now accurate.
3. q_s(0) = 0.030, q_a(0) = 0.020 m. x₁ = 0.030 cos(10t) + 0.020 cos(10.95t); x₂ = 0.030 cos(10t) − 0.020 cos(10.95t).
4. q_s'(0) = q_a'(0) = 0.20 m/s. A_s = 0.20/10 = 0.020 m; A_a = 0.20/10.95 = 0.0183 m. q_s = 0.020 sin(10t), q_a = 0.0183 sin(10.95t).
5. Antisymmetric: x₁ = +0.020, x₂ = −0.020 m. Symmetric: both +0.020 m (or both −0.020).
6. ω_s = 4.43 rad/s. ω_a = √(19.62 + 1.96) = √21.58 = 4.65 rad/s. Δω = 0.22 rad/s.
7. Both frequencies equal ω₀ (degenerate). Any combination is also a mode at ω₀, so shapes are arbitrary; coupling is what selects (1,1) and (1,−1).
8. At t ≈ 3.30 s the two cosines are nearly opposite in phase for x₁: x₁ ≈ 0, x₂ ≈ −0.040 m (sign depends on exact phases). Energy has swapped to mass 2, as Topic 4 derives.

## Summary

A normal mode is a fixed-shape pattern oscillating at one frequency; two identical coupled oscillators have symmetric (1, 1) at ω₀ and antisymmetric (1, −1) at √(ω₀² + 2κ). Normal coordinates q_s, q_a decouple the equations, and any motion is a sum of the two modes. You can now decompose initial conditions into modes and predict the motion. Forward: Topic 3 turns this into the eigenvalue method, which works without symmetry and scales to many oscillators, structures, and molecules.
