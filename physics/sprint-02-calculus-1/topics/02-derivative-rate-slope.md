# 2. The derivative as rate and slope

A stone dropped from a bridge: after t seconds it has fallen about 5t² metres (using g ≈ 10 m/s², so (1/2)g = 5). After 1 second, 5 m. After 2 seconds, 20 m. After 3 seconds, 45 m. Between second 2 and second 3 it fell 25 m, an average speed of 25 m/s. But how fast was it moving *at* t = 2? Not 25 m/s — it was still speeding up during that second, so at the start of the interval it was slower than the average. Shrink the interval: from t = 2 to t = 2.1, distance goes from 20 m to 5 × 4.41 = 22.05 m, a change of 2.05 m in 0.1 s, average 20.5 m/s. From 2 to 2.01: 5 × 4.0401 = 20.2005 m, change 0.2005 m in 0.01 s, average 20.05 m/s. The averages close in on 20 m/s. That limit is the stone's speed at t = 2, and it is the **derivative** of position with respect to time.

## 2.1 Average rate, instantaneous rate

For a function f, the **average rate of change** between x = a and x = a + h is:

$$ [f(a + h) − f(a)] / h $$

The letter h is the size of the step. The numerator is the change in output, the denominator the change in input. This quotient is called a **difference quotient**. Its units are output units per input unit: metres per second, reais per unit, litres per minute.

The **derivative** of f at a, written f′(a) (read "f prime of a"), is the limit of the average rate as the step shrinks to zero:

$$ f′(a) = lim [f(a + h) − f(a)] / h as h → 0 $$

This is Topic 1's limit doing real work. Note that at h = 0 the quotient is 0/0 — undefined — exactly the situation limits exist to handle. The derivative is not the average over a zero-length interval. It is the value the averages approach.

Worked example, in full. f(t) = 5t², find f′(2). f(2 + h) = 5(2 + h)² = 5(4 + 4h + h²) = 20 + 20h + 5h². Subtract f(2) = 20: difference = 20h + 5h². Divide by h: 20 + 5h (valid for h ≠ 0). Limit as h → 0: **20**. Units: metres per second. Check against the numbers above: h = 1 gives 25, h = 0.1 gives 20.5, h = 0.01 gives 20.05. The formula 20 + 5h reproduces all three, and the limit strips away the 5h correction. Also note the pattern: at general t, the same algebra gives f′(t) = 10t. At t = 2, 20 m/s; at t = 3, 30 m/s. The derivative is itself a function — velocity as a function of time — not just a single number.

> **Misconception:** "At an instant, nothing moves, so instantaneous speed is really zero / meaningless." No. Instantaneous speed is defined by the limit of averages over shrinking intervals around that instant. A speedometer, a radar gun, and a crash reconstruction all rely on it. Zero distance in zero time is 0/0, which is precisely why the limit, not the ratio at h = 0, is the definition.

## 2.2 The derivative as slope of a tangent

Graph f. The difference quotient [f(a+h) − f(a)]/h is the slope of the straight line through two points on the curve, (a, f(a)) and (a+h, f(a+h)). Such a line is a **secant line**. As h → 0, the second point slides toward the first, and the secant line approaches a limiting line that touches the curve at (a, f(a)) with the curve's own direction there. That limiting line is the **tangent line**, and its slope is f′(a).

So the derivative has two faces, and you must be able to switch between them. As a rate: how fast the output is changing per unit input, with units. As a slope: how steep the graph is at that point. They are the same number. A position-time graph that is steep means fast; flat means stopped; sloping down means moving backward. A cost graph that is steep means each extra unit is expensive at the margin.

The tangent line itself is useful: it is the best straight-line approximation to the curve near a. Its equation is:

$$ y = f(a) + f′(a)(x − a) $$

Example: f(x) = x² at a = 3. f(3) = 9, f′(x) = 2x so f′(3) = 6. Tangent: y = 9 + 6(x − 3) = 6x − 9. At x = 3.1, tangent gives 9.6; true value 9.61. Error 0.01. At x = 3.5, tangent gives 12; true 12.25. Error grows as you move away — the approximation is local. This is the seed of Topic 8's Taylor polynomials: approximate a curve near a point by simpler shapes built from derivatives.

