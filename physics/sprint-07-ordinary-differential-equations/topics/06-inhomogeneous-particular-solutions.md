# 6. Inhomogeneous equations and particular solutions

A spring hangs with a weight attached. Gravity stretches it to a new equilibrium and it sits there. That resting position is a particular solution: one specific function satisfying the full equation including the constant force. Disturb it, and the motion is that resting position plus oscillation about it — the homogeneous solution from Topic 4. This decomposition,

general solution = particular solution + general homogeneous solution,

holds for every linear ODE, first order (Topic 2) or second, constant coefficients or not. Proof in one line: if y_p solves L y = q and y_h solves L y = 0, then L(y_p + y_h) = q + 0 = q by linearity; and the difference of any two solutions of L y = q solves L y = 0, so nothing is missed. This topic finds y_p efficiently when coefficients are constant and q has a standard shape.

## 6.1 Method of undetermined coefficients

For a y'' + b y' + c y = q(t) with constant a, b, c, guess y_p with the same shape as q, with unknown coefficients, substitute, and solve for them. Shapes that survive differentiation: polynomials, exponentials, sines and cosines, and products of these. The guess must be the full family: for a polynomial, include all lower powers; for sin or cos, include both.

- q = polynomial of degree n: guess polynomial of degree n, all terms.
- q = e^(kt): guess Ae^(kt).
- q = sin(ωt) or cos(ωt): guess A cos(ωt) + B sin(ωt).
- q = e^(kt)·(polynomial or trig): multiply the guesses.

Worked example 1. Solve y'' − 3y' + 2y = 4. Guess y_p = A (constant). Then 0 − 0 + 2A = 4, A = 2. Homogeneous roots 1, 2 (Topic 4). General: y = 2 + Ce^t + De^(2t). Check y_p: 2 × 2 = 4. Correct. The constant 2 is the steady balance, like q/p in Topic 2.

Worked example 2. Solve y'' + y = 3e^(2t). Guess Ae^(2t): y_p'' + y_p = 4Ae^(2t) + Ae^(2t) = 5Ae^(2t) = 3e^(2t), A = 3/5. General: y = (3/5)e^(2t) + C cos t + D sin t. Check: (3/5)(4 + 1)e^(2t) = 3e^(2t), homogeneous part gives zero. Correct.

Worked example 3. Solve y'' + 4y = 8 cos t. Guess A cos t + B sin t. y_p'' = −A cos t − B sin t. y_p'' + 4y_p = 3A cos t + 3B sin t = 8 cos t. So A = 8/3, B = 0. General: y = (8/3)cos t + C cos 2t + D sin 2t. Note both sin and cos were in the guess even though B came out zero; with a y' term present (damping), B would not be zero — that is the phase lag of Topic 5.

Worked example 4, polynomial. Solve y'' + 2y' + y = t². Guess At² + Bt + C. y_p' = 2At + B, y_p'' = 2A. Sum: 2A + 2(2At + B) + (At² + Bt + C) = At² + (4A + B)t + (2A + 2B + C). Match t² + 0t + 0: A = 1; 4 + B = 0, B = −4; 2 − 8 + C = 0, C = 6. y_p = t² − 4t + 6. Homogeneous: (r + 1)² = 0, y_h = (C₁ + C₂t)e^(−t). General y = t² − 4t + 6 + (C₁ + C₂t)e^(−t). Check coefficients as matched. Limiting behaviour: homogeneous part dies, y follows the parabola with a lag (−4t + 6). A driven system tracking a growing input, always behind. Plausible.

> **Misconception:** "Guess only the term you see: for q = t², guess At²." Differentiation creates lower terms (2At, constants) that must be cancelled by corresponding terms in the guess. Omit them and the coefficient equations become inconsistent. Guess the whole family, every time.

## 6.2 Resonance: multiply by t

If the guess already solves the homogeneous equation, substitution gives 0 = q: impossible. This is resonance, met in Topics 2 and 5. Fix: multiply the guess by t. If t times the guess is still a homogeneous solution (repeated root case), multiply by t².

