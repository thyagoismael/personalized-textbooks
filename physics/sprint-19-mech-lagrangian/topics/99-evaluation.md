# Evaluation — PHYS-019 Lagrangian Mechanics

This evaluation is the only part of the sprint fed back into the system. Your answers are used to find gaps and adapt future material; they are not a verdict on you. A wrong answer is data. Work alone, without looking back at the topics if you can; if you do look something up, say so next to that question — that is useful data too, not cheating. Show coordinates chosen, T, V, L, partial derivatives, and checks (units, limiting cases). Partial answers with correct setup are worth more than a bare final number.

When you submit, tell Muse the sprint UUID from the cover (scan the QR code on this section to copy it exactly), then give your answers numbered as below.

Notation: prime means d/dt. Use g = 9.81 m/s². Angles in radians in formulas.

## Calculation questions

1. Count degrees of freedom and choose generalised coordinates: (a) planar double pendulum; (b) block on movable wedge; (c) spherical pendulum (rod length a, mass free in 3D); (d) two masses over pulley with inextensible string. For (b), write block position in terms of your coordinates.
2. Pendulum m = 0.40 kg, rod a = 0.80 m, θ from downward vertical. Write T, V (state datum), L. Derive equation of motion and small-oscillation period. Released from rest at θ₀ = 50°, find bob speed at bottom and tension at bottom.
3. Atwood m₁ = 7 kg, m₂ = 3 kg, pulley moment of inertia I = 0.020 kg·m², radius R = 0.10 m, no slip. Derive acceleration including pulley, compute it, and compare with massless-pulley value. Find tension on each side (they differ now) using Newton on each mass.
4. Particle in polar coordinates, central potential V(r) = −μ m/r, μ = 3.984×10¹⁴ m³/s², m = 500 kg. Write L, identify cyclic coordinate and conserved p. For circular orbit r = 8.0×10⁶ m, find speed, period, p_θ, and verify effective-potential minimum condition.
5. Free particle m = 2 kg must go from x = 0 at t = 0 to x = 6 m at t = 3 s. Compute action S for constant-speed path and for path x = (2/3)t². State which path nature takes and why, in stationary-action language.
6. Mass m = 1.5 kg on spring k = 240 N/m, viscous friction coefficient c = 3.0 N·s/m, horizontal. Write L and generalised force Q, derive equation, compute natural frequency (rad/s and Hz), and state damping regime by comparing c with critical value.
7. Bead on rotating hoop R = 0.40 m, imposed Ω. Write T, V, L, equation of motion. Find critical Ω_c (rad/s and rpm). At Ω = 8.0 rad/s find equilibrium angle(s) and state stability of θ = 0. Is mechanical energy E = T + V conserved? What quantity is?
8. Block m = 2 kg on movable wedge M = 4 kg, α = 30°, frictionless, released from rest. Derive or state s'' and X'' with derivation from equations or conservation laws. After block slides s = 1.5 m, find s' and X' using conservation laws. Check horizontal momentum.
9. Pendulum tension via multipliers: coordinates x, y, constraint x² + y² = a². Set up multiplier equations (state sign convention), derive tension formula T_tension = m g cosθ + m v²/a or equivalent, and evaluate for m = 1 kg, a = 1 m, θ = 0, v = 4.0 m/s.
10. Spherical pendulum: T = (1/2)m a²(θ'² + sin²θ φ'²), V = −m g a cosθ, a = 1.2 m. Write L, cyclic coordinate, conserved p_φ, effective potential for θ. For conical motion at θ = 40°, find required φ' and period of revolution.
11. L = (1/2)m(x'² + y'²) − (1/2)k(x − y)², m = 1 kg, k = 50 N/m. Find symmetry direction and conserved quantity, derive equations, find oscillation frequency of separation coordinate r = x − y, and describe centre motion.
12. Double pendulum equal m = 0.5 kg, a = 0.6 m: write T, V, L (you may quote cross-term structure from memory of derivation, but show positions and differentiation steps). Identify any cyclic coordinates. Estimate small-oscillation frequencies if you can (normal modes ω² = (g/a)(2 ± √2)); compute both frequencies in Hz and state which mode is in-phase.

## Essay questions

1. Explain to a shopkeeper why describing a pendulum by one angle, writing L = T − V, and applying one template equation beats force diagrams with tension — and what you must do afterwards if you need to size the rod. Include where constraint forces went.
2. Stationary action without teleology: what is varied, what is fixed, how local equation emerges, why "least" is wrong word, and why L = T − V sign is experimental fact. Use free-particle or falling-particle example with numbers.
3. Noether: map translation, rotation, time-translation symmetries to conserved quantities, with one system each where symmetry holds and one where it is broken/driven. Explain rotating hoop energy non-conservation without claiming Noether fails.
4. Eliminate constraints versus Lagrange multipliers versus Newton components: decision criteria, unknowns counted, information hidden by each, and one engineering context (mechanism simulation, bearing loads, contact check) where multipliers win despite extra algebra.

## Self-report

Answer briefly and honestly; this adapts the next sprint.

1. Which topic was hardest, and at exactly what step did you get stuck?
2. Which exercises did you skip, and why: too hard, too tedious, already obvious, ran out of time?
3. Rate your confidence 1–5 on: choosing coordinates; writing T and V; action concept; Euler–Lagrange partials; worked systems; multipliers; cyclic coordinates/effective potential; Noether symmetries.
4. Did any explanation rely on a prerequisite you did not actually have (chain rule, partial derivatives, energy, angular momentum, ODEs)? Name the specific gap.
5. How long did the sprint take, in how many sittings, roughly?