## 2.3 Sign, size, and units of a derivative

The sign of f′ tells direction: positive means f is increasing there, negative means decreasing, zero means momentarily flat (a peak, a valley, or a pause). The size tells steepness or speed of change. Units are always output-per-input, and checking them catches errors: if position is in metres and time in seconds, the derivative must come out in m/s. If your algebra produced m·s or metres alone, you made a mistake.

A derivative can be zero while the function is large (a full tank, momentarily neither filling nor draining) and large while the function is small (an empty tank filling fast). Value and rate are independent facts. Confusing them is the classic error behind "the debt is small, so it is not a problem" when the debt is growing at 10% per month, and behind "the car is slow" said about a car accelerating hard from rest.

> **Misconception:** "If f′(a) = 0, then f(a) = 0." No. f′ is about change, f is about amount. At the top of a thrown ball's flight, velocity is zero and height is maximal. Zero rate, large value.

## 2.4 When the derivative does not exist

The limit defining f′(a) can fail. Three standard failures. A **corner**: the graph has a sharp point, left slope and right slope differ. f(x) = |x| at x = 0: from the left slope −1, from the right slope +1. No single tangent, no derivative. Physically: a ball bouncing off a floor reverses velocity in (idealised) zero time; the position graph has a corner at impact. A **jump**: f is discontinuous at a, so it cannot have a derivative there — if the value teleports, the rate is not finite or defined. A **vertical tangent**: slope grows without bound, like the cube root function at 0. Rule of thumb: differentiable (has a derivative) implies continuous, but continuous does not imply differentiable. The corner |x| is continuous everywhere and still fails at 0.

In engineering models, corners and jumps are often idealisations: real bounces take milliseconds, real switches take microseconds. The derivative blowing up in the model is the model telling you the event is fast compared with your time scale, not that nature produced an infinite force. Read non-existence as information about the model.

## 2.5 Second derivative: rate of the rate

The derivative of the derivative is the **second derivative**, f′′(x). For position, f′ is velocity and f′′ is **acceleration**: how fast velocity itself changes. For the falling stone, f(t) = 5t², f′(t) = 10t, f′′(t) = 10 m/s², constant — gravity. On a graph, f′′ > 0 means the slope is increasing: the curve bends upward (concave up), like a bowl. f′′ < 0 means slope decreasing: bends downward, like a hilltop. Topic 8 uses the sign of f′′ to tell maxima from minima. For now, fix the chain: position → velocity → acceleration, each the derivative of the previous, units m, m/s, m/s².

## Exercises

1. For f(x) = x², use the limit definition to find f′(3). Show the algebra. Check with h = 0.1 and h = −0.1 average rates.
2. A car's position is s(t) = 3t² + 2t metres. Find its average speed from t = 1 to t = 3, and its instantaneous speed at t = 1 using the limit definition or the pattern from the text. Explain why they differ.
3. A tank's volume is V(t) = 500 − 20t + t² litres (t in minutes, valid for small t). Find V′(t) by the limit definition at general t, then V′(5). Interpret sign and units. Is the tank filling or draining at t = 5? At t = 15?
4. Find the equation of the tangent line to f(x) = x² − 4x at x = 1. Use it to estimate f(1.05) and compare with the true value.
5. A graph (described): temperature T(t) rises steeply, then levels off, then falls slowly. Sketch in words the sign and relative size of T′ in each phase. Where is T′ = 0?
6. f(x) = |x − 2|. Find f′(x) for x > 2 and x < 2. Does f′(2) exist? Is f continuous at 2?
7. Debt D(t) = 1000 + 50t² reais, t in months. Find D(0), D′(0), D(4), D′(4). A friend says at t = 0 "nothing is happening" because D′(0) = 0. Correct him precisely.
8. Position s(t) = 4t³ metres (t ≥ 0). Given that the derivative pattern will be proved in Topic 3 as s′(t) = 12t², find velocity and acceleration at t = 2, with units. Check velocity roughly by average speed from t = 2 to t = 2.01.

## Solutions

