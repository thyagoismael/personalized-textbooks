# 8. Rolling, slipping, and rigid-body problem solving

A bowling ball leaves the hand sliding, grips, and starts to roll; a car tyre under hard braking locks and slides; a sphere rolled up a ramp comes back down. Contact with a surface couples translation and rotation through friction, and the coupling is where students lose marks — friction pointing the "wrong" way, energy appearing or vanishing. This topic systematises rolling and slipping, then closes the sprint with a general problem-solving method for rigid bodies.

## 8.1 The contact point and the no-slip condition

For a round body of radius R rolling on a fixed surface, the contact point's velocity is v_contact = V_CM − ωR (signs set by direction). **Rolling without slipping** means v_contact = 0 instantaneously:

V_CM = ωR,   A_CM = αR.

The contact point is instantaneously at rest but accelerating (centripetal acceleration toward the CM). Because it is instantaneously at rest, static friction at that point does no work in the ideal model: it transfers energy between translation and rotation without dissipating any. That single fact explains rolling races, and confusing static with kinetic friction here is the classic error.

Dynamics: write M A = F_ext for the CM and τ_CM = I_CM α about the CM (planar case), plus the no-slip constraint. Three equations, unknowns A, α, and friction f. For a body with I_CM = c M R² rolling down an incline at angle θ: A = g sinθ/(1 + c), and required static friction f = [c/(1 + c)] M g sinθ, acting up the slope. Check the limits: c → 0 (mass at centre) gives A = g sinθ, free sliding, no friction needed. Hoop c = 1 gives A = (1/2) g sinθ. Solid sphere c = 2/5 gives A = (5/7) g sinθ. The no-slip condition needs μ_s ≥ f/N = [c/(1 + c)] tanθ; exceed the available μ_s and the body slips, changing the problem entirely.

Worked check. Solid sphere, θ = 30°: A = (5/7) × 9.8 × 0.5 = 3.5 m/s². Required μ_s ≥ (2/7) tan30° ≈ 0.165. On ice, μ_s ≈ 0.03, so the sphere would slip and slide with rotation lagging; on dry wood it rolls cleanly. Same sphere, same slope, different regime — identify the regime before writing equations.

> **Misconception:** "Friction always opposes motion, so it points backward on a rolling wheel, and rolling wastes energy through friction." Friction opposes slipping at the contact, not motion of the CM. A driven car wheel has friction pointing forward — it is what accelerates the car. A ball rolling down a slope has friction up the slope, slowing translation while spinning the ball up, dissipating nothing ideally. Real rolling resistance comes from deformation of tyre and road, a different mechanism, modelled separately.

## 8.2 Slipping: kinetic friction drives the system to rolling

When slipping occurs, kinetic friction has fixed magnitude μ_k N, direction opposing the slip velocity u = V_CM − ωR. It decelerates translation and accelerates rotation (or the reverse) until u reaches zero, after which static friction takes over and rolling persists, if the surface can hold it. Energy is dissipated during slipping at rate f_k |u|; audit it.

