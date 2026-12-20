# 6. Derivatives of trigonometric, exponential, and logarithm functions

A pendulum swings; its angle is roughly θ(t) = θ₀ cos(ωt). A capacitor discharges; its voltage is V(t) = V₀ e^(−t/RC). A debt compounds; a population grows; a hot object cools toward room temperature. None of these are polynomials, and the power rule does not touch them. This topic adds the remaining basic derivatives — sine, cosine, exponential, logarithm — after which, combined with Topics 3–5, you can differentiate essentially every formula in elementary physics. Two warnings govern everything here: angles must be in **radians**, and the exponential base e is not arbitrary decoration. Both warnings have reasons, and the reasons are the content.

## 6.1 Sine and cosine

$$ d/dx [sin x] = cos x $$

$$ d/dx [cos x] = −sin x $$

with x in radians. The pattern cycles with period 4: sin → cos → −sin → −cos → sin. Physically: a point moving on a unit circle, or a mass on a spring, has position like cos(ωt), velocity like −ω sin(ωt), acceleration like −ω² cos(ωt) — proportional to minus position. That last fact *is* simple harmonic motion, the equation behind pendulums, springs, and AC circuits.

Why radians are mandatory: the proof uses lim (sin h)/h = 1 as h → 0, which is true only in radians. In degrees, sin(1°) ≈ 0.01745, and (sin h)/h with h in degrees approaches π/180 ≈ 0.01745, not 1. Every derivative formula would carry an ugly π/180 factor. Radians are the units in which arc length equals radius times angle, and calculus rewards that choice by making the formulas clean. Check the derivative numerically: sin x at x = 0 has slope cos 0 = 1. Indeed sin(0.01) ≈ 0.00999983, average rate ≈ 0.99998 ≈ 1. At x = π/2, sin is at its peak, slope cos(π/2) = 0. At x = π, sin crosses downward with slope cos π = −1.

With the chain rule: d/dt [sin(ωt)] = ω cos(ωt), and d/dt [cos(ωt)] = −ω sin(ωt). The ω (angular frequency, radians per second) comes out each time. Worked example: pendulum angle θ(t) = 0.2 cos(3t) radians. Angular velocity θ′(t) = −0.6 sin(3t) rad/s, maximum magnitude 0.6 rad/s at the bottom of the swing. Angular acceleration θ′′(t) = −1.8 cos(3t) = −9θ(t). Acceleration proportional to minus displacement, constant 9 = ω². Units: rad, rad/s, rad/s² down the chain.

Tangent, for completeness: d/dx [tan x] = 1/cos²x (quotient rule on sin/cos; try it in the exercises). It blows up where cos x = 0, exactly where tan itself blows up.

> **Misconception:** "d/dx [sin x] = cos x works in degrees too, my calculator is in degree mode and sin still works." The function values work; the derivative formula does not. In degrees the correct derivative is (π/180) cos x. Every calculus formula with trig functions assumes radians. Convert first, differentiate second.

## 6.2 The exponential function and e

$$ d/dx [eˣ] = eˣ $$

The exponential eˣ is its own derivative. No other base does this: d/dx [2ˣ] = 2ˣ ln 2, and d/dx [10ˣ] = 10ˣ ln 10. The number e ≈ 2.71828 is *defined* (one of several equivalent ways) as the base whose exponential has slope 1 at x = 0, hence slope equal to its value everywhere. This is why e, not 2 or 10, is nature's base for growth and decay: a quantity whose rate is proportional to itself obeys y′ = k y, solved by y = y₀ e^(kt), with k read directly off the equation.

With the chain rule: d/dx [e^(g(x))] = e^(g(x)) · g′(x). Worked example, capacitor discharge: V(t) = 12 e^(−t/0.5) volts, t in seconds (time constant RC = 0.5 s). V′(t) = 12 e^(−2t)·(−2) = −24 e^(−2t) V/s. At t = 0: V = 12 V, falling at 24 V/s. At t = 0.5 s (one time constant): V = 12/e ≈ 4.41 V, about 37% of start — the standard check. At t = 2.5 s (five time constants): V = 12 e⁻⁵ ≈ 0.08 V, effectively discharged. The derivative is always proportional to the current value with factor −2 /s: the bigger the voltage, the faster it falls, which is why decay is fast then slow, never quite finishing.

Growth example: debt D(t) = 1000 e^(0.03t) reais, t in months (3% per month, continuous). D′(t) = 30 e^(0.03t). At t = 0 the debt grows at R$30/month. Doubling time: e^(0.03t) = 2 gives t = ln 2/0.03 ≈ 23.1 months. Note D′/D = 0.03 always: relative growth rate is the constant in the exponent. That ratio, rate over value, is the cleanest way to state any exponential process.