1. f(3 + h) = (3 + h)² = 9 + 6h + h². Difference quotient: (6h + h²)/h = 6 + h. Limit h → 0: f′(3) = **6**. h = 0.1: average rate 6.1 (f(3.1) = 9.61, change 0.61 over 0.1). h = −0.1: 5.9 (f(2.9) = 8.41, change −0.59 over −0.1). Both sides close in on 6.
2. s(1) = 5 m, s(3) = 27 + 6 = 33 m. Average speed = (33 − 5)/2 = **14 m/s**. Instantaneous: s′(t) = 6t + 2 (same algebra as the text), so s′(1) = **8 m/s**. They differ because the car accelerates; the average over [1, 3] includes later, faster motion, so it exceeds the speed at the start of the interval.
3. V(t + h) − V(t) = −20h + 2th + h². Divide by h: −20 + 2t + h. Limit: V′(t) = **2t − 20 L/min**. V′(5) = **−10 L/min**: draining at 10 litres per minute. V′(15) = +10 L/min: filling. The rate changes sign at t = 10, where volume is minimal. Value and rate are different facts: V(5) = 425 L and falling.
4. f(1) = −3. f′(x) = 2x − 4, so f′(1) = −2. Tangent: y = −3 − 2(x − 1) = **−2x − 1**. Estimate f(1.05) ≈ −2(1.05) − 1 = **−3.10**. True: 1.1025 − 4.2 = −3.0975. Error 0.0025. Local approximation works.
5. Steep rise: T′ large positive. Levelling: T′ positive but shrinking toward 0. Peak/plateau: T′ = **0** at the maximum temperature. Slow fall: T′ small negative. Note T itself is highest exactly where T′ crosses zero — not where T′ is largest.
6. For x > 2, f(x) = x − 2, f′(x) = **1**. For x < 2, f(x) = 2 − x, f′(x) = **−1**. At x = 2 the left and right slopes disagree: f′(2) **does not exist** (corner). f is continuous at 2: limit and value are both 0. Continuous does not imply differentiable.
7. D(0) = **R$1,000**, D′(t) = 100t, D′(0) = **0 R$/month**. D(4) = 1000 + 800 = **R$1,800**, D′(4) = **R$400/month**. Correction: at t = 0 the debt is R$1,000 and its growth rate is momentarily zero, but the rate itself is increasing (D′′ = 100 R$/month²). "Rate zero now" is not "nothing will happen"; by month 4 it grows R$400 per month and accelerating.
8. s′(t) = 12t², s′(2) = **48 m/s**. Acceleration s′′(t) = 24t, s′′(2) = **48 m/s²**. Check: s(2) = 32 m. s(2.01) = 4 × 8.120601 = 32.4824 m. Average = 0.4824/0.01 = 48.24 m/s, slightly above 48 because speed increases during the interval. Units: m, m/s, m/s² down the chain.

## Essay prompts

1. Why is the derivative defined by a limit instead of simply as "change divided by time" with a very small time, like one microsecond? What would go wrong — practically and mathematically — if physics settled for a fixed small interval?
2. Explain to a shopkeeper the difference between how much stock he has and the rate at which stock is changing, and why both numbers matter for deciding when to reorder. Give a case where stock is large but the situation is urgent, and one where stock is small but safe.
3. A bouncing ball's position graph has a corner at impact, so velocity "does not exist" at that instant in the idealised model. What does that non-existence tell you about the model rather than about the ball? What would a more realistic model show?

## Summary

The derivative f′(a) is the limit of average rates [f(a+h) − f(a)]/h as h → 0: instantaneous rate of change, and equally the slope of the tangent line. Sign gives direction, size gives steepness, units are output per input. Value and rate are independent. Corners, jumps, and vertical tangents have no derivative; differentiable implies continuous, not conversely. The second derivative is the rate of the rate: position, velocity, acceleration.

**What you can now do:** compute a derivative from the limit definition for simple polynomials, build a tangent line and use it as a local approximation, interpret sign/size/units of a rate, and recognise where a derivative fails to exist and why.

**Used later in:** every differentiation rule (Topics 3–7), optimisation (Topic 8), and kinematics/dynamics where velocity and acceleration are derivatives (PHYS-003).
