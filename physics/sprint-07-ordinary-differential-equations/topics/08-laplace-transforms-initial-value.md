# 8. Laplace transforms (introduction) and initial-value problems

Flip a switch at t = 0. Before that, nothing; after that, a circuit responds. The input is a step: zero, then constant. Topics 2–6 can handle it, but inputs that switch on, pulse, or kick are awkward in the time domain. The Laplace transform converts functions of time into functions of a new variable s, turning differentiation into multiplication and ODEs into algebra. Solve the algebra, transform back. It is the standard tool of control engineering, and the bridge to transfer functions. This topic is an introduction: definition, a small table, the method, and honest limits.

## 8.1 Definition and first transforms

For a function f(t) defined for t ≥ 0, its **Laplace transform** is

F(s) = L{f(t)} = ∫₀^∞ e^(−st) f(t) dt,

for s large enough that the integral converges. The factor e^(−st) damps the future; s has units of 1/time. Capital letter for transform, lowercase for original, by convention.

Compute three. f = 1: ∫₀^∞ e^(−st) dt = 1/s. f = e^(at): ∫₀^∞ e^(−(s−a)t) dt = 1/(s − a), for s > a. f = t: integration by parts gives 1/s². Similarly t^n gives n!/s^(n+1). Using e^(iωt) and Euler's formula, cos(ωt) gives s/(s² + ω²) and sin(ωt) gives ω/(s² + ω²). These five, plus linearity — L{af + bg} = aF + bG — cover this topic.

| f(t) | F(s) |
|---|---|
| 1 | 1/s |
| t | 1/s² |
| e^(at) | 1/(s − a) |
| sin(ωt) | ω/(s² + ω²) |
| cos(ωt) | s/(s² + ω²) |
| e^(at) sin(ωt) | ω/((s − a)² + ω²) |
| e^(at) cos(ωt) | (s − a)/((s − a)² + ω²) |

The last two rows are the **shift rule**: multiplying by e^(at) in time shifts s to s − a in the transform. Damped oscillations from Topic 4 are exactly e^(αt)cos(βt) shapes, so their transforms are read off the table. Notice the denominator (s − α)² + β²: its roots s = α ± iβ are the characteristic roots. The transform remembers the system's modes as poles. That sentence is, roughly, control theory.

> **Misconception:** "The Laplace transform is a trick to avoid solving ODEs." It is a change of language in which differentiation is multiplication, at the cost of transforming inputs and inverting outputs. For smooth inputs and simple equations, Topics 2–6 are faster. For switched, pulsed, or feedback systems, Laplace wins decisively. Tools have domains; this is its domain boundary.

## 8.2 Derivatives and initial conditions

Integration by parts gives the key rule:

