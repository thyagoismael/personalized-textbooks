# 5. Euler's equations

A satellite in orbit, engines off, slowly tumbling: no torque, yet its spin components along its own axes change continuously, trading among themselves in a pattern that repeats. Nothing pushes it. The explanation is that the axes themselves rotate, so a constant vector L has changing components in the body frame. Euler's equations are the bookkeeping that handles this honestly. They are three coupled first-order equations, and nearly everything in the rest of this sprint — precession, flipping, gyroscopes — is read off from them.

## 5.1 The rotating-frame derivative

For any vector A, its rate of change in an inertial frame relates to its rate of change in a frame rotating with angular velocity ω by

(dA/dt)_inertial = (dA/dt)_body + ω × A.

The extra term exists because the body axes themselves swing around: even a vector frozen into the body changes direction in space at rate ω × A. This one formula is the engine of the topic. It applies to L, to ω itself (giving angular acceleration components), to position vectors of points fixed in the body, and later to winds and currents in non-inertial frames (mech-noninertial-frames), where the same ω × structure produces Coriolis terms.

Apply it to L with τ = (dL/dt)_inertial:

τ = (dL/dt)_body + ω × L.

Now choose body axes along the principal axes. Then L = (I₁ω₁, I₂ω₂, I₃ω₃) with constant Iᵢ, so (dL/dt)_body = (I₁ω̇₁, I₂ω̇₂, I₃ω̇₃). The cross product ω × L has components like ω₂L₃ − ω₃L₂ = (I₃ − I₂)ω₂ω₃. Assembling:

I₁ω̇₁ + (I₃ − I₂)ω₂ω₃ = τ₁
I₂ω̇₂ + (I₁ − I₃)ω₃ω₁ = τ₂
I₃ω̇₃ + (I₂ − I₁)ω₁ω₂ = τ₃

These are **Euler's equations** for rigid-body rotation about the CM (or a fixed point), with τ the external torque components in the body frame. Note the cyclic pattern: each equation's nonlinear term involves the other two components and the difference of the other two moments. If you misremember a sign, re-derive from ω × L in thirty seconds rather than guessing; the derivation is short enough to be the memory aid.

> **Misconception:** "Torque-free means ω̇ = 0, constant spin." Torque-free means L is constant as a vector in space. The components ωᵢ in the rotating body frame generally change, because the frame moves under the fixed L. Only for spin exactly about a principal axis (or a spherical top) is ω constant in both frames. Confusing "L constant" with "ω constant" makes torque-free precession and the intermediate-axis flip look impossible; they are, in fact, mandatory.

## 5.2 Reading the equations: coupling, steady spins, checks

The nonlinear terms couple the components: ω₁ changes only if both ω₂ and ω₃ are nonzero and I₂ ≠ I₃. Immediate consequences. Spin exactly about one principal axis, say ω = (Ω, 0, 0): every product term vanishes, ω̇ = 0 with no torque. Steady rotation about any principal axis is an exact solution — stability is a separate question, settled in Topic 6. For a spherical top, I₁ = I₂ = I₃, all difference terms vanish and τ = Iω̇ componentwise: the simple fixed-axis behaviour in every direction. For a symmetric top, I₁ = I₂, the third equation gives ω̇₃ = τ₃/I₃; torque-free, the spin component along the symmetry axis is constant, a fact Topic 6 exploits.

Two conservation checks validate any solution or simulation. Torque-free, K = (1/2)Σ Iᵢωᵢ² must stay constant: multiply each Euler equation by ωᵢ and add; the nonlinear terms cancel in pairs. Also L² = Σ Iᵢ²ωᵢ² must stay constant: multiply by Iᵢωᵢ and add; again cancellation. If a numerical integration of Euler's equations drifts in K or L², the integrator or the equations are wrong. Engineers simulating spacecraft attitude run exactly these monitors.

Worked check. Moments (2, 3, 6) kg·m², torque-free, instant ω = (1, 2, 0.5) rad/s. Then ω̇₁ = (I₂ − I₃)ω₂ω₃/I₁ = (3 − 6)(2)(0.5)/2 = −1.5 rad/s². ω̇₂ = (I₃ − I₁)ω₃ω₁/I₂ = (6 − 2)(0.5)(1)/3 ≈ 0.67 rad/s². ω̇₃ = (I₁ − I₂)ω₁ω₂/I₃ = (2 − 3)(1)(2)/6 ≈ −0.33 rad/s². Check energy: dK/dt = Σ Iᵢωᵢω̇ᵢ = 2(1)(−1.5) + 3(2)(0.67) + 6(0.5)(−0.33) = −3 + 4 − 1 = 0. The components trade spin while K holds, as required. No torque, plenty of angular acceleration — the headline result of this topic.

## 5.3 With torque: what changes, what does not

With external torque, resolve τ into body components at each instant; the equations are unchanged in form. A torque along a principal axis does not simply produce α = τ/I about that axis unless the other components vanish or moments match, because the coupling terms still act. A spinning body pushed sideways responds partly by precessing, which is why gyroscope behaviour surprises intuition trained on τ = Iα.

Worked check. Symmetric top, I₁ = I₂ = 0.020, I₃ = 0.010 kg·m², spinning ω₃ = 100 rad/s, with a small steady body-frame torque τ₁ = 0.10 N·m, τ₂ = τ₃ = 0, starting from ω₁ = ω₂ = 0. Initially ω̇₁ = τ₁/I₁ = 5.0 rad/s². But as ω₁ grows, the second equation, I₁ω̇₂ + (I₁ − I₃)ω₃ω₁ = 0, generates ω₂: ω̇₂ = −(0.010)(100)ω₁/0.020 = −50ω₁. The response is an oscillation (nutation) of the transverse components, not a steady tilt. Numbers: the transverse motion oscillates at roughly (I₃/I₁)ω₃ scale frequencies — fast, small-amplitude wobble superimposed on slow drift. Topic 7 treats the gravitational version properly.

