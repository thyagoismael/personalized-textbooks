# 6. Torque-free precession and the intermediate-axis instability

In 1985, cosmonaut Vladimir Dzhanibekov noticed a wing nut, spun off a bolt in weightlessness, flipping end over end at regular intervals while continuing to rotate the same way. It looked like a violation of angular momentum conservation. It is the opposite: a direct consequence of it, for a body with three unequal principal moments. This topic solves torque-free motion for the symmetric top, then shows why spin about the intermediate axis of an asymmetric top is unstable — the tennis-racket theorem — with numbers you can test by tossing a book.

## 6.1 Symmetric top, torque-free: regular precession

Take I₁ = I₂ ≠ I₃, no torque. From Topic 5, ω₃ is constant. The transverse equations are

ω̇₁ = −[(I₃ − I₁)/I₁] ω₃ ω₂,   ω̇₂ = [(I₃ − I₁)/I₁] ω₃ ω₁.

Differentiate again and each transverse component obeys harmonic oscillation: the transverse part of ω rotates around the symmetry axis in the body frame at rate

Ω_body = [(I₃ − I₁)/I₁] ω₃.

So in the body, ω circles the symmetry axis (the polhode is a circle). In space, L is fixed, and the symmetry axis, ω, and L stay coplanar, with the axis precessing around L. Two cones roll on each other: the body cone around the symmetry axis, the space cone around L. For an oblate body (I₃ > I₁, like Earth or a disc, flattened along the symmetry axis), Ω_body has the sign of ω₃. For a prolate body (I₃ < I₁, like a rod or a prolate satellite), the sign reverses: ω circles the axis the other way in the body frame. Sign conventions vary by text; the magnitudes and the oblate/prolate distinction are the physics.

Worked check. Earth, crudely: I₃ exceeds I₁ by about 1/305. Torque-free, the rotation pole should circle the figure axis with period about 305 days (the Euler free nutation). Observed polar motion has a period near 433 days (the Chandler wobble), longer because Earth is not rigid — oceans and elasticity change the effective moments. The rigid model gets the phenomenon and the order of magnitude; the discrepancy measures Earth's non-rigidity. That is how models earn their keep even when imperfect.

