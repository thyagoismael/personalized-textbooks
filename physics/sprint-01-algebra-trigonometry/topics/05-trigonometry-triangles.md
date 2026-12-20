# 5. Trigonometry: triangles, sine, cosine, tangent

A ladder 5 m long leans against a wall. Its foot is 3 m from the wall. How high does it reach? The ladder, wall, and ground form a right triangle: a triangle with one 90° angle. The ladder is the longest side. By the Pythagorean theorem, height² + 3² = 5², so height² = 16 and height = 4 m. Now change the question: the ladder makes a 60° angle with the ground. How high, how far? Lengths alone no longer answer. You need the bridge between angles and lengths. That bridge is trigonometry, and physics crosses it constantly: forces at angles, projectiles, waves, alternating current, optics.

## 5.1 Right triangles and Pythagoras

In a right triangle, the side opposite the right angle is the **hypotenuse**, always the longest. The other two sides are **legs**. The **Pythagorean theorem** states:

$$ hypotenuse² = leg₁² + leg₂² $$

Worked example. A rectangle is 6 m by 8 m. Its diagonal splits it into two right triangles with legs 6 and 8. Diagonal = √(36 + 64) = √100 = 10 m. The triples 3-4-5 and 6-8-10 are worth memorising; they appear in construction and in problems designed to have clean answers.

Pythagoras also works backwards: if a² + b² = c² for the longest side c, the angle opposite c is exactly 90°. Builders use this to square corners with a 3-4-5 rope. That is applied mathematics older than the theorem's name.

## 5.2 Sine, cosine, tangent: ratios that depend only on the angle

Pick one of the acute angles in a right triangle, call it θ (theta, the usual symbol for an angle). Relative to θ, the legs get names: the **opposite** side faces θ; the **adjacent** side touches θ and is not the hypotenuse.

- **Sine:** sin θ = opposite / hypotenuse
- **Cosine:** cos θ = adjacent / hypotenuse
- **Tangent:** tan θ = opposite / adjacent

Why do these deserve names? Because the ratios depend only on θ, not on the size of the triangle. Double every side and opposite/hypotenuse is unchanged: both numerator and denominator doubled. So sin 30° is one fixed number, 0.5, for every right triangle containing a 30° angle, from a rooftop to a diagram. Trigonometry is a table of such ratios, computed once, used everywhere.

Memory aid: SOH-CAH-TOA. Sine = Opposite/Hypotenuse, Cosine = Adjacent/Hypotenuse, Tangent = Opposite/Adjacent. Use it, but also know what it abbreviates.

Worked example. A ramp rises at 10° to the horizontal and is 6.0 m long along the slope. How much height does it gain, and how much horizontal distance does it cover? Height is opposite the 10° angle: height = 6.0 × sin 10° = 6.0 × 0.174 = 1.04 m. Horizontal distance is adjacent: 6.0 × cos 10° = 6.0 × 0.985 = 5.91 m. Check with Pythagoras: √(1.04² + 5.91²) = √(1.08 + 34.9) = √36.0 = 6.0 m. Consistent. Note cos 10° is near 1: a shallow ramp is almost as long horizontally as along the slope, and gains little height. The numbers match the picture in your head. When they do not, you have swapped sine and cosine — the most common trig error.

> **Misconception:** "Sine is a length." No. Sine is a ratio of two lengths, so it has no unit. sin 30° = 0.5, full stop. If your sine comes out with metres attached, you divided wrong.

## 5.3 Angles: degrees and radians

A full turn is 360 **degrees**. Physics also uses **radians**: the angle for which the arc length along a circle equals the radius. A full turn is 2π radians, so 180° = π rad and 1 rad ≈ 57.3°. Conversion: multiply degrees by π/180 to get radians; multiply radians by 180/π to get degrees.

Radians look like a nuisance now. They are not. They make formulas clean — arc length = radius × angle in radians — and calculus (PHYS-002) only works simply in radians: the derivative of sin x is cos x only when x is in radians. Learn to convert fluently and check which mode your calculator is in. A calculator in radian mode computing sin(30) gives about −0.988, not 0.5. That single setting has destroyed more homework than any concept in this topic.

## 5.4 Special angles worth knowing exactly

| θ | sin θ | cos θ | tan θ |
|---|---|---|---|
| 0° | 0 | 1 | 0 |
| 30° | 0.500 | 0.866 | 0.577 |
| 45° | 0.707 | 0.707 | 1.000 |
| 60° | 0.866 | 0.500 | 1.732 |
| 90° | 1 | 0 | undefined |

Read the table as a story. As θ grows from 0° to 90°, sine rises from 0 to 1, cosine falls from 1 to 0, and they cross at 45°. Tangent explodes toward 90° because the adjacent side shrinks to zero and division by near-zero blows up. Also note sin 30° = cos 60° and sin 60° = cos 30°. That is not coincidence: in a right triangle the two acute angles sum to 90°, and one angle's opposite side is the other's adjacent side. Topic 6 formalises this.

Exact forms: sin 45° = √2/2, cos 30° = √3/2, tan 60° = √3. Decimals are fine for physics; exact forms are for algebra. Know both exist.

