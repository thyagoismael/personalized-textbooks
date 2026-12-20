# 2. Equations: solving for the unknown

A shop sells bread at R$0.80 per unit and pays R$120 per day in fixed costs: rent, gas, electricity. How many units must it sell just to break even? Call the unknown number of units x. Revenue is 0.80x. Break-even means revenue equals cost: 0.80x = 120. Divide both sides by 0.80: x = 150 units. That is an equation doing its job. You state a condition that must hold, name the unknown, and manipulate the statement until the unknown stands alone. Physics is mostly this, with better costumes: given a relation between quantities, find the one you do not know.

## 2.1 What an equation is

An **equation** is a statement that two expressions are equal. A **variable** is a symbol standing for a number, known or unknown. To **solve** an equation is to find every value of the variable that makes the statement true.

The one rule that generates all the others: whatever you do to one side, do to the other. Add 5 to both sides, multiply both sides by 3, square both sides — equality survives, because equal quantities treated identically stay equal. Every solving step is this rule. There is no "move it to the other side and change the sign" magic. That shortcut is the rule in disguise: subtracting a term from both sides makes it disappear from one side and appear, negated, on the other.

Worked example. Solve 3x + 7 = 22. Subtract 7 from both sides: 3x = 15. Divide both sides by 3: x = 5. Check by substitution: 3 × 5 + 7 = 22. Correct. Always check. Substitution takes five seconds and catches most slips.

## 2.2 Undoing operations, in reverse order

Expressions are built by operations. Solving undoes them, last-built first, like unstacking boxes. In 3x + 7, x was multiplied by 3, then 7 was added. Undo the addition first, then the multiplication.

Each operation has an inverse: addition undoes subtraction, multiplication undoes division, squaring undoes square root, and — Topic 4 — logarithms undo exponentiation. Solving is choosing the right inverse at each step.

Worked example, from physics. Distance under constant acceleration from rest: d = (1/2) a t². A dropped tool falls d = 5.0 m with a = 9.8 m/s². Find the fall time t. Multiply both sides by 2: 2d = a t². Divide by a: t² = 2d/a. Take the square root: t = √(2d/a) = √(10/9.8) = √1.02 ≈ 1.01 s. Note the units: d/a has units m / (m/s²) = s², and the square root gives seconds. The units confirm the algebra. Also note the negative root, t = −1.01 s, was discarded: time before the drop is not what was asked. Mathematics offers both roots; the physical question selects one. Remember this pattern. It returns constantly.

> **Misconception:** "Taking the square root gives one answer." It gives two, positive and negative, because (−3)² = 3² = 9. Discarding one is a physical decision, and you should be able to say why you discarded it.

## 2.3 Rearranging formulas: solve once, use forever

Physics hands you formulas with the unknown in the wrong place. Rearranging symbolically, before inserting numbers, is faster and safer: one rearrangement serves every set of numbers, and the units stay visible as a check.

Worked example. Ohm's law: V = I R, voltage equals current times resistance. You need current: divide both sides by R, giving I = V/R. With V = 12 V and R = 4 Ω, I = 3 A. Units: V/Ω = A, by definition of the ohm. Consistent.

Worked example, harder. Kinetic energy: E = (1/2) m v². Solve for v. Multiply by 2: 2E = m v². Divide by m: v² = 2E/m. Root: v = √(2E/m). A 2.0 kg object with E = 100 J: v = √(200/2) = √100 = 10 m/s.

The method never changes. Identify where the unknown sits. Apply inverse operations, outermost first, to both sides. Stop when it stands alone.

## 2.4 Fractions, proportions, and cross-multiplication

A **proportion** states two ratios are equal: a/b = c/d. Multiply both sides by b and by d and you get a d = b c. That is all "cross-multiplication" is.

Worked example. A recipe for 4 people uses 300 g of flour. For 6 people: x/6 = 300/4, so 4x = 1,800, x = 450 g. Check the size: 6 people is 1.5 times 4, and 450 is 1.5 times 300. Consistent.

Danger case: the unknown in a denominator. Solve 12/x = 3. Multiply both sides by x: 12 = 3x, so x = 4. But note the hidden condition: x cannot be 0, because division by zero is undefined. Equations with denominators carry forbidden values. State them.

## 2.5 Inequalities: when "equal" is not the question

An **inequality** states one side is larger than the other: 0.80x > 120 means the shop profits. Solving works like equations, with one exception: multiplying or dividing both sides by a negative number reverses the inequality sign.

