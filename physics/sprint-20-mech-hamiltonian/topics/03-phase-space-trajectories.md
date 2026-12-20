# 3. Phase Space and Trajectories

Watch a pendulum in a workshop and you see an angle swinging. Plot instead two numbers against each other — angle θ horizontally, angular momentum p_θ vertically — and the swing becomes a closed loop, traced again and again. Small swings: small loop. Harder pushes: bigger loop. Push hard enough and the loop breaks open: the pendulum goes over the top and keeps rotating. That plot is a **phase portrait**, and the space it lives in is **phase space**. This topic makes the picture precise, because phase space is where Hamiltonian mechanics stops being algebra and becomes geometry — and where statistical mechanics and quantum mechanics later take up residence.

## Definitions

For a system with n coordinates qᵢ and momenta pᵢ, **phase space** is the 2n-dimensional space of all possible states (q₁, …, qₙ, p₁, …, pₙ). A single point in phase space is a complete instantaneous state: given H, Hamilton's equations determine how that point moves. The path it traces is its **trajectory** (or orbit in phase space — not to confuse with a spatial orbit). The assignment of a velocity vector (q̇, ṗ) to every point, given by Hamilton's equations, is the **phase flow**. A **phase portrait** is a drawing of representative trajectories, possible in full only for n = 1 (a plane), which is why one-dimensional examples carry the intuition.

Contrast with configuration space: the n-dimensional space of q alone. A pendulum's configuration space is a circle (θ modulo 2π); its phase space is a cylinder (θ around, p_θ along the axis). A particle in 3D: configuration space 3D, phase space 6D. Ten particles: 60D. The dimension is large, but the rules are the same as in the plane pictures.

## The oscillator: ellipses

H = p²/(2m) + (1/2)k x². A trajectory has constant H = E (no explicit time dependence), so it lies on the curve p²/(2m) + (1/2)k x² = E: an ellipse with semi-axes x_max = √(2E/k) and p_max = √(2mE). Direction of travel: at positive x with p = 0, ṗ = −k x < 0, so the point moves downward in p; the ellipse is traversed clockwise in the (x, p) plane. Period is the same for all ellipses (isochronous): T = 2π√(m/k), independent of E — a special property of the quadratic H, not a general law.

Area enclosed: π x_max p_max = π √(2E/k) √(2mE) = 2πE/ω, where ω = √(k/m). So area = 2πE/ω, or E = ω × (area/2π). The quantity J = area/(2π) = E/ω is called the **action variable**; Topic 6 develops it. Numbers: m = 0.50 kg, k = 200 N/m, ω = 20 rad/s, E = 1.0 J. x_max = √(2/200) = 0.10 m, p_max = √(1.0) = 1.0 kg·m/s, area = π × 0.10 × 1.0 ≈ 0.314 J·s, and 2πE/ω = 6.283/20 = 0.314 J·s. Check the units: area in phase space has units [q][p] = action, J·s. That unit returns with a vengeance in Topic 8: quantum mechanics counts states per area h in phase space.

## Fixed points and stability

A **fixed point** (equilibrium) is a phase-space point where q̇ = ṗ = 0: ∂H/∂p = 0 and ∂H/∂q = 0. For H = p²/(2m) + V(x), fixed points sit at p = 0 and V′(x) = 0 — bottoms, tops, and shelves of the potential. Near a potential minimum, trajectories are small closed loops around the fixed point: a **centre**, stable in the sense that nearby states stay nearby (but do not approach — no friction in Hamiltonian mechanics, so no spiralling in). Near a potential maximum, trajectories approach along some directions and flee along others: a **saddle**, unstable. The inverted oscillator of Topic 2 (H = p²/(2m) − (1/2)k x²) is the pure saddle: trajectories are hyperbolas p²/(2m) − (1/2)k x² = E.

Pendulum portrait, the classic: H = p_θ²/(2 m a²) − m g a cos θ. Fixed points at (θ = 0, p = 0) centre, and (θ = π, p = 0) saddle (pendulum balanced upside down). Trajectories with E < m g a are closed loops around the centre: oscillation. E > m g a: open wavy lines running across the cylinder: continuous rotation, p_θ never zero. The boundary curve E = m g a, passing through the saddle, is the **separatrix**: it separates two qualitatively different kinds of motion. Near the separatrix the period grows without bound — the pendulum lingers near the top. Any real system with a separatrix (orbits, Josephson junctions, trapped particles) shows this sensitivity: tiny energy changes flip the regime. Engineering translation: know where your separatrix is, and keep operating points away from it unless you intend to cross.

