# 7. Implicit differentiation and related rates

A ladder 5 m long leans against a wall. Its foot slides away from the wall at 0.4 m/s. How fast is the top sliding down when the foot is 3 m from the wall? Nobody gives you height as a function of time. What you have is a constraint: x² + y² = 25, where x is the foot's distance and y the top's height, at every instant. Differentiate the constraint with respect to time — both x and y are functions of time, so the chain rule applies to each — and the rates must satisfy 2x·dx/dt + 2y·dy/dt = 0. At x = 3, y = 4 (3-4-5 triangle), dx/dt = 0.4: 2(3)(0.4) + 2(4)dy/dt = 0, so dy/dt = −2.4/8 = **−0.3 m/s**. The top slides down at 0.3 m/s. That is a **related rates** problem, and the technique behind it — differentiate a relation without first solving for one variable — is **implicit differentiation**. Constraints are how the physical world usually presents itself: geometry, conservation laws, circuit laws. This topic is how calculus handles constraints.

## 7.1 Implicit versus explicit

An **explicit** function gives y directly: y = √(25 − x²). An **implicit** relation ties x and y together: x² + y² = 25. The circle is not a function (two y per x), but near a specific point on the upper half, y behaves like a function of x, and it has a slope there. Implicit differentiation finds that slope without solving for y: differentiate both sides with respect to x, treating y as a function of x, so every y-term gets a chain-rule factor dy/dx. Then solve algebraically for dy/dx.

Worked example. Circle x² + y² = 25. Differentiate w.r.t. x: 2x + 2y·dy/dx = 0. Solve: dy/dx = −x/y. At the point (3, 4): slope −3/4. Check geometrically: the radius to (3, 4) has slope 4/3; tangent is perpendicular to radius, slope −3/4 (product of slopes = −1). At (0, 5), top of circle: slope 0. At (5, 0): dy/dx = −5/0, undefined — vertical tangent. One formula, correct everywhere it should be.

Worked example with a product. Curve x²y + 3y = 10. Differentiate w.r.t. x, product rule on x²y (both factors depend on x): 2x·y + x²·dy/dx + 3 dy/dx = 0. Collect dy/dx terms: (x² + 3) dy/dx = −2xy. So dy/dx = −2xy/(x² + 3). At x = 1: the curve gives y + 3y = 10, y = 2.5. Slope: −2(1)(2.5)/4 = −1.25. The procedure is mechanical: differentiate everything, treat y as y(x), collect dy/dx, solve.

> **Misconception:** "d/dx [y²] = 2y, by the power rule." No. y is a function of x, so y² is a composite: d/dx [y²] = 2y·dy/dx. The chain-rule factor is the entire point. Forgetting it is the implicit-differentiation error, twin of forgetting the inner derivative in Topic 5.

## 7.2 Related rates: the method

A related-rates problem gives a constraint linking quantities that all change with time, one rate known, another rate wanted. The method has five steps, and skipping steps is how these problems go wrong.

1. **Name variables with units.** x = distance of foot from wall (m), y = height of top (m), t = time (s).
2. **Write the constraint** that holds at all times: x² + y² = 25.
3. **Differentiate with respect to t**, chain rule on every variable: 2x dx/dt + 2y dy/dt = 0.
4. **Insert the instant's values** — only now, after differentiating. (Inserting x = 3 before differentiating would make x a constant and kill dx/dt. This is the classic fatal step.)
5. **Solve for the wanted rate**, check sign and units.

