# 4. Euler–Lagrange Equations

You have a Lagrangian. Now extract motion. The Euler–Lagrange equation is one template applied once per generalised coordinate: differentiate ∂L/∂q' with respect to time, subtract ∂L/∂q, set equal to zero (or to a generalised non-conservative force). Pendulum, Atwood, orbits, robot arms — same template, different L. This topic derives it from stationary action in outline, states it precisely, and drills the partial-derivative mechanics, because most student errors are calculus slips: treating q and q' as dependent when taking partials, or forgetting that ∂L/∂q' may depend on q as well as q', so its time derivative needs the chain rule.

## Derivation sketch

Vary the path: q(t) → q(t) + ε η(t), where η is any smooth function vanishing at endpoints, η(t₁) = η(t₂) = 0 (endpoints fixed), and ε is small. Expand S(ε) to first order:

δS = ε ∫ [ (∂L/∂q) η + (∂L/∂q') η' ] dt

Integrate second term by parts: ∫ (∂L/∂q') η' dt = [ (∂L/∂q') η ] − ∫ d/dt(∂L/∂q') η dt. Boundary term vanishes since η = 0 at ends. So

δS = ε ∫ [ ∂L/∂q − d/dt(∂L/∂q') ] η dt

Stationarity demands δS = 0 for every η. That forces the bracket to vanish at each t (if it were positive somewhere, choose η positive there and zero elsewhere, making δS ≠ 0). Hence, for each coordinate q_i:

$$d/dt \, (\partial L / \partial q_i') - \partial L / \partial q_i = 0$$

These are the **Euler–Lagrange equations**. One per degree of freedom. Second-order ODEs for q_i(t), given initial q and q'.

## Reading the terms

**Generalised momentum** (conjugate momentum) for coordinate q_i is defined as

$$p_i = \partial L / \partial q_i'$$

Units: if q is a length, p is kg·m/s, ordinary momentum. If q is an angle, p is kg·m²/s, angular momentum. In general p_i has units of action divided by units of q_i. The equation says dp_i/dt = ∂L/∂q_i: rate of change of generalised momentum equals a generalised force term from position dependence of L. For Cartesian free particle plus potential V(x): p = m x', ∂L/∂x = −dV/dx = force, recovering Newton m x'' = F. Lagrangian mechanics contains Newton; it is a repackaging with better coordinates and symmetry visibility, not a rival prediction for these systems.

Partial derivative discipline: in ∂L/∂q, treat q' as an independent variable held fixed, even though along a real path q' = dq/dt. L is a function of two independent slots (q, q'); partials probe each slot separately. Only after taking ∂L/∂q' do you differentiate with respect to t along the path, using chain rule through q(t), q'(t), and explicit t. Example: L = (1/2)m r²θ'² − V(r). ∂L/∂θ' = m r²θ'. Then d/dt of that is m(2r r' θ' + r²θ'') — product rule, r depends on t. Forgetting the 2r r' θ' term is the standard orbit error.

## Worked example 1: pendulum

L = (1/2)m a²θ'² + m g a cosθ. ∂L/∂θ' = m a²θ'; d/dt = m a²θ''. ∂L/∂θ = −m g a sinθ. Equation: m a²θ'' + m g a sinθ = 0, i.e.

$$\theta'' + (g/a) \sin\theta = 0$$

Checks: small θ, sinθ ≈ θ, harmonic oscillator frequency √(g/a), period 2π√(a/g). a = 1 m gives period ≈ 2.01 s, the familiar seconds pendulum. θ = 0 equilibrium; θ = π also equilibrium (inverted, unstable — sign of linearised equation flips). Mass cancels: Galileo's observation, automatic here.

## Worked example 2: spring-mass and Atwood

Spring: L = (1/2)m q'² − (1/2)k q². Equation: m q'' + k q = 0. Frequency √(k/m). m = 2 kg, k = 200 N/m: ω = 10 rad/s, period 0.63 s.

Atwood: L = (1/2)(m₁+m₂)q'² + (m₁−m₂)g q. ∂L/∂q' = (m₁+m₂)q'; ∂L/∂q = (m₁−m₂)g. Equation: (m₁+m₂)q'' = (m₁−m₂)g, so q'' = [(m₁−m₂)/(m₁+m₂)] g. m₁ = 5, m₂ = 3: q'' = (2/8)(9.81) ≈ 2.45 m/s². Checks: m₁ = m₂ gives zero; m₂ = 0 gives g (free fall, string irrelevant); q'' always below g for positive masses. Three limiting cases, ten seconds, most sign errors caught.

## Non-conservative forces: generalised forces

Friction, applied pushes, motor torques: add **generalised force** Q_i to the right-hand side:

$$d/dt \, (\partial L / \partial q_i') - \partial L / \partial q_i = Q_i$$

where Q_i is defined by virtual work: δW = Σ Q_i δq_i for small coordinate changes δq_i. Practical recipe: compute work done by the force when q_i increases by δq_i (others fixed); Q_i = δW/δq_i. Examples: viscous friction force −c x' on mass with q = x gives Q = −c q', equation m q'' + c q' + k q = 0, damped oscillator. Torque τ applied to pendulum pivot angle θ gives Q_θ = τ (work τ δθ). Force F applied horizontally to wedge coordinate X gives Q_X = F, Q_s = 0 if s measured relative to wedge — check by virtual work: increasing s at fixed X does not move wedge, horizontal force on wedge does no work. Getting Q right is bookkeeping of where forces act, which is exactly the information coordinate choice encodes.

Dry (Coulomb) friction, magnitude μ_k N opposing motion, gives Q = −μ_k N sign(q') for sliding coordinate; the sign function makes ODEs piecewise. Handle by cases; do not smooth it away without saying so.

## Procedure checklist

1. Coordinates, transformations, T, V, L (Topics 1–2).
2. For each q_i: compute ∂L/∂q_i' and ∂L/∂q_i as functions, treating slots independently.
3. Differentiate ∂L/∂q_i' with respect to t (chain/product rule; q, q' depend on t).
4. Assemble equation, add Q_i if needed, simplify, solve or analyse.
5. Check: units of each term; limiting cases; equilibrium points (q' = q'' = 0); small-oscillation frequency where relevant; energy conservation if scleronomic and Q = 0 (E = T + V constant along solutions — test numerically or by differentiating).

> **Misconception:** "∂L/∂q' is just m q', and d/dt(∂L/∂q') is just m q''." Only for Cartesian coordinates with constant mass coefficient. In general p_i = ∂L/∂q_i' carries geometry (m r²θ', m a²θ') and coupling (wedge: p_X = (M+m)X' + m s' cosα). Differentiating p_i correctly, with q-dependent coefficients, generates the centripetal/Coriolis-type terms automatically. Skipping them is not approximation; it is a different, wrong system.

## Exercises

1. Derive equation for mass on horizontal spring with viscous friction Q = −c q'. m = 1 kg, k = 100 N/m, c = 2 N·s/m: write ODE and state whether underdamped (compare c with 2√(k m)).
2. Pendulum a = 0.25 m: small-oscillation period? Equation if pivot torque τ = 0.1 N·m applied constant, m = 0.5 kg: find equilibrium angle.
3. Polar central force L = (1/2)m(r'² + r²θ'²) − V(r). Write both Euler–Lagrange equations. Identify p_θ.
4. Atwood with pulley moment of inertia I, radius R, string no slip: T gains (1/2)I(q'/R)². Derive q'' and check I → 0 limit.
5. Bead on fixed hoop R, θ from downward vertical, plus viscous friction generalised force Q_θ = −c θ'. Write equation; find equilibria.
6. L = (1/2)m(q'²) − m g q + F₀ cos(Ωt) q (driven falling mass, schematic). Derive equation; identify Q-like term and whether it came from V or external force bookkeeping.
7. Wedge system L from Topic 2: L = (1/2)(M+m)X'² + m X' s' cosα + (1/2)m s'² + m g s sinα. Compute p_X, p_s, and both equations (do not solve yet; Topic 5 solves).
8. A particle in Cartesian with V = (1/2)k(x² + y²) (isotropic oscillator). Write L and equations; show motion is superposition of two oscillators same frequency. What changes if k_x ≠ k_y?

## Solutions

1. m q'' + c q' + k q = 0 → q'' + 2q' + 100q = 0. Critical c = 2√(100) = 20; c = 2 is well underdamped.
2. Period 2π√(0.25/9.81) ≈ 1.00 s. Equation m a²θ'' + m g a sinθ = τ. Equilibrium sinθ = τ/(m g a) = 0.1/(0.5 × 9.81 × 0.25) ≈ 0.0816, θ ≈ 4.7°.
3. r: m r'' − m r θ'² + dV/dr = 0. θ: d/dt(m r²θ') = 0. p_θ = m r²θ', angular momentum, conserved (Topic 7).
4. T = (1/2)(m₁+m₂ + I/R²)q'², so q'' = (m₁−m₂)g / (m₁+m₂ + I/R²). I → 0 recovers standard Atwood. Pulley inertia acts like extra mass I/R².
5. m R²θ'' + c θ' + m g R sinθ = 0. Equilibria θ = 0 (stable, damped) and θ = π (unstable).
6. m q'' + m g − F₀ cos(Ωt) = 0, i.e. q'' = −g + (F₀/m)cos(Ωt). Drive enters as time-dependent force; bookkeeping via time-dependent potential or Q, same equation, energy not conserved either way.
7. p_X = (M+m)X' + m s' cosα; p_s = m X' cosα + m s'. Equations: d/dt(p_X) = 0 (∂L/∂X = 0); d/dt(p_s) − m g sinα = 0. Expanded: (M+m)X'' + m s'' cosα = 0; m X'' cosα + m s'' = m g sinα.
8. L = (1/2)m(x'²+y'²) − (1/2)k(x²+y²); m x'' + k x = 0, m y'' + k y = 0, same ω = √(k/m), elliptical orbits generally. If k_x ≠ k_y, frequencies differ, Lissajous figures, no longer closed ellipses generally.

## Essay prompts

1. Derive Euler–Lagrange in your own words for one coordinate, explaining where boundary terms go and why η arbitrary forces the bracket to zero. What assumption about endpoints did you use?
2. Newton versus Lagrange: same predictions here, different bookkeeping. Argue which is better for (a) a single falling ball, (b) a six-joint robot arm, (c) finding conservation laws. Be specific about unknowns counted.
3. Generalised forces Q_i require virtual-work bookkeeping. Explain why friction cannot simply be put into V, and what breaks (energy, reversibility) if you try.

## Summary

Stationarity of action gives, per coordinate, d/dt(∂L/∂q_i') − ∂L/∂q_i = Q_i. Generalised momentum p_i = ∂L/∂q_i' carries geometry and coupling; differentiate it with full chain rule. Checks: units, limits, equilibria, energy.

What you can now do: derive equations of motion for any system whose L you can write, include friction and applied torques via Q_i, and verify results by limiting cases.

Forward link: Topic 5 works complete systems end to end — pendulum, Atwood, bead on hoop, wedge — including solving and interpreting (mech-lagrangian).