Worked check. A solid sphere is thrown sliding: V₀ = 7.0 m/s, ω₀ = 0, μ_k = 0.20 on a horizontal floor. Friction f = μ_k M g backward: A = −μ_k g = −1.96 m/s². Torque about CM: fR = Iα, α = μ_k M g R/((2/5) M R²) = (5/2) μ_k g/R. Slip u = V − ωR decreases at rate μ_k g + (5/2) μ_k g = (7/2) μ_k g = 6.86 m/s². Time to grip: t = 7.0/6.86 ≈ 1.02 s. Final V = 7.0 − 1.96 × 1.02 ≈ 5.0 m/s, and ωR = 5.0 m/s, rolling. Note V_final = (5/7) V₀, independent of μ_k: friction strength sets how long and how far, not the final state. Energy: initial K = (1/2) M (49). Final K = (1/2) M (25) + (1/2)(2/5 M R²)(25/R²) = (1/2) M (25 + 10) = (1/2) M (35). Lost fraction 14/49 ≈ 29%, as heat at the contact. Angular momentum about the contact point is conserved during slipping (friction and normal act at that point, gravity's torque about it is balanced in the horizontal case by the normal shift — in the standard treatment, L about a fixed point on the ground along the path is the clean conserved quantity; verify assumptions before using it on slopes).

Backspin is the same physics with signs flipped: a ball thrown with ωR greater than V has u negative, friction acts forward, V increases while spin decreases, until rolling. Bowlers and tennis players exploit this; the equations do not care about the sport.

## 8.3 Instantaneous axis and energy methods

Rolling without slipping can be viewed as pure rotation about the contact point at each instant, with I_contact = I_CM + M R² by parallel axis. Then K = (1/2) I_contact ω², which reproduces König's split. Torque about the contact point, τ_contact = I_contact α, is valid for rolling without slipping on a fixed surface in the standard cases, but the contact point is accelerating, so this shortcut has conditions; the CM equations never lie. Use the shortcut to check, the CM method to derive.

Energy methods are fastest when only speeds are asked and no slipping dissipation occurs: M g h = (1/2) M V² (1 + c). With slipping, use dynamics or angular momentum about the contact, then audit energy loss. Choosing the method by what is asked — forces need dynamics, speeds may allow energy — saves half the algebra in examinations and design alike.

## 8.4 A general method for rigid-body problems

Close the sprint with a checklist that covers every topic. (1) Model: rigid? Which point — CM, fixed pivot, contact? Principal axes known? (2) Regime: rolling or slipping, torque-free or driven, fast top or slow, stable or intermediate axis? (3) Conserved quantities: L vector, one component, K, none — with reasons. (4) Equations: M A = F_ext, τ = dL/dt or Euler's equations, constraints such as V = ωR. Count equations against unknowns. (5) Solve, then check: units, limiting cases (c → 0, I₁ = I₂, ω → 0), conservation audits, sign sanity. (6) State the physical conclusion in words: which way friction points, whether it flips, how fast it precesses.

Worked check, mixed problem. A hoop (c = 1) and a solid disc (c = 1/2), same M and R, roll without slipping down a slope dropping h = 2.0 m. Energy: V = √(2gh/(1 + c)). Disc: √(2 × 9.8 × 2.0/1.5) = √26.1 ≈ 5.1 m/s. Hoop: √(39.2/2) = √19.6 ≈ 4.4 m/s. Mass and radius cancel; only shape factor c matters. If the slope were icy and both slipped, the race changes character completely — regime first, formulas second.

This method, plus the tensor machinery, is the working core of vehicle dynamics, robotics, spacecraft attitude, and machinery design. The sprint's arc: split translation from rotation (Topic 1), describe rotational inertia fully (Topics 2–3), respect the vector geometry of L and K (Topic 4), write the equations in the body frame (Topic 5), read off precession and instability (Topic 6), add gravity and instruments (Topic 7), and handle contact (Topic 8). That is rigid-body dynamics.

## Exercises — calculation

1. A disc c = 1/2 rolls without slipping down a 20° slope. Find A_CM and minimum μ_s.
2. A hoop rolls without slipping at V = 4.0 m/s, R = 0.50 m. Find ω and K per unit mass.
3. Solid sphere thrown sliding at V₀ = 10 m/s, ω₀ = 0, μ_k = 0.15. Find time to grip, final V, and fraction of K lost.
4. A ball with backspin: V₀ = 3.0 m/s, ω₀R = −6.0 m/s (backspin), solid sphere, μ_k = 0.20. Find final rolling V. (Slip u₀ = V₀ − ω₀R = 9.0 m/s.)
5. Cylinder c = 1/2, M = 10 kg, R = 0.30 m, rolling without slipping, is accelerated by a horizontal force at its axle. Find friction direction qualitatively and A if F = 60 N. (Equations: F + f = MA with sign care; friction torque about CM spins it up.)
6. A sphere rolls without slipping up a slope, initial V = 7.0 m/s. How high does the CM rise before stopping?
7. Required μ_s for a hoop rolling without slipping down a 35° slope.
8. A rolling body's c = 0.40. It drops h = 1.4 m rolling without slipping. Find final V.

## Exercises — essay

1. Static friction makes rolling possible yet dissipates no energy ideally, while kinetic friction during slipping dissipates plenty. Explain both, with the contact point's velocity at the centre of the argument.
2. A driven wheel's friction points forward; a braking wheel's points backward; a freely rolling ball on a slope has friction up the slope. Unify these with one rule.
3. Take the checklist of Section 8.4 and apply it in words to a satellite that must be spun up for stability: model, regime, conserved quantities, equations, checks.

## Solutions

1. A = g sin20°/1.5 = 9.8 × 0.342/1.5 ≈ 2.24 m/s². μ_s ≥ [c/(1 + c)] tanθ = (1/3) tan20° ≈ 0.121.
2. ω = V/R = 8.0 rad/s. K/M = (1/2)V²(1 + c) = 0.5 × 16 × 2 = 16 J/kg.
3. Slip decays at (7/2)μ_k g = 3.5 × 0.15 × 9.8 ≈ 5.15 m/s². t = 10/5.15 ≈ 1.94 s. V_final = (5/7) × 10 ≈ 7.14 m/s. K lost fraction 2/7 ≈ 29%, as in Section 8.2.
4. Friction opposes slip: u₀ positive, so friction backward, V decreases, ωR increases toward V. Conserved L about contact gives V_final = [V₀ + c ω₀R]/(1 + c) with c = 2/5: [3.0 + 0.4 × (−6.0)]/1.4 = (3.0 − 2.4)/1.4 ≈ 0.43 m/s. Strong backspin nearly stops the ball before rolling forward slowly.
5. Let f act backward (negative if forward is positive): F − f = M A; torque about CM from friction: fR = Iα = cMR²(A/R), so f = cMA = 0.5 × 10 × A = 5A. Then 60 − 5A = 10A, A = 4.0 m/s², f = 20 N backward. Axle force must also spin the cylinder up via friction.
6. Mgh = (1/2)MV²(1 + 2/5) = 0.7 MV². h = 0.7 × 49/9.8 = 3.5 m.
7. μ_s ≥ [1/2] tan35° ≈ 0.35.
8. V = √(2 × 9.8 × 1.4/1.4) = √19.6 ≈ 4.43 m/s.

## Summary

Rolling without slipping means V = ωR with an instantaneously stationary contact point; static friction transfers energy without dissipating it, and incline acceleration is g sinθ/(1 + c). Slipping under kinetic friction decays at a computable rate until grip, dissipating energy, with final states often independent of μ_k. A six-step checklist — model, regime, conservation, equations, checks, conclusion — organises all rigid-body problems.

**What you can now do:** decide rolling versus slipping, compute accelerations, friction requirements, grip times and energy losses, and run the full rigid-body method on mixed problems.

**Forward:** mech-noninertial-frames extends the rotating-frame derivative to Coriolis and centrifugal effects. Vehicle dynamics, robotics, and spacecraft attitude all build directly on this sprint.
