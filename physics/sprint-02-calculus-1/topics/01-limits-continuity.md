# 1. Limits and continuity

A delivery van covers 60 km in 1 hour. Its average speed is 60 km/h. Now shrink the measurement window. In the last 6 minutes it covered 7 km, so the average over that window is 70 km/h. In the last minute, 1.3 km: 78 km/h. In the last 6 seconds, 140 m: about 84 km/h. The windows are closing in on one instant, and the averages are closing in on one number. That number is the speed *at that instant*, even though at a single instant the van covers no distance at all. Calculus begins with this move: ask what value a quantity approaches as its input approaches some point, without ever requiring the input to equal that point. That approached value is a **limit**.

## 1.1 What a limit is

The **limit** of a function f(x) as x approaches a is the number L that f(x) gets arbitrarily close to when x is taken sufficiently close to a, from either side, without necessarily equalling a. We write:

$$ lim f(x) = L as x → a $$

Read it: "the limit of f of x as x approaches a equals L." The arrow → means "approaches". Three things in this definition matter. First, the limit is about behaviour *near* a, not *at* a. Second, x may approach from below (the left) or above (the right); for the ordinary two-sided limit, both sides must approach the same L. Third, "arbitrarily close" means: name any tolerance, however small, and x close enough to a will put f(x) within that tolerance of L. There is a precise epsilon-delta version of this sentence. You do not need it to compute. You need the idea: a limit is a value that nearby values force on us.

Worked example. Let f(x) = (x² − 1)/(x − 1). At x = 1 the expression is 0/0, which is undefined: f(1) does not exist. But near x = 1: f(0.9) = (0.81 − 1)/(−0.1) = 1.9. f(0.99) = 1.99. f(1.01) = 2.01. f(1.1) = 2.1. The values close in on 2. So the limit as x → 1 is 2, even though the function has no value at x = 1. Algebra confirms it: x² − 1 = (x − 1)(x + 1), so for x ≠ 1, f(x) = x + 1, which plainly approaches 2. Check the limiting case: at x = 0, f = 1; at x = 2, f = 3. The simplified form x + 1 matches both. The hole at x = 1 is invisible to every other point.

> **Misconception:** "0/0 means the answer is 0, or 1, or anything you like." No. 0/0 is not a number. It is a signal that direct substitution failed and the real question — what do nearby values approach? — still has to be answered. Different 0/0 expressions approach different limits: (x²−1)/(x−1) → 2, while (x²−4)/(x−2) → 4, and x/x → 1.

## 1.2 Computing limits: substitution first, then repair

Most limits you will meet are computed in one of three ways.

**Direct substitution.** If f is built from polynomials, roots, exponentials, sines and similar well-behaved pieces, and f(a) exists, then usually the limit equals f(a). Example: lim (x² + 3x) as x → 2 is 4 + 6 = 10. Try it. The nearby values agree: at x = 1.99, x² + 3x ≈ 9.93; at x = 2.01, ≈ 10.07. They close in on 10.

**Factor and cancel.** When substitution gives 0/0, the numerator and denominator share a factor that vanishes at a. Factor it out, cancel (legal because x ≠ a during the approach), then substitute. Example: lim (x² − 9)/(x − 3) as x → 3. Factor: (x − 3)(x + 3)/(x − 3) = x + 3 for x ≠ 3. Limit: 6. Size check: at x = 3.1, (9.61 − 9)/0.1 = 6.1. Correct direction, correct size.

**Multiply by a conjugate.** When square roots produce 0/0, multiply top and bottom by the conjugate — the same expression with the sign flipped. Example: lim (√(x + 4) − 2)/x as x → 0. Multiply by (√(x+4) + 2)/(√(x+4) + 2). The numerator becomes (x + 4) − 4 = x. Cancel x: the expression equals 1/(√(x+4) + 2) for x ≠ 0. Limit: 1/(2 + 2) = 1/4. Check numerically: at x = 0.04, √(4.04) ≈ 2.0100, so (0.0100)/0.04 ≈ 0.249. Yes, near 0.25.

Two limit laws make larger expressions manageable: the limit of a sum is the sum of the limits, and the limit of a product is the product of the limits, provided each limit exists. In practice this is why substitution works piece by piece.

## 1.3 One-sided limits and behaviour at infinity

A **one-sided limit** restricts the approach to one side: x → a⁻ means from below, x → a⁺ means from above. Consider a thermostat, or a postage price that jumps at 1 kg. Prices just below 1 kg approach one value; prices just above approach a higher one. The two-sided limit does not exist, because the sides disagree. "Does not exist" is a legitimate, informative answer. It tells you there is a jump.