## 5.5 Inverse functions: from ratio back to angle

If sin θ = 0.5, then θ = 30° (for an acute angle). The **inverse sine**, written sin⁻¹ or arcsin, undoes sine: arcsin(0.5) = 30°. Similarly arccos and arctan.

Worked example. A 5.0 m ladder reaches 4.0 m up a wall. What angle does it make with the ground? sin θ = opposite/hypotenuse = 4.0/5.0 = 0.80. θ = arcsin(0.80) ≈ 53.1°. Check: cos 53.1° ≈ 0.60, so the foot is 5.0 × 0.60 = 3.0 m from the wall. The 3-4-5 triangle again.

Notation trap: sin⁻¹(x) means arcsin, the inverse function. It does not mean 1/sin(x). The superscript −1 on a function name means inverse; on a number it means reciprocal. Context decides, and the ambiguity is genuinely bad notation that you must simply learn to read.

## 5.6 Solving triangles: the working method

To solve a right triangle means finding all sides and angles from partial information. Procedure: draw it, label hypotenuse/opposite/adjacent relative to the angle you know or want, choose the ratio containing the known and the wanted quantities, write the equation, solve, check with Pythagoras or the angle sum (angles in any triangle sum to 180°, so the acute angles sum to 90°).

Worked example. From a point 40 m from a building's base, the angle of elevation to the roof is 35°. Building height h satisfies tan 35° = h/40, so h = 40 × 0.700 = 28.0 m. Tangent was the right choice: opposite wanted, adjacent known, hypotenuse neither known nor wanted.

> **Misconception:** "I will just try sine, and if that fails, cosine." Choosing by trial wastes time and hides misunderstanding. Choose by inventory: list known, list wanted, pick the ratio containing exactly those.

## Summary

Right triangles obey Pythagoras. Sine, cosine, and tangent are unitless ratios fixed by the angle alone: opposite/hypotenuse, adjacent/hypotenuse, opposite/adjacent. Convert between degrees and radians, and mind your calculator mode. Know the special-angle table as a story, use inverse functions to recover angles, and solve triangles by inventory, not trial.

**What you can now do:** find missing sides and angles in right triangles, decompose a sloped length into vertical and horizontal parts, and check the result with Pythagoras.

**Used later in:** vectors (Topic 7), projectile motion, forces on inclines, optics, alternating current.

## Calculation exercises

1. A right triangle has legs 9 cm and 12 cm. Find the hypotenuse.
2. A 10 m rope pulls a crate at 30° above horizontal. Find the horizontal and vertical components of the pull direction as lengths: how much of the 10 m is "horizontal reach" and how much is "height"? (Use sin and cos 30°.)
3. Convert to radians: 45°, 90°, 180°, 360°. Convert to degrees: π/6, π/3, 2π.
4. In a right triangle, hypotenuse 13, one leg 5. Find the other leg, then sin, cos, tan of the angle opposite the leg of length 5.
5. A hill road climbs at 8°. A car drives 500 m along the road. How much altitude does it gain? How much horizontal distance does it cover?
6. Find θ (acute) if: (a) sin θ = 0.866, (b) cos θ = 0.5, (c) tan θ = 1.
7. From 25 m away, the angle of elevation to the top of a tower is 50°. Find the tower height. (Ignore eye height.)
8. A ladder of length 6.0 m must reach a window 5.2 m up. How far from the wall is its foot, and what angle does it make with the ground?

## Solutions

1. √(81 + 144) = √225 = **15 cm**. (3-4-5 scaled by 3.)
2. Horizontal = 10 × cos 30° = 10 × 0.866 = **8.66 m**. Vertical = 10 × sin 30° = **5.0 m**.
3. 45° = **π/4 rad** (≈0.785). 90° = **π/2**. 180° = **π**. 360° = **2π**. π/6 = **30°**, π/3 = **60°**, 2π = **360°**.
4. Other leg = √(169 − 25) = √144 = **12**. For the angle opposite the 5 side: sin = 5/13 ≈ **0.385**, cos = 12/13 ≈ **0.923**, tan = 5/12 ≈ **0.417**.
5. Altitude = 500 × sin 8° = 500 × 0.139 = **69.6 m**. Horizontal = 500 × cos 8° = 500 × 0.990 = **495 m**.
6. (a) **60°**. (b) **60°**. (c) **45°**.
7. h = 25 × tan 50° = 25 × 1.192 = **29.8 m**.
8. Foot distance = √(6.0² − 5.2²) = √(36 − 27.04) = √8.96 ≈ **2.99 m**. sin θ = 5.2/6.0 = 0.867, θ = arcsin(0.867) ≈ **60.1°**.

## Essay prompts

1. Explain why sin 30° is the same number for a triangle drawn on paper and a triangle formed by a ladder and a wall. What property of ratios makes size irrelevant?
2. Your calculator gives sin(30) = −0.988. Explain what happened, why the value is not even between 0 and 1 for an acute angle, and how you would catch this class of error without knowing the cause.
3. A ramp designer wants a gentle slope for wheelchairs: rise of 1 m over a horizontal run of 12 m. Explain, using tangent, what angle this is and why specifying the ratio is more useful on a building site than specifying the angle.