Worked check — pendulum numbers: m = 2.0 kg, a = 1.5 m. Separatrix energy E_sep = m g a = 29.4 J (with V = −m g a cos θ, zero of V at pivot height). Released from rest at θ = 170°, E = −29.4 cos(170°) ≈ 28.96 J < E_sep: oscillates, barely. Released from rest at exactly 180°: sits at the saddle in theory, falls either way in practice. Given p_θ at the bottom: rotation needs p²/(2 m a²) − m g a > m g a, i.e. p > 2 m a √(g a) = 2 × 2.0 × 1.5 × √(14.7) ≈ 23.0 kg·m²/s, i.e. θ̇ > 5.11 rad/s at the bottom. Check by energy: kinetic at bottom must exceed 2 m g a = 58.9 J; (1/2)m a² θ̇² = 2.25 θ̇² > 58.9 gives θ̇ > 5.11 rad/s. Same.

## Trajectories never cross (autonomous case)

If H has no explicit time dependence, the phase flow is a fixed vector field: each point has exactly one velocity vector. Two trajectories therefore cannot cross: at a crossing point they would need two different velocities. Equivalent statement: the state (q, p) determines the entire past and future. This is determinism drawn as geometry. Caveats: with explicit time dependence H(q, p, t), the vector field changes with time and projected trajectories can cross (the full state includes t). With friction, the system is not Hamiltonian at all: trajectories spiral into attractors and phase area shrinks — Topic 7 quantifies the Hamiltonian opposite.

Free particle portrait: H = p²/(2m), ẋ = p/m, ṗ = 0. Trajectories are horizontal lines p = constant, traversed at speed p/m. No fixed points except the line p = 0 (every point on it fixed: particle at rest anywhere). Contrast oscillator ellipses and saddle hyperbolas: the portrait's topology — closed loops, open lines, separatrices — is a fingerprint of the dynamics, readable before solving anything.

> **Misconception:** "Phase space is just a graph of position versus momentum, a plotting trick." For n = 1 it is drawable, but the concept is the state space itself: 2n dimensions, a flow defined by H, area/volume preservation (Topic 7), and the arena where ensembles live in statistical mechanics. The plot is a window; the space is the object. A related error: trajectories crossing in a portrait means chaos. In an autonomous Hamiltonian portrait they cannot cross at all; chaos (mech-chaos) needs at least n = 2, where trajectories wander in 4D without crossing, and 2D projections of them cross freely.

## Reading a portrait like an engineer

Given H(x, p) = p²/(2m) + V(x), sketch V, mark fixed points, draw level curves H = E. Closed curves around minima: bounded oscillation, period from the motion along the curve. Open curves: escape or rotation. Separatrix: regime boundary. Speed along a trajectory is not uniform: the point moves slowly near turning points (p ≈ 0) and fast at the bottom — dwell time is visible as crowding if you mark equal time steps. For a machine with a cyclic coordinate and a load, the same reading tells you whether it oscillates, stalls, or runs away, before any simulation. Simulation then refines numbers; the portrait supplies the qualitative truth that numbers must respect.

## Exercises

1. Oscillator m = 2.0 kg, k = 50 N/m, E = 4.0 J. Find x_max, p_max, enclosed area, period, and J = E/ω.
2. H = p²/(2m) + V(x) with V(x) = (1/4)β x⁴, β > 0 (quartic oscillator). Sketch/describe trajectories; find x_max and p_max in terms of E, β, m. Is the period independent of E? Argue by scaling: if x scales by λ, how do E and period scale?
3. Pendulum m = 0.50 kg, a = 0.80 m. Find E_sep, the bottom θ̇ needed for rotation, and classify: released from rest at 120°; at bottom with θ̇ = 6.0 rad/s.
4. Double-well V(x) = −(1/2)a x² + (1/4)b x⁴, a, b > 0. Find fixed points, classify centre/saddle, and describe trajectories for E below, equal to, and above V(0). Where is the separatrix?
5. Free particle m = 3.0 kg, p = 6.0 kg·m/s. Trajectory equation, ẋ, and time to cross from x = −10 m to x = +10 m. What is the phase portrait?
6. Inverted oscillator H = p²/2 − x²/2 (m = k = 1). Trajectories for E = 0: find the curves and the directions of motion. Why is E = 0 the separatrix?
7. A trajectory of the oscillator (m = 0.50, k = 200) passes through x = 0.06 m, p = 0.80 kg·m/s. Find E, x_max, p_max, and the phase area. Verify E two ways.
8. Two uncoupled oscillators (n = 2). Phase space dimension? Trajectories lie on what kind of surface (given both energies fixed)? Can two trajectories cross? What changes if a small coupling is added?