## 6.3 The natural logarithm

$$ d/dx [ln x] = 1/x   (x > 0) $$

The natural logarithm ln x is the inverse of eˣ: ln(eˣ) = x, e^(ln x) = x. Its derivative 1/x is worth pausing on: a transcendental function differentiates into a simple rational one. With the chain rule: d/dx [ln(g(x))] = g′(x)/g(x). This ratio — derivative over value — is called the **logarithmic derivative**, and it equals the relative (percentage) rate of change of g. If g grows 3% per month, then d/dt [ln g] = 0.03 per month, constant. Taking logs turns multiplicative growth into additive straight lines; that is why economists and biologists plot ln of quantities.

Worked example. Sound level and similar scales aside, consider pH or a sensor whose output is y = ln(x² + 1). y′ = 2x/(x² + 1). At x = 1: y′ = 1. At x = 10: y′ = 20/101 ≈ 0.198. The logarithm grows ever more slowly — derivative 1/x shrinking is the precise statement of "logarithms compress large ranges" from PHYS-001.

General bases: log₁₀ x = ln x / ln 10, so d/dx [log₁₀ x] = 1/(x ln 10). And aˣ = e^(x ln a), so d/dx [aˣ] = aˣ ln a. Both follow from the e and ln rules plus the chain rule; you never need to memorise them separately if you remember the conversion.

> **Misconception:** "d/dx [ln x] = 1/x, so d/dx [ln(3x)] = 1/(3x)." No. Chain rule: derivative of inside is 3, so d/dx [ln(3x)] = 3/(3x) = 1/x. Indeed ln(3x) = ln 3 + ln x, and the constant ln 3 vanishes. Scaling the input of a logarithm shifts the output by a constant and does not change the rate. The same trap in reverse: d/dx [e^(3x)] = 3e^(3x), not e^(3x) — scaling inside an exponential *does* multiply the rate.

## 6.4 Putting it together

You now own the full basic toolkit. A realistic physics derivative uses three rules at once. Example: damped oscillation x(t) = e^(−0.5t) cos(4t) metres — a spring with friction. Product rule outermost, chain rule inside each factor:

x′(t) = (−0.5 e^(−0.5t)) cos(4t) + e^(−0.5t)(−4 sin(4t)) = −e^(−0.5t)[0.5 cos(4t) + 4 sin(4t)] m/s.

At t = 0: x = 1 m, x′ = −0.5 m/s. The mass starts at maximum displacement but already moving inward, because the decay envelope e^(−0.5t) is shrinking even at the peak. Limiting case: remove damping (0.5 → 0) and x′ = −4 sin(4t), pure oscillation. Remove oscillation (4 → 0, cos → 1) and x′ = −0.5 e^(−0.5t), pure decay. A formula that reduces correctly in both limits is very likely right. Run these checks habitually; they cost seconds.

| f(x) | f′(x) |
|---|---|
| sin x | cos x |
| cos x | −sin x |
| tan x | 1/cos²x |
| eˣ | eˣ |
| aˣ | aˣ ln a |
| ln x | 1/x |
| log₁₀ x | 1/(x ln 10) |
| sin(g(x)) | cos(g(x)) · g′(x) |
| e^(g(x)) | e^(g(x)) · g′(x) |
| ln(g(x)) | g′(x)/g(x) |

## Exercises

1. Differentiate: (a) f(x) = 3 sin x − 2 cos x. (b) g(t) = sin(5t). (c) h(x) = cos(x²). Evaluate (b) at t = 0 and interpret if g is a position.
2. Differentiate: (a) f(x) = e^(3x). (b) g(x) = e^(−x²). (c) h(t) = 500 e^(0.02t). For (c), find value and rate at t = 0 and the doubling time.
3. Differentiate: (a) f(x) = ln(5x). (b) g(x) = ln(x² + 4). (c) h(x) = x ln x. Evaluate (c) at x = 1 and x = e.
4. Derive d/dx [tan x] using the quotient rule on sin x/cos x, simplifying with sin²x + cos²x = 1.
5. AC voltage V(t) = 311 sin(377t) volts (220 V RMS, 60 Hz; 377 ≈ 2π·60). Find V′(t), its maximum magnitude, and the units. When in the cycle is voltage changing fastest? When slowest?
6. Cooling: T(t) = 25 + 75 e^(−0.1t) °C, t in minutes (object at 100 °C in a 25 °C room). Find T(0), T′(0), and T and T′ at t = 10. Why does cooling slow down?
7. Differentiate f(x) = x² eˣ and g(x) = eˣ sin x. Evaluate g′(0). Check g′ numerically at x = 0 with h = 0.01.
8. A student in degree mode computes the derivative of sin x at x = 0 numerically: sin(0.01°) ≈ 0.0001745, divided by 0.01 gives 0.01745, and concludes the textbook's cos 0 = 1 is wrong. Resolve the dispute precisely. What is 0.01745?