For spacecraft, Euler's equations plus torque models (gravity gradient, magnetic, thrusters, reaction wheels) are the attitude dynamics. Reaction wheels add their own angular momentum to L; the equations generalise by including wheel momentum in the ω × L term, which is how a satellite reorients without fuel: exchange momentum between body and wheels, total L fixed. Control engineers linearise Euler's equations about a desired spin and design feedback; the nonlinear coupling terms are the disturbance the controller must reject, or exploit.

## 5.4 Limits and honest scope

Euler's equations assume a rigid body, principal body axes, torque about the CM or a fixed point. Flexibility, fuel slosh, and moving internal parts add terms and dissipation — the Explorer 1 lesson of Topic 4. For most machinery and for understanding, rigid is the right first model, and its predictions (precession rates, flip instability, nutation frequencies) are quantitatively testable with a tossed book and a phone camera. General motion with a moving CM adds M A = F_ext from Topic 1; translation and rotation couple only through the force/torque models (for example, aerodynamic forces depending on orientation), not through the core equations. That decoupling is a gift; use it.

## Exercises — calculation

1. Moments (1, 2, 3), torque-free, ω = (2, 1, 1) rad/s. Find ω̇₁, ω̇₂, ω̇₃ and verify dK/dt = 0.
2. Spherical top I = 5 kg·m², torque τ = (10, 0, 0) N·m in body components. Find ω̇.
3. Symmetric top I₁ = I₂ = 4, I₃ = 2 kg·m², torque-free, ω₃ = 30 rad/s, ω₁ = 1, ω₂ = 0 at one instant. Find ω̇₁, ω̇₂, ω̇₃.
4. Show from Euler's equations that spin about axis 2 alone, ω = (0, Ω, 0), is a torque-free solution for any moments.
5. Moments (2, 3, 6), ω = (0, 0, 10) rad/s, torque τ = (6, 0, 0) N·m. Find ω̇ at this instant.
6. A body has I₁ = I₂. Prove ω₃ is constant when τ₃ = 0, whatever ω₁ and ω₂ do.
7. Numerical check: moments (2, 3, 6), ω = (1, 2, 0.5). Compute L² and verify d(L²)/dt = 0 using ω̇ from Section 5.2.
8. Estimate the nutation scale: symmetric top I₁ = 0.050, I₃ = 0.020 kg·m², ω₃ = 200 rad/s. Compute (I₃/I₁)ω₃ and the corresponding period.

## Exercises — essay

1. Derive Euler's equations from τ = (dL/dt)_body + ω × L, explaining each step and where principal axes simplify the algebra.
2. "No torque, so no angular acceleration." Refute precisely, distinguishing L, ω, and their components in different frames.
3. A simulation of a tumbling satellite slowly gains kinetic energy with no torque. What do you conclude, and which two monitors would have caught it early?

## Solutions

1. ω̇₁ = (2 − 3)(1)(1)/1 = −1; ω̇₂ = (3 − 1)(1)(2)/2 = 2; ω̇₃ = (1 − 2)(2)(1)/3 ≈ −0.67 rad/s². dK/dt = 1(2)(−1) + 2(1)(2) + 3(1)(−0.67) = −2 + 4 − 2 = 0.
2. ω̇ = τ/I = (2, 0, 0) rad/s². No coupling for a spherical top.
3. ω̇₁ = (I₂ − I₃)ω₂ω₃/I₁ = 0 (ω₂ = 0). ω̇₂ = (I₃ − I₁)ω₃ω₁/I₂ = (2 − 4)(30)(1)/4 = −15 rad/s². ω̇₃ = 0. Transverse components will oscillate.
4. Every product ω₂ω₃, ω₃ω₁, ω₁ω₂ contains a zero factor, so all ω̇ᵢ = 0 with τ = 0. Exact steady solution (stability aside).
5. ω̇₁ = [τ₁ − (I₃ − I₂)ω₂ω₃]/I₁ = 6/2 = 3 rad/s². ω̇₂ = [0 − (I₁ − I₃)ω₃ω₁]/I₂ = 0. ω̇₃ = 0 at this instant; coupling appears once ω₁, ω₂ grow.
6. Third equation: I₃ω̇₃ + (I₂ − I₁)ω₁ω₂ = τ₃ = 0, and I₂ − I₁ = 0, so ω̇₃ = 0.
7. L = (2, 6, 3), L² = 4 + 36 + 9 = 49. d(L²)/dt = 2Σ Iᵢ²ωᵢω̇ᵢ = 2[4(1)(−1.5) + 9(2)(0.67) + 36(0.5)(−0.33)] = 2[−6 + 12 − 6] = 0.
8. (0.020/0.050) × 200 = 80 rad/s. Period 2π/80 ≈ 0.079 s. Fast, small wobble.

## Summary

Euler's equations, I₁ω̇₁ + (I₃ − I₂)ω₂ω₃ = τ₁ and cyclic permutations, govern rotation in principal body axes. They come from τ = (dL/dt)_body + ω × L. Torque-free motion conserves K and L² while components trade among themselves; steady spin about any principal axis is an exact solution.

**What you can now do:** derive and apply Euler's equations, compute instantaneous ω̇ with or without torque, and audit solutions with the K and L² conservation checks.

**Forward:** Topic 6 solves the torque-free cases: symmetric-top precession and intermediate-axis instability. Euler's equations are the working core of mech-rigid-body dynamics and spacecraft attitude control.