Worked example 5. Solve y'' + y = sin t. Guess A cos t + B sin t is homogeneous (roots ±i), useless. Try y_p = t(A cos t + B sin t). Compute with A, B symbolic or use the known pattern: try y_p = −(t/2) cos t. y_p' = −(1/2)cos t + (t/2) sin t. y_p'' = (1/2) sin t + (1/2) sin t + (t/2) cos t = sin t + (t/2) cos t. Then y_p'' + y_p = sin t. Correct. General: y = −(t/2)cos t + C cos t + D sin t. Amplitude grows like t/2: undamped resonance again, now as algebra. The rule "multiply by t" and the physics "energy accumulates" are the same fact.

Worked example 6, exponential resonance. Solve y'' − 3y' + 2y = e^t. Roots 1 and 2; e^t is homogeneous. Guess Ate^t. y_p' = Ae^t + Ate^t, y_p'' = 2Ae^t + Ate^t. Then y_p'' − 3y_p' + 2y_p = e^t[(2A + At) − 3(A + At) + 2At] = e^t(−A). Set −A = 1, A = −1. y_p = −te^t. Check by the computation. General: y = −te^t + Ce^t + De^(2t).

Decision procedure: find homogeneous roots first. If q's shape matches a homogeneous solution (same exponential rate, same trig frequency, polynomial when 0 is a root), multiply guess by t (or t² for repeated match). Otherwise guess directly.

## 6.3 Superposition of inputs

If q = q₁ + q₂, solve for each part separately and add particular solutions. Linearity again. Example: y'' + y = 2 + 3e^(2t). Constant part: y_p1 = 2. Exponential part: from Example 2 scaled, (3/5)e^(2t) — wait, that was for 3e^(2t) with the same left side, yes. So y_p = 2 + (3/5)e^(2t), general y = 2 + (3/5)e^(2t) + C cos t + D sin t. Check each piece separately; sum holds by linearity. Engineers use this constantly: gravity load plus wind load plus machinery vibration, analysed separately, added at the end. It fails the moment the system is nonlinear — doubling input no longer doubles output — which is why linearisation (small oscillations, small signals) is such a prized approximation.

## 6.4 When guessing fails: variation of parameters

If q is not polynomial/exponential/trig — say q = tan t or 1/t — or coefficients vary, use **variation of parameters**. Given two homogeneous solutions y₁, y₂, seek y_p = u₁(t)y₁ + u₂(t)y₂ with u₁, u₂ functions (the "parameters" varied). Imposing u₁'y₁ + u₂'y₂ = 0 reduces the problem to u₁'y₁' + u₂'y₂' = q/a. Solve this 2×2 system for u₁', u₂' (determinant is the Wronskian W = y₁y₂' − y₂y₁', nonzero for independent solutions), then integrate.

Worked example 7, brief. y'' + y = tan t, on an interval where cos t > 0. y₁ = cos t, y₂ = sin t, W = cos²t + sin²t = 1. u₁' = −y₂q/W = −sin t tan t = −(1 − cos²t)/cos t = cos t − sec t. u₂' = y₁q/W = sin t. Integrate: u₂ = −cos t. u₁ = sin t − ln|sec t + tan t|. Then y_p = u₁ cos t + u₂ sin t = sin t cos t − cos t ln|sec t + tan t| − cos t sin t = −cos t ln|sec t + tan t|. The sin cos terms cancel, a common small mercy. General: y = −cos t ln|sec t + tan t| + C cos t + D sin t. Verifying by full substitution is doable but long; the method's derivation is the guarantee, and spot-checking a derivative or a numeric point is the practical habit. Note the solution blows up where tan t does: forcing singularities pass through to response.

You will not use variation of parameters daily. Know it exists, know it always works in principle when homogeneous solutions are known, and prefer undetermined coefficients when shapes allow: faster, less error-prone.

> **Misconception:** "The particular solution is the physical solution and the homogeneous part is mathematical filler." Both are physical: particular is the driven steady behaviour, homogeneous is the transient carrying initial conditions. Remove either and the model cannot match a real start-up.

## Exercises

1. Solve y'' + 3y' + 2y = 6, general solution.
2. Solve y'' − y = e^(2t), general solution.
3. Solve y'' + 9y = 6 sin t, general solution.
4. Solve y'' + 2y' = 4t, general solution. (Careful: 0 is a root.)
5. Solve y'' + 4y = cos(2t), general solution. Name the phenomenon.
6. Solve y'' − 2y' + y = e^t, general solution. (Repeated root plus resonance.)
7. Solve y'' + y = 1 + cos(2t) by superposition, general solution.
8. Solve y'' + 5y' + 6y = 12e^(−t) with y(0) = 0, y'(0) = 0.