Limits at infinity describe long-run behaviour: lim f(x) as x → ∞ asks what f approaches for very large x. Example: a tank being filled toward a maximum level, or the average cost per unit when a fixed cost is spread over more units. If total cost is C(n) = 1000 + 5n reais for n units, average cost is C(n)/n = 1000/n + 5. As n → ∞, 1000/n → 0, so average cost approaches R$5 per unit — the variable cost. It never quite reaches R$5, because the fixed cost never fully vanishes, but it gets as close as you like. Units check: reais divided by units is reais per unit. Limiting case: n = 1000 gives R$6; n = 100,000 gives R$5.01. Correct.

The technique for rational functions at infinity: divide numerator and denominator by the highest power of x. Example: (3x² + x)/(x² − 5) as x → ∞. Divide through by x²: (3 + 1/x)/(1 − 5/x²) → 3/1 = 3. The highest-degree terms dominate; the rest become negligible. If the numerator's degree is higher, the limit is infinite (the function grows without bound). If lower, the limit is 0.

> **Misconception:** "Infinity is a very large number, so I can substitute it." No. Infinity is not a number and x never equals it. "x → ∞" means x grows beyond any bound you name. The question is always what f(x) approaches during that growth, never a value at a final point.

## 1.4 Continuity: no jumps, no holes, no surprises

A function f is **continuous at a** if three conditions hold: f(a) exists; the limit as x → a exists; and they are equal. In plain terms: the value the function approaches is the value it takes. You can draw the graph through that point without lifting the pen.

Failures come in three kinds. A **hole**: the limit exists but f(a) is missing or different — like (x²−1)/(x−1) at x = 1, where the limit is 2 but there is no value. A **jump**: left and right limits differ — the postage price at 1 kg. An **infinite discontinuity**: values blow up near a — 1/x near x = 0, where the left side dives to −∞ and the right side climbs to +∞.

Physical quantities are usually continuous, and that is a deep fact, not a convenience. Position cannot teleport. Temperature of a metal bar cannot jump from 20 °C to 90 °C at one instant without passing through every value between; heating takes time. The **Intermediate Value Theorem** formalises this: if f is continuous on an interval and takes values below and above some target, it takes the target value somewhere in between. If a continuous temperature reading goes from 20 °C to 90 °C, it was 55 °C at some moment. Engineers use this in reverse: a control system that must cross a threshold will cross it, so design for the crossing.

But some real things do jump, and the model should say so. A digital counter jumps. A switch is on or off. A price table jumps. Continuity is a modelling choice: use it when the physical process is gradual, refuse it when the process is genuinely discrete.

Worked example. A water tariff: R$4 per cubic metre for usage up to 10 m³, then R$7 per cubic metre for all usage above 10 m³ (the higher rate applies to everything, a common punitive design). Cost at exactly 10 m³: R$40. Just above 10, say 10.1 m³: 7 × 10.1 = R$70.70. The left limit at 10 is 40, the right limit is 70. Jump discontinuity of R$30. A customer using 10.1 m³ pays R$30.70 more than one using 10.0. That is not a rounding issue; it is the tariff's structure, visible only because we checked both sides. A better-designed tariff charges the higher rate only on the excess, making cost continuous (though its slope still jumps — Topic 2 will care about that).

## 1.5 Why physics needs limits

Every instantaneous rate in physics is a limit: velocity, acceleration, current (charge per unit time, in the limit), power, the slope of a curve, the density at a point. Average rates over intervals are measurable. Instantaneous rates are what laws of nature are written in: Newton's second law relates force to acceleration *now*, not averaged over the last minute. The limit is the bridge between the measurable average and the law's instantaneous quantity. When you see a derivative in Topic 2, it will be exactly this bridge, built once and then used everywhere.

## Exercises