Worked example. A spherical balloon inflates; air enters at dV/dt = 100 cm³/s. How fast does the radius grow when r = 10 cm? Constraint: V = (4/3)π r³. Differentiate w.r.t. t: dV/dt = 4π r² dr/dt (Topic 5's shell). Insert: 100 = 4π(100) dr/dt, so dr/dt = 100/(400π) = 1/(4π) ≈ **0.080 cm/s**. Units: cm³/s divided by cm² is cm/s. Note dr/dt shrinks as r grows even at constant inflow: the same air spreads over a larger shell. At r = 20 cm, dr/dt ≈ 0.020 cm/s, one quarter. Inverse-square in r.

Worked example. Water pours into a conical tank (apex down), radius of the top 2 m, height 4 m, at 0.5 m³/min. How fast does the water level rise when depth h = 1 m? Water forms a smaller similar cone: radius of water surface r satisfies r/h = 2/4 = 1/2, so r = h/2. Volume V = (1/3)π r² h = (1/3)π (h/2)² h = π h³/12. Differentiate: dV/dt = (π h²/4) dh/dt. At h = 1: 0.5 = (π/4) dh/dt, dh/dt = 2/π ≈ **0.64 m/min**. At h = 3: 0.5 = (9π/4) dh/dt, dh/dt ≈ 0.071 m/min. Level rises fast when the cone is narrow, slowly when wide — exactly the behaviour of filling a funnel, and the reason a fuel gauge on a shaped tank is nonlinear.

## 7.3 Signs, and rates that surprise

Signs carry meaning: dy/dt negative is downward, shrinking, cooling. State the interpretation in words; a bare −0.3 m/s invites the reader (including future you) to misread it.

Some related rates surprise. The ladder again: dy/dt = −(x/y) dx/dt. As the ladder flattens, x → 5 and y → 0, so |dy/dt| grows without bound in the model — the top would slam down infinitely fast. Reality: the top leaves the wall, the ladder rotates and falls freely, the constraint x² + y² = 25 with both ends in contact stops holding. The mathematics announcing infinity is the model announcing its own breakdown, same lesson as Topic 2's corners. When a rate blows up, ask which assumption dies first.

Another classic: two cars approach an intersection, one from the west at 15 m/s, one from the south at 20 m/s. Distance between them z satisfies z² = x² + y². When x = 60 m, y = 80 m (so z = 100 m), dz/dt = (x dx/dt + y dy/dt)/z with dx/dt = −15, dy/dt = −20 (distances to intersection shrinking): dz/dt = (60(−15) + 80(−20))/100 = (−900 − 1600)/100 = **−25 m/s**. The cars close at 25 m/s, less than 15 + 20 = 35, because they are not moving directly toward each other; only the components along the line joining them count. That is the geometric content of the formula.

## Exercises

1. For the circle x² + y² = 100, find dy/dx in general and at the point (6, 8). Verify perpendicularity with the radius slope.
2. Find dy/dx for x³ + y³ = 6xy at the point (3, 3). (Check first that (3, 3) is on the curve.)
3. Ladder 10 m, foot sliding away at 0.5 m/s. How fast does the top descend when the foot is 6 m from the wall? When the foot is 8 m out? Comment on the trend.
4. A circular ripple expands with dr/dt = 0.2 m/s constant. Find dA/dt when r = 5 m and when r = 10 m. Area A = π r².
5. Air is pumped into a spherical balloon at 50 cm³/s. Find dr/dt when r = 5 cm, and dA/dt for surface area A = 4π r² at that moment. (Two routes for dA/dt: differentiate A, or note A = dV/dr.)
6. A 6 m ladder problem variant: the top slides *down* at 0.3 m/s when the foot is 4.8 m from the wall (ladder 6 m, so height 3.6 m). How fast is the foot moving out? Check the 3-4-5 scaling.
7. Sand pours onto a conical pile at 0.1 m³/min. The pile keeps shape height = radius/2 (h = r/2). Find dh/dt when h = 1 m. Volume of cone V = (1/3)π r² h; express V in terms of h alone first.
8. A student solves the balloon problem by substituting r = 10 into V = (4/3)π r³ first, getting V ≈ 4189 cm³, then "differentiating" to get dV/dt = 0 and concluding the radius is not growing. Identify the exact step that destroyed the problem and state the rule it violates.

## Solutions

1. 2x + 2y dy/dx = 0, dy/dx = **−x/y**. At (6, 8): **−6/8 = −0.75**. Radius slope: 8/6 ≈ 1.333. Product: −0.75 × 1.333 = −1. Perpendicular.
2. Check: 27 + 27 = 54; 6·3·3 = 54 on curve. Differentiate: 3x² + 3y² dy/dx = 6y + 6x dy/dx (product rule on 6xy). Collect: (3y² − 6x) dy/dx = 6y − 3x². dy/dx = (6y − 3x²)/(3y² − 6x). At (3, 3): (18 − 27)/(27 − 18) = −9/9 = **−1**.
3. x² + y² = 100. At x = 6: y = 8. 2(6)(0.5) + 2(8) dy/dt = 0, dy/dt = −6/16 = **−0.375 m/s**. At x = 8: y = 6. dy/dt = −(8 × 0.5)/6 = **−0.667 m/s**. The top accelerates downward as the ladder flattens; dy/dt = −(x/y)(0.5) grows as y shrinks. Model breaks before y reaches 0 (top leaves wall).
4. dA/dt = 2π r dr/dt. At r = 5: 2π(5)(0.2) = **2π ≈ 6.28 m²/s**. At r = 10: **4π ≈ 12.57 m²/s**. Doubling r doubles area growth rate at the same radial speed — longer edge, longer ring added per second.
5. dV/dt = 4π r² dr/dt. 50 = 4π(25) dr/dt, dr/dt = 50/(100π) = **1/(2π) ≈ 0.159 cm/s**. Surface: dA/dt = 8π r dr/dt = 8π(5)(1/(2π)) = **20 cm²/s**. (Note dA/dt = (2/r) dV/dt = (2/5)(50) = 20.)
6. x² + y² = 36. Differentiate: x dx/dt + y dy/dt = 0 (2s cancel). 4.8 dx/dt + 3.6(−0.3) = 0, dx/dt = 1.08/4.8 = **0.225 m/s** outward. Scaling: 3.6-4.8-6 is 3-4-5 scaled by 1.2, and dx/dt = (y/x)(0.3) = (0.75)(0.3) = 0.225.
7. r = 2h. V = (1/3)π (2h)² h = (4π/3) h³. dV/dt = 4π h² dh/dt. At h = 1: 0.1 = 4π dh/dt, dh/dt = 0.1/(4π) ≈ **0.0080 m/min**, about 8 mm per minute. The pile grows slowly in height because most new sand spreads the base. Units m³/min ÷ m² = m/min.
8. Substituting r = 10 *before* differentiating turned a changing quantity into a constant; constants have derivative zero, so the growth information was deleted by hand. Rule: **differentiate the constraint first, insert the instant's values after.** Values describe an instant; the constraint describes all instants, and only the constraint can be differentiated.

## Essay prompts

1. Why must values be inserted after differentiating, never before? Explain in terms of what a derivative is: what information does the constraint carry that a single instant's numbers do not?
2. Explain to a shopkeeper a related-rates situation in his world — for example, stock value = unit price × quantity, both changing — and why the rate of change of total value is not simply (rate of price change) × (rate of quantity change).
3. The ladder model predicts infinite downward speed as it flattens. What breaks first in reality, and what does the blow-up teach about reading mathematical models? Give another example where a formula's infinity marks a model's limit rather than nature's behaviour.

## Summary

Implicit differentiation differentiates a constraint directly, treating y as a function of x (or of t) and applying the chain rule to every term, then solving for the wanted derivative. Related rates is the same move with time: name variables, write the constraint, differentiate, insert values, solve, interpret the sign. Never insert instant values before differentiating. A rate blowing up signals the model's assumptions failing.

**What you can now do:** find slopes of implicitly defined curves, set up and solve related-rates problems (ladders, balloons, cones, approaching vehicles), and read signs and blow-ups physically.

**Used later in:** optimisation under constraints (Topic 8), conservation laws and circuit equations in physics, and any system where geometry links changing quantities.