## Solutions

1. Roots −1, −2. y_p = A: 2A = 6, A = 3. y = 3 + Ce^(−t) + De^(−2t). Check: homogeneous gives 0, constant gives 6. Correct. Steady state 3.
2. Roots ±1. Guess Ae^(2t): (4 − 1)A = 1, A = 1/3. y = (1/3)e^(2t) + Ce^t + De^(−t).
3. Roots ±3i. Guess A cos t + B sin t: (−1 + 9)(A cos t + B sin t) = 8A cos t + 8B sin t = 6 sin t, A = 0, B = 3/4. y = (3/4) sin t + C cos 3t + D sin 3t.
4. Roots 0, −2. q = 4t is polynomial, but constant is homogeneous, so guess t(At + B) = At² + Bt. y_p' = 2At + B, y_p'' = 2A. y_p'' + 2y_p' = 4At + (2A + 2B) = 4t. A = 1, 2 + 2B = 0, B = −1. y_p = t² − t. General y = t² − t + C + De^(−2t). Check: y_p'' + 2y_p' = 2 + 2(2t − 1) = 4t. Correct.
5. Roots ±2i; cos(2t) is homogeneous: resonance. Guess t(A cos 2t + B sin 2t). Using pattern of Example 5 scaled: try y_p = (t/4) sin(2t). y_p' = (1/4) sin 2t + (t/2) cos 2t. y_p'' = cos 2t − t sin 2t. y_p'' + 4y_p = cos 2t − t sin 2t + t sin 2t = cos 2t. Correct. General y = (t/4) sin(2t) + C cos 2t + D sin 2t. Undamped resonance, amplitude grows like t/4.
6. Root r = 1 repeated; e^t homogeneous and t e^t also homogeneous, so guess At²e^t. Compute operator: for y = t²e^t, y' = (2t + t²)e^t, y'' = (2 + 4t + t²)e^t. y'' − 2y' + y = e^t[(2 + 4t + t²) − 2(2t + t²) + t²] = 2e^t. So A = 1/2. y_p = (1/2)t²e^t. General y = (1/2)t²e^t + (C + Dt)e^t. Check by computation above. Correct.
7. Constant part: y_p1 = 1. cos(2t) part: guess A cos 2t + B sin 2t, (−4 + 1)A = 1, A = −1/3, B = 0. y_p = 1 − (1/3)cos 2t. General y = 1 − (1/3)cos 2t + C cos t + D sin t.
8. Roots −2, −3. Guess Ae^(−t): (1 − 5 + 6)A = 12, A = 6. y = 6e^(−t) + Ce^(−2t) + De^(−3t). y(0) = 6 + C + D = 0. y' = −6e^(−t) − 2Ce^(−2t) − 3De^(−3t), y'(0) = −6 − 2C − 3D = 0. From first, C = −6 − D. Substitute: −6 − 2(−6 − D) − 3D = 6 − D = 0, D = 6, C = −12. y = 6e^(−t) − 12e^(−2t) + 6e^(−3t). Check y(0) = 0, y'(0) = −6 + 24 − 18 = 0. Correct. Starts at rest, rises, decays to zero.

## Essay prompts

1. Prove, in your own words, that general = particular + homogeneous, and say where linearity is used. What fails for y'' + y² = q?
2. Why does resonance force the guess to be multiplied by t? Answer both algebraically and in energy terms.
3. An engineer analyses gravity, wind, and vibration loads separately and adds results. When is that legitimate, and give a concrete case where it would mislead?

## Summary

Linear inhomogeneous solutions split into a particular solution plus the homogeneous general solution. Undetermined coefficients guesses the shape of q — full polynomial, both trig terms, exponentials — and multiplies by t (or t²) under resonance. Superposition splits q into parts. Variation of parameters handles general q when homogeneous solutions are known.

**What you can now do:** find particular solutions for standard forcing, recognise resonance algebraically, and assemble full IVP solutions.

**Used later in:** driven mechanical and electrical systems, Fourier series forcing (next sprints), and any linear system with inputs (node math-ordinary-differential-equations).