1. Compute lim (2x² − 3x + 1) as x → 2 by substitution, then check with x = 1.99 and x = 2.01 (calculator allowed).
2. Compute lim (x² − 16)/(x − 4) as x → 4 by factoring. State f(4) for the original expression.
3. Compute lim (x² + 2x − 8)/(x − 2) as x → 2.
4. Compute lim (√(x + 9) − 3)/x as x → 0 using the conjugate. Check numerically at x = 0.01.
5. A function is defined as f(x) = x + 1 for x < 2, f(2) = 5, f(x) = x + 1 for x > 2. Find the left limit, right limit, two-sided limit, and f(2) at x = 2. Is f continuous at 2? What kind of discontinuity?
6. Compute lim (5x² − 2x)/(x² + 4) as x → ∞. Then compute the value at x = 100 and compare.
7. Average cost: total cost C(n) = 2400 + 8n reais. Write average cost per unit, find its limit as n → ∞, and find n where average cost is R$10. Interpret.
8. A metal rod's temperature at one end rises continuously from 25 °C to 180 °C over an hour. A solder joint on it melts at 138 °C. Must the joint have melted at some moment? Name the theorem and the assumption it needs. What could make the assumption fail in practice?

## Solutions

1. Substitution: 2(4) − 6 + 1 = **3**. At x = 1.99: 2(3.9601) − 5.97 + 1 = 7.9202 − 4.97 = 2.9502. At x = 2.01: 2(4.0401) − 6.03 + 1 = 8.0802 − 5.03 = 3.0502. Values close in on 3 from both sides.
2. x² − 16 = (x − 4)(x + 4). For x ≠ 4 the expression equals x + 4. Limit = **8**. f(4) is **undefined** (0/0). The limit exists; the value does not. Hole discontinuity.
3. Factor: x² + 2x − 8 = (x + 4)(x − 2). Cancel (x − 2): equals x + 4 for x ≠ 2. Limit = **6**. Check x = 2.1: (4.41 + 4.2 − 8)/0.1 = 0.61/0.1 = 6.1.
4. Multiply by (√(x+9) + 3)/(√(x+9) + 3): numerator becomes (x + 9) − 9 = x. Cancel x: 1/(√(x+9) + 3). Limit x → 0: 1/(3 + 3) = **1/6 ≈ 0.167**. At x = 0.01: √(9.01) ≈ 3.00167, so 0.00167/0.01 ≈ 0.167.
5. Left limit: 2 + 1 = **3**. Right limit: **3**. Two-sided limit: **3**. f(2) = **5**. Not continuous: the limit (3) differs from the value (5). Hole-type (removable) discontinuity — redefine f(2) = 3 and it becomes continuous.
6. Divide by x²: (5 − 2/x)/(1 + 4/x²) → **5**. At x = 100: (50,000 − 200)/(10,000 + 4) = 49,800/10,004 ≈ 4.978. Close to 5, slightly below.
7. Average cost A(n) = (2400 + 8n)/n = 2400/n + 8 reais per unit. Limit as n → ∞: **R$8**, the variable cost per unit; the fixed R$2,400 spreads thinner and thinner. A(n) = 10 gives 2400/n = 2, so **n = 1,200 units**. Below 1,200 units the fixed cost pushes average cost above R$10.
8. Yes. By the **Intermediate Value Theorem**, a continuous temperature going from 25 °C to 180 °C takes every intermediate value, including 138 °C, so the joint reached melting point. The assumption is continuity of the rod's temperature over time. It could fail if the sensor/rod is replaced, the joint is thermally insulated from the measured point, or heating is so local that the joint's own temperature never followed the end's temperature — the theorem is about the function you actually have, not the one you wish you had.

## Essay prompts

1. Why does physics need instantaneous velocity at all? Average velocity over an interval is measurable and simpler. What would break in Newton's laws if only averages existed?
2. Explain to a shopkeeper what a jump discontinuity in a price table means for a customer just above the threshold, using the water tariff example or one of your own. How would you redesign the tariff to remove the jump, and what new problem (if any) does your redesign create?
3. A student says: "The limit of (x²−1)/(x−1) as x → 1 cannot be 2, because you can never divide by zero, so the expression means nothing near 1 either." Identify exactly where this reasoning goes wrong. What is true in it?

## Summary

A limit is the value nearby outputs force on us as the input approaches a point, whether or not the function has a value there. Compute by substitution when possible; when substitution gives 0/0, factor and cancel or use a conjugate. One-sided limits expose jumps; limits at infinity describe long-run behaviour, with the highest-degree terms dominating. Continuity means limit equals value — no holes, no jumps — and guarantees intermediate values are taken.

**What you can now do:** compute limits by substitution, factoring, and conjugates; read one-sided behaviour; find long-run limits of rational functions and average costs; classify discontinuities and say what they mean physically.

**Used later in:** the derivative itself (Topic 2, this sprint), and every instantaneous rate in kinematics and dynamics (PHYS-003 onwards).