Worked check, laboratory scale. A disc, I₁ = I₂ = 0.015, I₃ = 0.030 kg·m² (Topic 2's disc), spinning with ω₃ = 20 rad/s and a small transverse component. Ω_body = [(0.030 − 0.015)/0.015] × 20 = 20 rad/s. The wobble in the body frame is as fast as the spin — disc-like bodies wobble obviously, which anyone who has thrown a frisbee badly already knows. A near-spherical body, I₃ ≈ I₁, wobbles slowly. Geometry of moments, visible to the eye.

> **Misconception:** "Precession needs a torque, like gravity on a top." Gravitational precession (Topic 7) does. Torque-free precession does not: L is fixed in space, but the body axis moves around L because ω, L, and the axis are three different directions. Same word, different mechanism. If a problem says "torque-free precession", reaching for Mgd/(Iω) is a category error; that formula belongs to the heavy top.

## 6.2 Asymmetric top: stability of the three axes

Now I₁ < I₂ < I₃, all distinct. Spin about axis 1 or axis 3 with a small perturbation: Euler's equations linearised about the steady spin give oscillation — the perturbation stays small, the axis wobbles in a small loop. Stable. Spin about axis 2, the intermediate moment, with a small perturbation: linearisation gives exponential growth. Unstable. This is the **intermediate-axis theorem**, also called the tennis-racket theorem or Dzhanibekov effect.

Linearise: let ω = (ε₁, Ω + ε₂, ε₃) with ε small, Ω the spin about axis 2. Keeping first-order terms in Euler's equations gives ε̇₁ = [(I₂ − I₃)/I₁] Ω ε₃ and ε̇₃ = [(I₁ − I₂)/I₃] Ω ε₁. Differentiate once more:

ε̈₁ = Ω² (I₂ − I₃)(I₁ − I₂)/(I₁I₃) ε₁ = Ω² (I₃ − I₂)(I₂ − I₁)/(I₁I₃) ε₁.

The coefficient is positive (both factors in the second form are positive since I₁ < I₂ < I₃), so ε₁ grows like exp(λt) with

λ = |Ω| √[(I₃ − I₂)(I₂ − I₁)/(I₁I₃)].

For spin about axis 1 or 3 the same calculation gives a negative coefficient: oscillation, stability. The sign flip is the whole theorem, and it comes from the ordering of moments, nothing else.

Worked check. Moments (1, 2, 3) kg·m², spin Ω = 10 rad/s about the intermediate axis. λ = 10 × √[(1)(1)/(3)] = 10/√3 ≈ 5.8 s⁻¹. E-folding time 1/λ ≈ 0.17 s. A perturbation of 0.01 rad/s needs ln(1000) ≈ 6.9 e-folds to reach order Ω, about 1.2 s. So a tossed book flips after roughly a second, then flips back, periodically — the full nonlinear motion is periodic, with flips separated by long near-steady intervals, exactly as Dzhanibekov's nut behaved. L never changed; the body reoriented around it. Slow-motion phone video of a tossed book shows it clearly; do the experiment, it costs nothing.

## 6.3 The polhode picture, and why flips are periodic

Topic 4's two ellipsoids explain the global motion. The polhode curves near axes 1 and 3 are small closed loops: stable wobble. The curve through the axis-2 points is a separatrix, crossing itself there, dividing the ellipsoid into regions around axis 1 and axis 3. A trajectory starting near axis 2 but not exactly on it follows a long loop that passes near both axis-2 points (±), which in physical terms is the flip: the body spends most time near spin about +axis 2, rapidly reorients to near −axis 2 (same line, body flipped), and repeats. Period depends logarithmically on how close the initial condition is to exact intermediate spin — closer means longer between flips, because exponential growth from a smaller seed takes longer. Nothing is random; sensitive dependence here is on initial perturbation size, not chaos. The motion is integrable: K and L conservation reduce it to quadrature, with elliptic functions giving exact periods. You do not need those functions to predict the qualitative behaviour and the flip timescale, which λ already gives.

Practical consequences. A satellite must not be spun about its intermediate axis; control systems avoid it or actively stabilise. A thrown tool in orbit flips predictably. Gymnasts and divers exploit related reorientation (with body shape changes, so not purely rigid). And a rigid body with internal dissipation, per Topic 4, eventually abandons even the stable axis-1 spin for axis 3: stability in the rigid model and stability with dissipation are different statements. State which model you are in.

## 6.4 What to compute, in what order

Given a torque-free problem: order the moments, identify which axis the spin is near, decide stable wobble or flip, then compute the relevant rate — Ω_body for a symmetric top, λ and flip time for intermediate spin, small-oscillation frequency for stable axes if asked. Check K and L² constancy on any numerical answer. If torque is present, this topic's results are the baseline that torque perturbs, not the answer.

## Exercises — calculation

1. Symmetric top I₁ = I₂ = 0.040, I₃ = 0.060 kg·m², ω₃ = 50 rad/s. Find Ω_body and its period.
2. Prolate body I₁ = I₂ = 0.060, I₃ = 0.020 kg·m², ω₃ = 30 rad/s. Find Ω_body, including sign, and interpret.
3. Moments (2, 3, 6) kg·m², spin Ω = 12 rad/s about the intermediate axis. Find λ and the e-folding time.
4. For Exercise 3, a perturbation starts at 10⁻³ of Ω. Estimate the time to grow to order Ω.
5. Moments (0.065, 0.10, 0.125) kg·m² (the block). Spin 20 rad/s about the intermediate axis. Find λ.
6. A disc I₁ = 0.015, I₃ = 0.030 kg·m² has ω₃ = 10 rad/s and transverse ω of magnitude 1.0 rad/s. Describe the motion and give Ω_body.
7. Earth-like body, (I₃ − I₁)/I₁ = 1/305, ω₃ = 2π per day. Find the free-nutation period in days.
8. Show the linearised coefficient for spin about axis 3 is negative: with ω = (ε₁, ε₂, Ω), derive ε̈₁ and give the oscillation frequency in terms of moments and Ω.

## Exercises — essay

1. Explain the Dzhanibekov flip to someone who thinks angular momentum conservation forbids it. What exactly stays constant, and what changes?
2. Why does dissipation change the long-term fate of spin about the smallest-moment axis, even though that spin is stable in the rigid model?
3. Torque-free precession and gravitational precession share a name. Contrast mechanisms, formulas, and one observable difference.

## Solutions

1. Ω_body = [(0.020)/0.040] × 50 = 25 rad/s. Period 2π/25 ≈ 0.25 s.
2. Ω_body = [(0.020 − 0.060)/0.060] × 30 = −20 rad/s. Transverse ω circles the symmetry axis opposite to the spin sense in the body frame: prolate behaviour.
3. λ = 12 × √[(6 − 3)(3 − 2)/(2 × 6)] = 12 × √(3/12) = 12 × 0.5 = 6.0 s⁻¹. E-folding time ≈ 0.17 s.
4. Need ln(1000) ≈ 6.9 e-folds: t ≈ 6.9/6.0 ≈ 1.2 s.
5. λ = 20 × √[(0.025)(0.035)/(0.065 × 0.125)] = 20 × √(0.000875/0.008125) = 20 × √0.1077 ≈ 20 × 0.328 ≈ 6.6 s⁻¹.
6. Ω_body = [(0.015)/0.015] × 10 = 10 rad/s. ω circles the symmetry axis in the body at 10 rad/s; axis precesses about fixed L in space; visible wobble.
7. Ω_body = ω₃/305, period = 305 days. (Observed Chandler wobble is longer; Earth is not rigid.)
8. ε̇₁ = [(I₂ − I₃)/I₁]Ωε₂, ε̇₂ = [(I₃ − I₁)/I₂]Ωε₁. Then ε̈₁ = Ω²(I₂ − I₃)(I₃ − I₁)/(I₁I₂) ε₁. Since I₂ < I₃ and I₃ > I₁, the coefficient is negative: oscillation at frequency |Ω|√[(I₃ − I₂)(I₃ − I₁)/(I₁I₂)].

## Summary

Torque-free symmetric tops precess regularly: transverse ω circles the symmetry axis in the body at Ω_body = [(I₃ − I₁)/I₁]ω₃ while L stays fixed in space. For asymmetric tops, spin about the largest and smallest moment axes is stable, spin about the intermediate axis is exponentially unstable with growth rate λ = |Ω|√[(I₃ − I₂)(I₂ − I₁)/(I₁I₃)], producing periodic flips.

**What you can now do:** classify torque-free motion by moment ordering, compute precession and flip timescales, and explain flips without violating conservation laws.

**Forward:** Topic 7 adds gravity: gyroscopes and heavy tops. The stability logic here governs spacecraft spin choices in mech-rigid-body applications.