L{f'(t)} = sF(s) − f(0).
L{f''(t)} = s²F(s) − sf(0) − f'(0).

Initial conditions enter automatically, at the start, not as constants to fit at the end. That is the method's great convenience for IVPs: the answer comes out already satisfying them, and checking that is a free verification.

Method: transform both sides of the ODE, solve algebraically for Y(s), simplify with partial fractions if needed, invert term by term from the table.

Worked example 1. Solve y' + 2y = 0, y(0) = 3. Transform: (sY − 3) + 2Y = 0, Y(s + 2) = 3, Y = 3/(s + 2). Invert: y = 3e^(−2t). Check: y' = −6e^(−2t), y' + 2y = 0, y(0) = 3. Correct. Topic 1's answer, by algebra.

Worked example 2, step input. Solve y' + 2y = 4 for t ≥ 0 (input switched on at 0), y(0) = 0. Transform: sY − 0 + 2Y = 4/s. Y = 4/(s(s + 2)). Partial fractions: 4/(s(s + 2)) = A/s + B/(s + 2), 4 = A(s + 2) + Bs. s = 0: A = 2. s = −2: B = −2. Y = 2/s − 2/(s + 2). Invert: y = 2 − 2e^(−2t) = 2(1 − e^(−2t)). Check: y' = 4e^(−2t), y' + 2y = 4e^(−2t) + 4 − 4e^(−2t) = 4, y(0) = 0. Correct. Steady state 2 = 4/2, time constant 1/2: Topic 2's heater, recovered. The pole at s = 0 is the constant steady state; the pole at s = −2 is the decaying transient. Reading poles is reading behaviour.

Worked example 3, second order. Solve y'' + 4y = 0, y(0) = 1, y'(0) = 0. Transform: (s²Y − s·1 − 0) + 4Y = 0, Y = s/(s² + 4). Table: cos(2t) transforms to s/(s² + 4). So y = cos(2t). Check: y'' = −4cos(2t), y'' + 4y = 0, initial conditions hold. Correct.

Worked example 4, damped and driven. Solve y'' + 2y' + 5y = 0, y(0) = 1, y'(0) = 0 (Topic 4, Example 4). Transform: (s²Y − s) + 2(sY − 1) + 5Y = 0. Y(s² + 2s + 5) = s + 2. Y = (s + 2)/((s + 1)² + 4) = (s + 1)/((s + 1)² + 4) + 1/((s + 1)² + 4). First term: e^(−t)cos(2t). Second: (1/2)e^(−t)sin(2t), since sin(2t) gives 2/(s² + 4), shifted. So y = e^(−t)(cos 2t + (1/2)sin 2t). Exactly Topic 4's answer. Completing the square in the denominator is the algebraic form of finding α ± iβ. Same modes, new notation, as promised.

## 8.3 Steps, impulses, and transfer functions

The **unit step** u(t) is 0 for t < 0, 1 for t ≥ 0; its transform is 1/s. A delayed step u(t − a) transforms to e^(−as)/s: delay in time is multiplication by e^(−as). Inputs assembled from steps — thermostat switching, a valve opening at t = 5 — become manageable algebra.

The **unit impulse** δ(t) (Dirac delta) is an idealised kick: zero except at t = 0, total integral 1. Its transform is 1. Solving m x'' + c x' + k x = δ(t) with zero initial conditions gives the **impulse response**: how the system reacts to a hammer tap. For the undamped x'' + x = δ(t), x(0) = x'(0) = 0: (s² + 1)X = 1, X = 1/(s² + 1), x = sin t. A tap sets it oscillating. Physically, the impulse instantaneously changes velocity by 1/m. Real taps are short, not instant; the delta is the limit, useful when tap duration is far below the system's period.

With zero initial conditions, Y(s)/U(s) for input u is the **transfer function** H(s). For y' + 2y = u: H(s) = 1/(s + 2). Poles of H are system modes; H(0) is steady-state gain (here 1/2: constant input 4 gave steady 2). Feedback design manipulates H(s) algebraically. You now have the vocabulary to read that literature: poles, zeros, gain, step response, impulse response.

Limits of the introduction: inverting complicated Y(s) needs partial fractions with repeated and quadratic factors; discontinuous inputs need care at switching instants; nonlinear ODEs do not transform usefully, because L{y²} has no simple form. Laplace is a linear-systems tool. Within that domain it is close to universal in engineering practice.

> **Misconception:** "Poles with positive real part are just algebra." A pole at s = 1 means a term e^t in the response: growth, instability. Pole location is stability, exactly as eigenvalue real parts were in Topic 7. Three notations — characteristic roots, eigenvalues, poles — one fact about modes.

## Exercises

1. Find L{3 + 2e^(−t)} and L{5 sin(3t)}.
2. Invert Y = 4/(s + 1) and Y = s/(s² + 9).
3. Solve y' + 3y = 0, y(0) = 2, by Laplace. Check by substitution.
4. Solve y' + y = 2 (step input), y(0) = 0, by Laplace.
5. Solve y'' + 9y = 0, y(0) = 0, y'(0) = 6, by Laplace.
6. Solve y'' + 4y' + 4y = 0, y(0) = 1, y'(0) = 0, by Laplace. (Repeated pole; 1/(s + 2)² inverts to te^(−2t).)
7. Transfer function H(s) = 10/(s + 5). Give pole, time constant, steady-state gain, and steady output for constant input 3.
8. Invert Y = 2/((s + 1)² + 4) and Y = (s + 3)/((s + 3)² + 16).

## Solutions

1. L{3} = 3/s, L{2e^(−t)} = 2/(s + 1), sum 3/s + 2/(s + 1). L{5 sin(3t)} = 5 × 3/(s² + 9) = 15/(s² + 9).
2. 4e^(−t). cos(3t), since cos(ωt) gives s/(s² + ω²) with ω = 3.
3. sY − 2 + 3Y = 0, Y = 2/(s + 3), y = 2e^(−3t). Check: y' = −6e^(−3t), y' + 3y = 0, y(0) = 2. Correct.
4. sY + Y = 2/s, Y = 2/(s(s + 1)) = 2/s − 2/(s + 1) by partial fractions. y = 2(1 − e^(−t)). Check: y' = 2e^(−t), y' + y = 2, y(0) = 0. Correct. Steady state 2, τ = 1.
5. s²Y − 0 − 6 + 9Y = 0, Y = 6/(s² + 9) = 2 × [3/(s² + 9)], y = 2 sin(3t). Check: y'' = −18 sin(3t) = −9y, y(0) = 0, y'(0) = 6. Correct.
6. (s²Y − s) + 4(sY − 1) + 4Y = 0. Y(s² + 4s + 4) = s + 4. Y = (s + 4)/(s + 2)² = 1/(s + 2) + 2/(s + 2)². Invert: y = e^(−2t) + 2te^(−2t) = (1 + 2t)e^(−2t). Matches Topic 4, Example 2. Check initial: y(0) = 1; y' = −4te^(−2t) (computed there), y'(0) = 0. Correct.
7. Pole s = −5. Time constant 1/5 = 0.2 (time units). Gain H(0) = 10/5 = 2. Constant input 3 gives steady output 6. Transient decays as e^(−5t).
8. First: e^(−t)sin(2t), since 2/((s + 1)² + 4) is sin(2t) shifted by a = −1. Second: e^(−3t)cos(4t).

## Essay prompts

1. Why do initial conditions appear automatically in the Laplace method but as fitted constants in Topics 4–6? Which is more convenient, and when?
2. A transfer function has poles at s = −1 ± 2i and s = 0.5. Describe the step response qualitatively and say whether the system is usable as-is.
3. Explain to a shopkeeper what an impulse response is, using a hammer tap on a hanging sign, and why knowing the tap response tells you the response to sustained pushing in a linear system.

## Summary

The Laplace transform F(s) = ∫₀^∞ e^(−st)f(t)dt turns derivatives into multiplication by s, with initial conditions built in: L{f'} = sF − f(0). ODEs become algebra; partial fractions and a small table invert the result. Poles are modes: real parts give decay or growth, imaginary parts oscillation. Steps, impulses, and transfer functions H(s) = Y(s)/U(s) are the engineering vocabulary built on this.

**What you can now do:** transform standard functions, solve first- and second-order IVPs by Laplace, and read stability, gain, and time constants from poles.

**Used later in:** control theory, signal processing, circuit analysis, and Fourier methods in the next sprint (node math-ordinary-differential-equations).
