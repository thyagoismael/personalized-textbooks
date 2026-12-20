# 5. Worked Systems: Pendulum, Atwood, Bead on Hoop

Templates are cheap; finished systems are the skill. This topic runs the full pipeline — coordinates, energies, Lagrangian, equations, solution or analysis, checks — on four systems: pendulum beyond small angles (energy method), Atwood with numbers and tension recovered afterwards, bead on a rotating hoop (rheonomic constraint, bifurcation), and block on movable wedge (coupled coordinates solved). Read with pencil: reproduce each algebra line before reading the next. If a line surprises you, that surprise is the lesson; mark it.

## Pendulum: energy and period beyond small angles

Equation θ'' + (g/a) sinθ = 0 has no elementary closed-form solution θ(t); that is normal, not failure. Energy gives speed as function of angle. E = (1/2)m a²θ'² − m g a cosθ = constant. Released from rest at θ₀: E = −m g a cosθ₀, so

$$\theta'^2 = (2g/a)(\cos\theta - \cos\theta_0)$$

Numbers: a = 1 m, θ₀ = 60° = 1.047 rad. At bottom θ = 0: θ'² = 2 × 9.81 × (1 − 0.5) = 9.81, θ' ≈ 3.13 rad/s, bob speed aθ' ≈ 3.13 m/s. Check by energy: drop height a(1 − cosθ₀) = 0.5 m, v = √(2 g h) = √(9.81) ≈ 3.13 m/s. Agreement required; disagreement means algebra error.

Period grows with amplitude: T ≈ 2π√(a/g) [1 + θ₀²/16 + 11θ₀⁴/3072 + …]. θ₀ = 60°: correction factor ≈ 1 + 1.096/16 + … ≈ 1.073, period ≈ 2.16 s versus 2.01 s small-angle. Clockmakers knew this in the 1600s: large swings keep worse time. Limit θ₀ → 180°: period → infinity; bob balanced inverted takes forever to fall, in ideal model. Phase portrait language: closed curves (oscillation) inside, open curves (continuous rotation) outside, separatrix between. If θ' at bottom exceeds 2√(g/a), bob loops over top. Threshold: E = +m g a (top, at rest) gives (1/2)m a²θ'² − m g a = m g a, θ' = 2√(g/a) ≈ 6.26 rad/s for a = 1 m, speed 6.26 m/s. Check via height: rising 2a = 2 m needs v² = 2g(2) = 39.2, v = 6.26. Consistent.

## Atwood: motion, then tension

m₁ = 5 kg, m₂ = 3 kg, from rest. q'' = [(5−3)/8] × 9.81 ≈ 2.45 m/s². After falling q = 2 m: speed v = √(2 q'' q) = √(2 × 2.45 × 2) ≈ 3.13 m/s. Energy check: ΔV = −(m₁−m₂)g q = −2 × 9.81 × 2 = −39.2 J; T = (1/2)(8)(3.13)² ≈ 39.2 J. Balanced.

Tension was eliminated; recover it now from Newton on one mass: m₁ descending, m₁g − T_tension = m₁q'', so T_tension = m₁(g − q'') = 5 × (9.81 − 2.45) ≈ 36.8 N. From m₂ side: T_tension − m₂g = m₂q'', T_tension = 3 × (9.81 + 2.45) ≈ 36.8 N. Same, as massless pulley requires. Compare weights: 49.1 N and 29.4 N; tension between them. If your tension exceeds heavier weight while it descends, sign error. Topic 6 systematises force recovery with multipliers; Newton on a part, after motion known, is often faster.

## Bead on rotating hoop: rheonomic constraint and bifurcation

Hoop radius R in vertical plane, rotating about vertical diameter at imposed constant angular rate Ω (motor holds Ω fixed). Bead mass m threaded on hoop, θ from downward vertical. Position: horizontal distance from axis R sinθ, height −R cosθ. Velocity has two perpendicular parts: along hoop Rθ', and carried around by rotation Ω × (R sinθ). So

$$T = (1/2)mR^2\theta'^2 + (1/2)m\Omega^2 R^2 \sin^2\theta, \qquad V = -mgR\cos\theta$$

$$L = (1/2)mR^2\theta'^2 + (1/2)m\Omega^2R^2\sin^2\theta + mgR\cos\theta$$

Equation: mR²θ'' − mΩ²R² sinθ cosθ + mgR sinθ = 0, i.e.

$$\theta'' = \sin\theta \, (\Omega^2 \cos\theta - g/R)$$