## Solutions

1. ω = √(50/2) = 5.0 rad/s. x_max = √(2E/k) = √(8/50) = 0.40 m. p_max = √(2mE) = √16 = 4.0 kg·m/s. Area = π × 0.40 × 4.0 ≈ 5.03 J·s = 2πE/ω = 25.13/5. T = 2π/5 ≈ 1.257 s. J = 4/5 = 0.80 J·s.
2. Level curves p²/(2m) + (1/4)β x⁴ = E: closed loops around origin, flatter top/bottom than ellipses. x_max = (4E/β)^(1/4), p_max = √(2mE). Scaling x → λx gives E → λ⁴E (potential-dominated scaling with p → λ²p to keep H homogeneous); time scales as x/ẋ with ẋ ~ p/m ~ λ², so period ~ λ/λ² = λ⁻¹ ~ E^(−1/4). Period decreases with energy; not isochronous. (Exponent: T ∝ E^(−1/4).)
3. E_sep = m g a = 0.5 × 9.81 × 0.8 ≈ 3.92 J. Rotation needs bottom kinetic > 2 m g a = 7.85 J: (1/2)(0.5)(0.64)θ̇² = 0.16 θ̇² > 7.85, θ̇ > 7.0 rad/s. Released at 120°: E = −3.92 cos120° = 1.96 J < E_sep, oscillates. θ̇ = 6.0 at bottom: kinetic 0.16 × 36 = 5.76 J, E = 5.76 − 3.92 = 1.84 J < E_sep, still oscillates (large amplitude). Both oscillate; neither rotates.
4. V′ = −a x + b x³ = x(b x² − a): fixed points x = 0 (V = 0, local max, saddle) and x = ±√(a/b) (minima, V_min = −a²/(4b), centres), all at p = 0. E < 0 (but > V_min): two separate families of closed loops, one in each well. E = 0: separatrix through the saddle at origin, figure-eight. E > 0: single large loops enclosing both wells; particle crosses between wells.
5. Horizontal line p = 6.0; ẋ = 2.0 m/s; crossing 20 m takes 10 s. Portrait: horizontal lines, rightward for p > 0, leftward for p < 0, fixed line p = 0.
6. E = 0 gives p² = x², p = ±x: two straight lines through origin. On p = x (x > 0): ẋ = p > 0, moves away from origin. On p = −x (x > 0): ẋ = −x < 0, approaches origin, reaching it only as t → ∞. These lines separate hyperbola families opening left-right (E < 0, turning points exist) from those opening up-down (E > 0, p never zero): hence separatrix.
7. E = p²/(2m) + (1/2)k x² = 0.64/1.0 + 100 × 0.0036 = 0.64 + 0.36 = 1.00 J. x_max = 0.10 m, p_max = 1.0 kg·m/s (as in text). Area = 2πE/ω = 0.314 J·s.
8. Dimension 4. Each Hᵢ fixed: trajectory lies on a 2D torus (product of two ellipses), winding with two frequencies. No crossing in 4D (autonomous flow). Small coupling: tori deform, some break into chaotic layers near resonances (KAM theory, mech-chaos); still no crossing in full 4D.

## Essay prompts

1. Explain the pendulum phase portrait to a shopkeeper: loops, open lines, separatrix, and why the period blows up near the separatrix. Use the words "regime boundary" and give numbers.
2. Trajectories cannot cross in an autonomous portrait. Prove it from determinism, then explain why friction (spirals into an attractor) does not contradict it, and what that says about friction and Hamiltonian structure.
3. Phase area has units of action. Why should that matter beyond bookkeeping? Preview: what would it mean for nature to count states per unit phase area?

## Summary

Phase space is the 2n-dimensional space of states (q, p); Hamilton's equations define a flow on it, and trajectories are its integral curves. For n = 1 portraits are drawable: oscillator ellipses (area 2πE/ω), pendulum loops and rotation lines split by a separatrix through the saddle, centres at potential minima, saddles at maxima. Autonomous trajectories never cross. Topology of the portrait classifies the motion before any solving.

What you can now do: construct and read phase portraits for H = p²/(2m) + V(x), locate fixed points and separatrices, compute phase areas, and classify oscillation versus rotation or escape by energy.

Forward link: Topic 4 introduces Poisson brackets, the algebra of functions on phase space; portraits return in mech-chaos and in statistical mechanics ensembles (mech-hamiltonian).
