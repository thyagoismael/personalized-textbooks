# 3. The Lagrangian and Action (Introduction)

A ball thrown across a yard follows a parabola. Among all curves from launch point to landing point in the same flight time — straight line, high lob, low skim — nature picks one. The Lagrangian formulation says the picked curve is the one that makes a certain accumulated quantity, the action, stationary: small wiggles of the path do not change it to first order. That sounds like philosophy; it is actually a computing machine. Define L = T − V, integrate over time to get action, demand stationarity, and equations of motion fall out (Topic 4). This topic defines the objects carefully and tests them on numbers, so Topic 4 is derivation, not magic.

## Definitions

The **Lagrangian** of a system is

$$L(q, q', t) = T - V$$

kinetic minus potential energy, expressed in generalised coordinates. Units: joules. L is a function of positions q, velocities q', and possibly time t explicitly (if constraints move or potentials change with time). For the pendulum: L = (1/2)m a²θ'² + m g a cosθ. For a free particle in Cartesian: L = (1/2)m(x'² + y'² + z'²). For polar central force: L = (1/2)m(r'² + r²θ'²) − V(r).

The **action** S for a particular path q(t) between times t₁ and t₂ is

$$S = \int_{t_1}^{t_2} L \, dt$$

Units: joule-seconds. A "path" here means a complete proposed history: q as a function of t over the whole interval, with fixed endpoints q(t₁) and q(t₂). Different proposed histories give different S values. The **principle of stationary action** (Hamilton's principle) states: the actual motion, among all paths with the same endpoints and same time interval, makes S stationary — its first-order change under small path variations is zero. "Stationary" is not always "minimum": for long intervals or some systems the true path is a saddle point of S. Older books say "least action"; that is often wrong, and this sprint will say stationary.

## Why T − V, not T + V

Total energy E = T + V is conserved (for scleronomic conservative systems) but is not the Lagrangian. The minus sign is what makes stationarity produce Newton's second law rather than its opposite. Quick test with a falling particle, q = y (height), T = (1/2)m y'², V = m g y, L = (1/2)m y'² − m g y. Topic 4's equation gives m y'' = −m g: falls down. With L = T + V it would give m y'' = +m g: falls up. Nature's sign is the minus. There is deeper structure (L is related to momentum and energy by a Legendre transform, next sprint mech-hamiltonian), but for now: L = T − V, memorise it, check signs against gravity every time.

## Worked example: action for two proposed paths

Free particle, m = 2 kg, must go from x = 0 at t = 0 to x = 4 m at t = 2 s. L = (1/2)m x'² = x'² (joules, with x' in m/s).

Path A, constant speed: x = 2t, x' = 2, L = 4 J throughout, S = 4 × 2 = 8 J·s.
Path B, hurry then wait: x' = 4 for first second (reach 4 m), x' = 0 for second. L = 16 then 0, S = 16 × 1 + 0 = 16 J·s.
Path C, smooth wiggle: x = 2t + 0.5 sin(πt). Endpoints: t = 0 gives 0; t = 2 gives 4 + 0.5 sin(2π) = 4. Good. x' = 2 + 0.5π cos(πt). S = ∫₀² [2 + (π/2)cos(πt)]² dt = ∫₀² [4 + 2π cos(πt) + (π²/4)cos²(πt)] dt. Middle term integrates to zero over full periods; cos² averages 1/2 over 2 s, contributing (π²/4)(1) ≈ 2.47. S ≈ 8 + 2.47 = 10.47 J·s.

Constant speed wins (smallest S here), matching Newton: no force, constant velocity. The wiggle cost extra action at second order in wiggle size — note the linear term vanished. That vanishing of first-order change is stationarity, seen numerically. Halve the wiggle amplitude and the excess S quarters: 0.62 J·s. First-order zero, second-order positive: a minimum in this case.

Check units and scale: S = 8 J·s for a 2 kg mass moving 2 m/s for 2 s. Action has the same units as angular momentum (kg·m²/s) and as Planck's constant h = 6.626×10⁻³⁴ J·s. Macroscopic actions are astronomically larger than h, which is why stationary-action paths look unique and deterministic in daily life; quantum mechanics sums over paths with phases S/h, and only near-stationary paths reinforce when S much larger than h in magnitude — stated here as orientation, not used in this sprint. (Avoid the symbol for "much greater" in your own notes if your font lacks it; write the words.)

## What L can depend on

L(q, q', t): dependence on q' comes through T; on q through T's geometry factors and V; explicit t through moving constraints or time-dependent potentials. L never depends on q'' in standard mechanics. That restriction is what makes equations of motion second-order: positions and velocities now determine accelerations, matching Newton's structure and the need for initial q and q'.

Adding a total time derivative to L, L → L + dF(q,t)/dt, changes S only by endpoint terms F(q₂,t₂) − F(q₁,t₁), identical for all paths with fixed endpoints, so stationarity and equations of motion are unchanged. Lagrangians are therefore not unique. Adding a constant to V (hence subtracting it from L) is the simplest case. This freedom is useful (simplify algebra) and later becomes gauge freedom in electromagnetism; here, just do not be alarmed if two correct solutions have different L.

## Scope and limits

Standard L = T − V covers conservative forces and ideal constraints. Friction and other non-conservative forces are added via generalised forces in Topic 4, or via dissipation functions in advanced treatments. Velocity-dependent potentials exist (charged particle in magnetic field: L includes a term q_charge v·A) — real, important, and beyond this sprint; the pattern L = T − V is the entry point, not the whole theory. Also note: stationary action with fixed endpoints and fixed time interval is a boundary-value statement, while Newton gives an initial-value statement (q and q' now, predict future). They are equivalent for standard systems; the action view pays off in symmetries (Topic 8), constraints, and extensions to fields and quantum theory, where "force" stops being the basic concept.

> **Misconception:** "The particle tries all paths and chooses the least action, like it knows the future." No teleology is needed. Stationarity is mathematically equivalent to a local differential equation (Topic 4) that only uses present q and q'. The path picture is a compact encoding of local law, valuable because symmetries of L become conservation laws, not because particles plan.

## Exercises

1. Write L for: (a) mass on horizontal spring, q = extension; (b) Atwood machine m₁, m₂, q = y₁; (c) pendulum a, m, θ from vertical. State datum choices.
2. Free particle m = 1 kg from x = 0 to x = 3 m in 3 s. Compute S for constant-speed path and for path x = t²/3 (check endpoints). Which is smaller?
3. Falling particle L = (1/2)m y'² − m g y. If someone writes L = (1/2)m y'² + m g y, what motion would stationarity give (use Topic 4 preview: m y'' = ∂L/∂y for this form)? Why is that absurd?
4. Pendulum m = 0.5 kg, a = 1 m, momentarily θ = 0.2 rad, θ' = 1.5 rad/s. Compute T, V (datum pivot height), L, and E = T + V. Which of L, E is conserved as it swings (ideal, fixed pivot)?
5. Show S has units kg·m²/s. Compare action of a 70 kg person walking 1.4 m/s for 10 s (estimate L ≈ T) with h = 6.626×10⁻³⁴ J·s: ratio?
6. L and L + dF/dt with F = c q (c constant) give same equations. Compute dF/dt in terms of q'. For free particle L = (1/2)m q'², write new L and identify what changed: momentum-like quantity ∂L/∂q' shifts by c. Why does motion not change?
7. A system has L = (1/2)m q'² − (1/2)k q² + A cos(Ωt) q (driven oscillator, schematic). Which dependencies (q, q', t) are present? Is energy conserved? Why?
8. Path wiggle test: free particle, endpoints fixed, path x = v t + ε sin(2πt/T) over interval T. Show excess action over straight path is proportional to ε², and compute coefficient in terms of m, T. (Integrate.)

## Solutions

1. (a) L = (1/2)m q'² − (1/2)k q². (b) L = (1/2)(m₁+m₂)q'² + (m₁−m₂)g q (constant dropped; V = −(m₁−m₂)g q). (c) L = (1/2)m a²θ'² + m g a cosθ (V datum pivot height).
2. Constant speed 1 m/s: L = 0.5 J, S = 1.5 J·s. x = t²/3: x' = 2t/3, at t = 3, x = 3 correct. L = (1/2)(4t²/9) = 2t²/9. S = ∫₀³ 2t²/9 dt = (2/27)(27) = 2.0 J·s. Constant speed smaller, as Newton requires.
3. ∂L/∂y = +m g, giving m y'' = +m g, upward acceleration with no upward force. Absurd; sign of V in L is fixed by experiment.
4. T = (1/2)(0.5)(1)(2.25) = 0.5625 J. V = −m g a cosθ = −0.5 × 9.81 × cos(0.2) ≈ −4.81 J. L = T − V ≈ 5.37 J. E = T + V ≈ −4.24 J. E conserved; L varies as T and V trade.
5. [L] = J = kg·m²/s²; times s gives kg·m²/s. Walking: T ≈ (1/2)(70)(1.96) ≈ 68.6 J; S ≈ 686 J·s over 10 s. Ratio to h ≈ 686 / 6.626×10⁻³⁴ ≈ 1.0×10³⁶. Enormous; classical determinism regime.
6. dF/dt = c q'. New L = (1/2)m q'² + c q'. ∂L/∂q' = m q' + c, shifted. Equation (Topic 4): d/dt(m q' + c) − 0 = m q'' = 0, unchanged because c is constant. Endpoint term c(q₂ − q₁) same for all paths.
7. Depends on q (spring + drive), q' (kinetic), and t explicitly (drive). Energy not conserved: external agent does work through time-dependent term.
8. x' = v + ε(2π/T)cos(2πt/T). L = (1/2)m[v² + 2vε(2π/T)cos + ε²(2π/T)²cos²]. Linear term integrates to zero over full period. Excess S = (1/2)m ε²(2π/T)² × (T/2) = π² m ε² / T. Proportional to ε²; no linear term: stationarity verified.

## Essay prompts

1. Explain stationary action to a shopkeeper without teleology: what is compared, what is fixed, and how a local law (acceleration now) encodes the same content.
2. "Least action" versus "stationary action": why does the distinction matter, and what would go wrong conceptually if every true path had to be a global minimum?
3. Lagrangians are not unique (add dF/dt). Does that undermine L as a physical quantity? Compare with potential-energy datum freedom and with gauge ideas if you know them.

## Summary

L = T − V in generalised coordinates; action S = ∫ L dt over a proposed path with fixed endpoints and interval; true motion makes S stationary. L depends on q, q', possibly t, not q''. Sign of V is experimentally fixed. Adding total derivatives or constants changes nothing physical.

What you can now do: write L for standard systems, compute action for proposed paths, verify stationarity numerically in simple cases, and state scope and limits of the principle.

Forward link: Topic 4 derives Euler–Lagrange equations from stationarity — the working tool for the rest of the sprint (mech-lagrangian; action principles return in mech-hamiltonian and field theory).