Equilibria: sinθ = 0 (θ = 0 bottom, θ = π top) or cosθ = g/(RΩ²), possible only if Ω² ≥ g/R. Numbers: R = 0.5 m, g/R = 19.62 s⁻², critical Ω_c = √(g/R) ≈ 4.43 rad/s (≈42 rpm). Below Ω_c, bead sits at bottom (stable). Above, bottom becomes unstable and two symmetric equilibria appear at ±θ_eq; at Ω = 6 rad/s, cosθ_eq = 19.62/36 = 0.545, θ_eq ≈ 57°. This pitchfork bifurcation is the same mathematics as a spinning governor, a centrifuge, and symmetry-breaking in many systems: control parameter Ω crosses threshold, symmetric state loses stability, asymmetric states take over. Energy E = T + V is not conserved (motor does work as bead moves outward, moment of inertia changes while Ω held fixed); conserved quantity here is Jacobi integral h = (1/2)mR²θ'² − (1/2)mΩ²R²sin²θ − mgR cosθ, i.e. T_along − T_rotation + V. You can verify dh/dt = 0 using equation of motion. Moral: rheonomic constraints change conservation laws; check, do not assume.

Effective potential view: define V_eff(θ) = −(1/2)mΩ²R²sin²θ − mgR cosθ, then equation is mR²θ'' = −dV_eff/dθ, and h = (1/2)mR²θ'² + V_eff. Equilibria at minima of V_eff; stability read from curvature. This reduction — one coordinate, effective potential, read equilibria and stability from graph — is a general tool, reused for orbits (Topic 7).

## Block on movable wedge: coupled solve

From Topic 4, equations: (M+m)X'' + m s'' cosα = 0 and m X'' cosα + m s'' = m g sinα. Solve: from first, X'' = −m s'' cosα/(M+m). Substitute: s'' [1 − m cos²α/(M+m)] = g sinα, so

$$s'' = g \sin\alpha \, (M+m)/(M + m\sin^2\alpha), \qquad X'' = -m g \sin\alpha\cos\alpha/(M+m\sin^2\alpha)$$