## Solutions

1. (a) f′(x) = **3 cos x + 2 sin x**. (b) g′(t) = **5 cos(5t)**; g′(0) = 5 (units: position per time) — maximum speed at t = 0, since sin starts at 0 crossing upward fastest. (c) h′(x) = **−2x sin(x²)**.
2. (a) f′(x) = **3e^(3x)**. (b) g′(x) = **−2x e^(−x²)**. (c) h′(t) = 10 e^(0.02t). h(0) = **500**, h′(0) = **10 per unit time** (2% of 500). Doubling: t = ln 2/0.02 ≈ **34.7**.
3. (a) f′(x) = 5/(5x) = **1/x**. (b) g′(x) = **2x/(x² + 4)**. (c) Product rule: h′(x) = 1·ln x + x·(1/x) = **ln x + 1**. h′(1) = **1**. h′(e) = **2**.
4. tan x = sin x/cos x. Quotient: [cos x·cos x − sin x·(−sin x)]/cos²x = (cos²x + sin²x)/cos²x = **1/cos²x**.
5. V′(t) = 311 × 377 cos(377t) ≈ **117,000 cos(377t) V/s**. Maximum magnitude ≈ **117 kV/s**, occurring when cos = ±1, i.e. when V crosses zero — voltage changes fastest at zero crossing. Slowest (V′ = 0) at the peaks V = ±311 V. This is why insulation and switching care about peaks but induced interference cares about zero crossings.
6. T(0) = 25 + 75 = **100 °C**. T′(t) = −7.5 e^(−0.1t), T′(0) = **−7.5 °C/min**. At t = 10: T = 25 + 75e⁻¹ ≈ 25 + 27.6 = **52.6 °C**; T′ = −7.5e⁻¹ ≈ **−2.76 °C/min**. Cooling slows because the rate is proportional to the temperature excess over the room (75e^(−0.1t)), which itself shrinks. Newton's law of cooling.
7. f′(x) = 2x eˣ + x² eˣ = **eˣ(x² + 2x)**. g′(x) = eˣ sin x + eˣ cos x = **eˣ(sin x + cos x)**. g′(0) = **1**. Check: g(0) = 0. g(0.01) = e^0.01 sin(0.01) ≈ 1.01005 × 0.0099998 ≈ 0.010100. Average rate ≈ 1.010, close to 1.
8. Both computations are correct; they measure slope in different angle units. The textbook formula assumes radians. The student's 0.01745 is π/180, the conversion factor: in degrees, d/dx [sin x] = (π/180) cos x, and at x = 0 that is π/180 ≈ 0.01745. The dispute is a units dispute, exactly like metres versus feet. Calculus convention: radians, always, unless stated otherwise.

## Essay prompts

1. Why is e the natural base for growth and decay, rather than 2 (doubling) or 10 (decimal)? Answer in terms of the differential equation y′ = k y and what k means for each base.
2. Explain to a shopkeeper why a debt growing at a fixed percentage per month has a doubling time that does not depend on how large the debt already is, and why the derivative being proportional to the debt is the same fact.
3. What would break in physics if angles in derivative formulas were measured in degrees? Trace the π/180 factor through pendulum motion: where would it appear, and why would nature not care but engineers would?

## Summary

In radians: sin differentiates to cos, cos to −sin, cycling with period 4. The exponential eˣ is its own derivative; aˣ brings out ln a. The logarithm ln x differentiates to 1/x, and ln(g(x)) to the relative rate g′/g. Chain rule versions multiply by the inner derivative — forgetting it, and using degrees, are the two standard errors. With Topics 3–5 you can now differentiate the standard functions of physics in combination.

**What you can now do:** differentiate trig, exponential, and log functions including composites and products; compute rates for oscillation, discharge, cooling, and compound growth; run limiting-case checks on combined formulas.

**Used later in:** implicit differentiation and related rates (Topic 7), optimisation with these functions (Topic 8), oscillations and waves, RC circuits, and exponential decay throughout physics.