Why? Take 2 < 5. Multiply by −1: −2 and −5. On the number line, −2 is to the right of −5, so −2 > −5. The order flipped because negation mirrors the line. Forget this rule and every inequality with a negative coefficient comes out backwards.

Worked example. Solve −2x + 6 > 10. Subtract 6: −2x > 4. Divide by −2 and flip: x < −2. Check with x = −3: −2(−3) + 6 = 12 > 10. Correct. Check with x = 0: 6 > 10 is false, and 0 is indeed not less than −2. Consistent.

## 2.6 Word problems: translation is the skill

The hard part is rarely the algebra. It is translating a situation into an equation. Use a fixed procedure.

- Name the unknown, with its unit. "Let x = number of units sold per day."
- Write the condition in words. "Revenue equals fixed cost plus variable cost."
- Translate each phrase into symbols, checking units as you go.
- Solve. Then check: substitution, units, and size against reality.

Worked example. A taxi charges R$6 fixed plus R$2.50 per kilometre. A ride costs R$41. How far? Let d = distance in km. Condition: 6 + 2.50 d = 41. Subtract 6: 2.50 d = 35. Divide: d = 14 km. Check: 6 + 35 = 41. Size: plausible.

If your equation's units do not match on both sides, the translation is wrong. Fix the translation, not the arithmetic.

## Summary

An equation states equality; solving applies inverse operations to both sides until the unknown stands alone. Undo operations in reverse order. Rearrange formulas symbolically before inserting numbers. Watch for forbidden values in denominators, sign flips in inequalities, and negative roots that physics may or may not accept. Always check by substitution, units, and size.

**What you can now do:** solve linear equations and simple formula rearrangements, translate a word problem into an equation with units attached, and verify the answer three ways.

**Used later in:** mechanics (solving for time, velocity, force), electricity (Ohm's law), and every node after.

## Calculation exercises

1. Solve: (a) 5x − 9 = 16, (b) 2(x + 3) = 14, (c) x/4 + 2 = 7.
2. Solve for the named variable: (a) v = v₀ + a t, solve for t. (b) P = F/A, solve for F. (c) T = 2π√(L/g), solve for L.
3. A car travels at constant speed. d = v t. It covers 150 km in 2.5 h. Find v. Then find the time for 210 km at the same speed.
4. Solve 20/(x − 2) = 5. State the forbidden value.
5. Solve the inequality 3x − 4 ≤ 11. Then solve −4x > 12.
6. A plumber charges R$80 for the visit plus R$60 per hour. The bill is R$260. How many hours? Write the equation first, with units.
7. Using E = (1/2) m v², find v when m = 0.50 kg and E = 25 J. Check units inside the square root.
8. A tank drains at 3 litres per minute. It starts with 200 litres. Write an equation for the volume V after t minutes. When is it empty? When does it hold 50 litres?

## Solutions

1. (a) 5x = 25, **x = 5**. (b) x + 3 = 7, **x = 4**. (c) x/4 = 5, **x = 20**.
2. (a) a t = v − v₀, so **t = (v − v₀)/a**. (b) **F = P A**. (c) Square both sides: T² = 4π² L/g. Multiply by g, divide by 4π²: **L = g T²/(4π²)**.
3. v = 150/2.5 = **60 km/h**. t = 210/60 = **3.5 h**.
4. Multiply both sides by (x − 2): 20 = 5(x − 2) = 5x − 10, so 5x = 30, **x = 6**. Forbidden: **x = 2** (denominator zero). Check: 20/(6−2) = 20/4 = 5. Correct.
5. 3x ≤ 15, **x ≤ 5**. Divide by −4 and flip: **x < −3**.
6. Let h = hours. 80 + 60h = 260 (reais = reais + (reais/hour) × hours). 60h = 180, **h = 3 hours**.
7. v = √(2E/m) = √(50/0.50) = √100 = **10 m/s**. Units: J/kg = (kg·m²/s²)/kg = m²/s²; root gives m/s. Correct.
8. V = 200 − 3t (litres). Empty: 3t = 200, **t ≈ 67 minutes**. V = 50: 3t = 150, **t = 50 minutes**.

## Essay prompts

1. "Move it to the other side and change the sign" is a shortcut, not a rule. Explain what operation the shortcut hides, and give an example where applying the shortcut blindly to a multiplication would produce a wrong answer.
2. In the falling-tool example, mathematics gave t = ±1.01 s and we kept only the positive root. Explain why the negative root exists, and describe a physical question about the same motion where the negative root would be the meaningful one.
3. A student solves −2x > 4 and writes x > −2. Explain, using the number line, exactly where the reasoning broke. Why does negation reverse order?
