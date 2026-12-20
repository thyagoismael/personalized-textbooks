# 1. First-order ODEs: separable equations

A tank drains through a hole at its bottom. The higher the water, the faster it leaves. You do not directly know the height as a function of time, h(t). You know a rule for its rate of change: dh/dt = −k√h, where k > 0 depends on the hole and the tank. That rule is the physics. The function h(t) is what you want. An equation that relates an unknown function to its derivatives is a **differential equation**. Because h depends on one variable, t, it is an **ordinary differential equation**, or ODE. If it depended on several variables and partial derivatives, it would be a partial differential equation, a later sprint.

This sprint is the bridge from calculus to physics. Newton's second law, circuits, cooling, vibrations, and control systems all arrive first as ODEs. Solving them means recovering the function from the rule for its rate. Sometimes that is exact and clean. Sometimes only a numerical approximation exists. Knowing which case you are in is part of competence.

## 1.1 Order, solution, initial condition

The **order** of an ODE is the highest derivative present. dy/dx = 2xy is first order. d²y/dx² + y = 0 is second order. A **solution** is a function that makes the equation true for every x in some interval. A **general solution** contains arbitrary constants, usually one per order: one constant for first order, two for second. A **particular solution** has those constants fixed. An **initial condition** such as y(0) = 3 fixes the constant by stating the value at one point. An equation plus initial conditions is an **initial-value problem**, or IVP.

Check solutions by substitution. Claim: y = 3e^(x²) solves dy/dx = 2xy with y(0) = 3. Differentiate: dy/dx = 3e^(x²)·2x = 2x·(3e^(x²)) = 2xy. And y(0) = 3e⁰ = 3. Both conditions hold. This check is not decoration. It is the definition, and it catches most algebra errors in seconds.

Units also check. In dh/dt = −k√h, the left side is metres per second. So k√h must be metres per second, meaning k carries units m^(1/2)/s. If your k comes out dimensionless, you have lost something. Limiting behaviour checks too: as h → 0, dh/dt → 0. A nearly empty tank drains slowly. Plausible.

> **Misconception:** "A differential equation is solved by integrating both sides once, like an ordinary integral." Only if the right side is a known function of x alone. In dy/dx = 2xy the right side contains the unknown y itself. Integrating 2xy with respect to x while treating y as constant is wrong, because y changes with x. The methods in this sprint exist precisely to handle the unknown appearing on both sides.

## 1.2 What separable means

A first-order ODE is **separable** if it can be written as dy/dx = f(x)g(y): a factor depending only on x times a factor depending only on y. Then, provided g(y) ≠ 0, divide and rearrange:

dy/g(y) = f(x) dx, then ∫ dy/g(y) = ∫ f(x) dx + C.

This looks like treating dy/dx as a fraction. It is not a proof, but it is reliable bookkeeping: it is the chain rule and substitution from Calculus I run in reverse. The constant C appears once, on one side; putting constants on both sides adds nothing.

Worked example 1. Solve dy/dx = 2xy, y(0) = 3. Separate: dy/y = 2x dx, assuming y ≠ 0. Integrate: ln|y| = x² + C. Exponentiate: |y| = e^C e^(x²). Absorb the sign into a new constant A, which can be any nonzero number: y = Ae^(x²). The initial condition gives A = 3, so y = 3e^(x²). Check by substitution as above. Note also y = 0 is a solution of the equation, lost when we divided by y. It does not satisfy y(0) = 3, so it is irrelevant here, but in general: every division by an expression in y can discard constant solutions. Check them separately.

Worked example 2, the draining tank. dh/dt = −k√h, h(0) = h₀. Separate: dh/√h = −k dt. Integrate: 2√h = −kt + C. At t = 0, C = 2√h₀. So √h = √h₀ − kt/2, and h(t) = (√h₀ − kt/2)², valid until h reaches zero at t = 2√h₀/k. Check: dh/dt = 2(√h₀ − kt/2)(−k/2) = −k(√h₀ − kt/2) = −k√h. Correct. Limiting behaviour: h decreases, faster at first, flattening near empty, reaching zero in finite time. After that time the formula would start increasing again, which is physically false; the model stops at empty. A formula has a domain. Respect it.

Numbers: h₀ = 1.00 m, k = 0.010 m^(1/2)/s. Emptying time t = 2(1)/0.010 = 200 s. At t = 100 s, √h = 1 − 0.5 = 0.5, so h = 0.25 m. Half the time, quarter of the height. If you expected 0.50 m, your intuition was linear; the equation is not.

## 1.3 Growth, decay, and the exponential

The most important separable equation is dy/dt = ky. Separate: dy/y = k dt, ln|y| = kt + C, y = Ae^(kt). If k > 0, exponential growth: bacteria, compound interest, a chain reaction below control. If k < 0, exponential decay: radioactive nuclei, a discharging capacitor, drug concentration. The **time constant** for decay, written τ (tau), is defined by k = −1/τ, so y = Ae^(−t/τ). After one time constant, y falls to e⁻¹ ≈ 0.368 of its start. After 3τ, to e⁻³ ≈ 0.050. After 5τ, under 1%. Engineers use τ constantly because "about five time constants to settle" is a usable rule.

Half-life is the same fact in other clothing. Solve e^(−t/τ) = 1/2: t = τ ln 2 ≈ 0.693τ. If a sample halves every 10 days, τ ≈ 14.4 days. Do not confuse the two numbers; they differ by 44%.