Checks: M → ∞ (fixed wedge): s'' → g sinα, X'' → 0. Correct. α = 90°: s'' = g(M+m)/(M+m) = g, X'' = 0. Correct, free fall. α small: s'' ≈ gα (for small α, sinα ≈ α) reduced slightly. Numbers: M = m = 1 kg, α = 30°: denominator M + m sin²α = 1.25; s'' = 9.81 × 0.5 × 2/1.25 ≈ 7.85 m/s² along slope; X'' = −9.81 × 0.5 × 0.866/1.25 ≈ −3.40 m/s² (wedge recoils opposite block's horizontal motion). Horizontal momentum conserved (p_X constant, Topic 7): check accelerations: (M+m)X'' + m s'' cosα = 2(−3.40) + 7.85 × 0.866 ≈ −6.80 + 6.80 = 0. Works. Note s'' exceeds g sinα = 4.91: wedge fleeing lets block fall faster along slope than on fixed wedge, while block's absolute acceleration remains physically bounded; compute components if sceptical: block horizontal accel X'' + s''cosα ≈ 3.40, vertical −s''sinα ≈ −3.92, magnitude ≈ 5.19 m/s², below g. Fine.

> **Misconception:** "If Lagrangian eliminated tension/normal force, those forces are gone or zero." They are present and often large; they simply do no work in allowed motion and are not needed to find motion. Recover them afterwards (Newton on a part, or multipliers Topic 6) when sizing rods, strings, bearings. Elimination is bookkeeping, not physics denial.

## Exercises

1. Pendulum a = 2 m released from rest at θ₀ = 90°. Find θ' and bob speed at bottom; period estimate with correction formula; threshold θ' at bottom for looping.
2. Atwood m₁ = 10 kg, m₂ = 6 kg, from rest, fall 3 m. Find acceleration, final speed, tension. Energy check.
3. Bead on rotating hoop R = 0.25 m. Critical Ω_c in rad/s and rpm. At Ω = 10 rad/s find θ_eq. At Ω = 5 rad/s, where is stable equilibrium?
4. Wedge M = 3 kg, m = 1 kg, α = 45°. Compute s'', X'', and block absolute acceleration components. Check horizontal momentum equation.
5. Pendulum with θ' at bottom = 1.5 × 2√(g/a) (well above looping threshold). Describe motion qualitatively; find θ' at top using energy, a = 1 m.
6. Double pendulum: write L (use Topic 2 result for T; V = −m g a cosθ₁ − m g a( cosθ₁ + cosθ₂) with datum pivot). Write equations in matrix-ish form or expanded; identify coupling terms. Do not solve.
7. Mass m slides on fixed incline α with kinetic friction coefficient μ_k. Use Q_s to write equation and s''. For α = 30°, μ_k = 0.2, compute s''. When does it not slide?
8. Bead on hoop not rotating (Ω = 0) but hoop plane vertical: reduce equations to pendulum form and state period small oscillations, R = 0.4 m.

## Solutions

1. θ'² = (2g/a)(cos0 − cos90°) = (9.81)(1) → θ' ≈ 3.13 rad/s; speed aθ' ≈ 6.26 m/s. Check drop height 2 m: v = √(2g·2) = 6.26. Period small-angle 2π√(2/9.81) ≈ 2.84 s; θ₀ = 1.571 rad, correction ≈ 1 + 2.467/16 + 11(6.088)/3072 ≈ 1.176, T ≈ 3.34 s. Looping threshold θ' = 2√(g/a) ≈ 4.43 rad/s at bottom.
2. q'' = (4/16)9.81 ≈ 2.45 m/s². v = √(2 × 2.45 × 3) ≈ 3.84 m/s. Tension = m₁(g − q'') = 10 × 7.36 ≈ 73.6 N; check m₂(g + q'') = 6 × 12.26 ≈ 73.6 N. ΔV = −4 × 9.81 × 3 ≈ −117.7 J; T = (1/2)(16)(3.84)² ≈ 117.9 J (rounding). Balanced.
3. Ω_c = √(9.81/0.25) = √39.24 ≈ 6.26 rad/s ≈ 59.8 rpm. Ω = 10: cosθ_eq = g/(RΩ²) = 9.81/(0.25 × 100) = 0.392, θ_eq ≈ 66.9°. Ω = 5 < Ω_c: stable at bottom θ = 0.
4. Denominator M + m sin²α = 3.5. s'' = 9.81 × 0.707 × 4/3.5 ≈ 7.92 m/s². X'' = −1 × 9.81 × 0.5/3.5 ≈ −1.40 m/s². Block accel: horizontal X'' + s''cosα ≈ −1.40 + 5.60 = 4.20; vertical −s''sinα ≈ −5.60 m/s². Momentum check: (M+m)X'' + m s''cosα = 4(−1.40) + 5.60 ≈ 0.
5. Continuous rotation, θ increases monotonically, speed varying. Energy: (1/2)m a²θ'_bottom² − m g a = (1/2)m a²θ'_top² + m g a. θ'_bottom = 3√(g/a) ≈ 9.39 rad/s (a = 1). Then θ'_top² = θ'_bottom² − 4g/a = 88.2 − 39.2 = 49.0, θ'_top ≈ 7.0 rad/s.
6. L = m a²θ₁'² + (1/2)m a²θ₂'² + m a²θ₁'θ₂'cos(θ₁−θ₂) + 2m g a cosθ₁ + m g a cosθ₂. Equations couple through cos(θ₁−θ₂) acceleration terms and sin(θ₁−θ₂)θ'² terms; e.g. θ₂ equation: (1/2)θ₂'' + (1/2)θ₁''cos(θ₁−θ₂) − (1/2)θ₁'² sin(θ₁−θ₂) + (g/2a) sinθ₂ = 0 after dividing 2m a² (forms vary by algebra route). No closed-form solution; chaotic at high energy (later node mech-chaos).
7. L = (1/2)m s'² + m g s sinα (V = −m g s sinα), Q_s = −μ_k m g cosα (opposing sliding down). Equation s'' = g(sinα − μ_k cosα). α = 30°, μ_k = 0.2: s'' = 9.81(0.5 − 0.173) ≈ 3.21 m/s². No slide if tanα ≤ μ_s (static); kinetic formula would give negative s'', signalling assumption of sliding direction wrong.
8. θ'' + (g/R)sinθ = 0, period 2π√(0.4/9.81) ≈ 1.27 s.

## Essay prompts

1. The rotating hoop's bottom equilibrium loses stability at Ω_c. Explain physically (centrifugal effect versus gravity restoring) and why motor holding Ω fixed matters for energy. Where else does pitchfork behaviour appear in engineering?
2. Pendulum period depends on amplitude; spring period (ideal) does not. Trace difference to potential shape (cosθ versus q²) and state consequence for clocks and for linearised control models.
3. "Solve the system" meant four different things in this topic (energy relation, constant acceleration, bifurcation analysis, coupled linear solve). Argue that recognising which kind of answer a system admits is part of mechanics competence, with examples.

## Summary

Full pipeline works: pendulum energy/period/thresholds, Atwood acceleration plus recovered tension, rotating hoop bifurcation at Ω_c = √(g/R) with effective potential, wedge coupled solve with momentum check. Constraint forces eliminated for motion, recovered afterwards for design.

What you can now do: carry a system from coordinates to interpreted motion with checks, recognise bifurcation and effective-potential structure, and recover constraint forces from known motion.

Forward link: Topic 6 makes force recovery systematic with Lagrange multipliers and handles constraints you choose not to eliminate (mech-lagrangian).