Worked example 3. A culture doubles every 3 hours. Starting with 1000 cells, how many after 10 hours, assuming unlimited food? y = 1000e^(kt), doubling means e^(3k) = 2, so k = ln 2/3 ≈ 0.231 per hour. At t = 10: y = 1000e^(2.31) ≈ 1000 × 10.1 ≈ 10,100. Check by doublings: 10 hours is 3.33 doublings, 2^(3.33) ≈ 10.1. Same answer, two routes. Limiting behaviour exposes the model's lie: unlimited growth cannot continue in a finite dish. Topic 3 adds the ceiling.

> **Misconception:** "Exponential growth means fast growth." No. It means growth rate proportional to current size. With small k it can be slow for a long time, then suddenly large. The danger and the usefulness both come from that shape: flat, then steep, with no warning plateau.

## 1.4 When solutions blow up

Solve dy/dx = y², y(0) = 1. Separate: dy/y² = dx, so −1/y = x + C. y(0) = 1 gives C = −1, hence y = 1/(1 − x). Check: dy/dx = 1/(1 − x)² = y². Correct. But at x = 1 the solution explodes to infinity. The equation is innocent-looking; the solution has a finite lifespan. Physically, a model predicting infinite temperature or infinite population in finite time is announcing its own breakdown before that point. Blow-up is information: some effect you omitted — saturation, resistance, depletion — must intervene.

Contrast dy/dx = y, whose solution e^x exists for all x, and dy/dx = √y, whose solutions can reach zero and stay there, so uniqueness can fail: y = 0 and y = x²/4 both satisfy dy/dx = √y with y(0) = 0 (check the second: dy/dx = x/2, √y = |x|/2, equal for x ≥ 0). Same equation, same starting point, two futures. That happens when the right side is not smooth enough at the starting value. You do not need the full theorem now. You need the habit: state the interval, check the constant solutions you divided away, and ask whether the answer stays finite and physical.

## Exercises

1. Solve dy/dx = 3y with y(0) = 2. Check by substitution.
2. Solve dy/dx = x/y with y(0) = 2, taking y > 0.
3. Solve dy/dx = xe^(−y) with y(0) = 0.
4. Solve dy/dx = y² with y(0) = 1/2. At what x does it blow up?
5. A quantity obeys dy/dt = −y/5 (t in minutes), y(0) = 100. Find y(t), the time constant, and the half-life.
6. Solve dy/dx = x²/y with y(0) = 3, y > 0.
7. Solve dy/dx = y sin x with y(0) = 1. What is the largest value y reaches?
8. Solve dy/dx = (1 + y)/(1 + x) with y(0) = 0, for x > −1. Check by substitution.

## Solutions

1. dy/y = 3 dx, ln|y| = 3x + C, y = Ae^(3x), A = 2, so y = 2e^(3x). Check: dy/dx = 6e^(3x) = 3(2e^(3x)) = 3y, and y(0) = 2. Correct.
2. y dy = x dx, y²/2 = x²/2 + C, y² = x² + 2C. y(0) = 2 gives 4 = 2C, so y² = x² + 4, y = √(x² + 4). Check: dy/dx = x/√(x² + 4) = x/y. Correct. As x grows, y ≈ |x|: the curve approaches straight lines.
3. e^y dy = x dx, e^y = x²/2 + C. y(0) = 0 gives C = 1, so e^y = 1 + x²/2, y = ln(1 + x²/2). Check: dy/dx = (x)/(1 + x²/2) = xe^(−y), since e^(−y) = 1/(1 + x²/2). Correct.
4. dy/y² = dx, −1/y = x + C. y(0) = 1/2 gives −2 = C, so 1/y = 2 − x, y = 1/(2 − x). Blow-up at x = 2. Check: dy/dx = 1/(2 − x)² = y². Correct on x < 2.
5. y = 100e^(−t/5). Time constant τ = 5 min. Half-life = 5 ln 2 ≈ 3.47 min. Check at t = 5: y = 100e⁻¹ ≈ 36.8, below half, consistent with half-life under 5 min.
6. y dy = x² dx, y²/2 = x³/3 + C. y(0) = 3 gives 9/2 = C, so y² = 2x³/3 + 9, y = √(2x³/3 + 9). Check: 2y dy/dx = 2x², so dy/dx = x²/y. Correct.
7. dy/y = sin x dx, ln y = −cos x + C. y(0) = 1 gives 0 = −1 + C, C = 1, so y = e^(1 − cos x). Largest when cos x = −1: y = e² ≈ 7.39. Check: dy/dx = e^(1 − cos x) sin x = y sin x. Correct. The solution oscillates in size but never crosses zero.
8. dy/(1 + y) = dx/(1 + x), ln(1 + y) = ln(1 + x) + C. y(0) = 0 gives C = 0, so 1 + y = 1 + x, y = x. Check: dy/dx = 1 and (1 + y)/(1 + x) = (1 + x)/(1 + x) = 1. Correct.

## Essay prompts

1. Why does dividing by g(y) risk losing solutions, and how do you recover them? Give an example where the lost solution is the physically correct one.
2. A model predicts blow-up in finite time. What does that tell you about the model, not about nature? Use the draining tank or dy/dx = y².
3. Explain to a shopkeeper what a time constant is, using stock that sells at a rate proportional to how much is on the shelf. Why is "five time constants" a practical rule?

## Summary

An ODE relates a function to its derivatives; order is the highest derivative; initial conditions fix the constants. Separable equations dy/dx = f(x)g(y) are solved by separating and integrating, checking for constant solutions divided away. dy/dt = ky gives exponential growth or decay with time constant τ and half-life τ ln 2. Solutions can blow up or stop being physical; state the interval.

**What you can now do:** solve separable first-order IVPs, verify by substitution, and read growth, decay, and draining models with units and limits.

**Used later in:** Topic 2 (linear equations), Topic 3 (applications), and mechanics, circuits, and thermodynamics throughout the graph (node math-ordinary-differential-equations).
