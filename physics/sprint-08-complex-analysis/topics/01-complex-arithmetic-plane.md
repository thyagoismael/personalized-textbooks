# 1. Complex Arithmetic and the Complex Plane

A motor connected to 120 V AC draws current that does not peak at the same instant as the voltage. If you record only sizes — 120 V, 4 A — you lose the timing offset, and with it the real power. A complex number stores two numbers at once: size along one axis and size along a second, perpendicular axis. That pair is exactly what a timing offset needs. This sprint is mostly about that practical trick, plus the mathematics that makes it trustworthy. Complex numbers are not decoration. They are the working tool for AC circuits, waves, oscillations, signals, and much of physics.

Start with the equation x² = −1. No real number solves it, because squaring a real number never gives a negative result. Mathematics faced two options: declare the equation unsolvable forever, or extend the number system so it has a solution and check that the extension stays consistent. The extension won. Define a new unit, written **i**, by the single rule

i² = −1.

A **complex number** is then any expression

z = a + bi,

where a and b are real numbers. The number a is the **real part**, written Re(z) = a. The number b is the **imaginary part**, written Im(z) = b. Note carefully: the imaginary part is b, a real number, not bi. The word "imaginary" is a historical accident from the 1600s, when these numbers were distrusted. Nothing here is less real than a negative number or a fraction; all are inventions that proved consistent and useful. Engineers often write j instead of i, because i already means current. The mathematics is identical. This sprint uses i, and flags j where circuits appear.

## The complex plane

Plot z = a + bi as the point (a, b) in a plane: horizontal axis for the real part, vertical axis for the imaginary part. This is the **complex plane**, also called the Argand plane. The number 3 + 4i is the point three units right and four units up. The number −2i is two units straight down. Real numbers live on the horizontal axis (b = 0); purely imaginary numbers live on the vertical axis (a = 0).

Two quantities describe a point besides its coordinates. The **modulus** (or absolute value) |z| is its distance from the origin. By Pythagoras,

|z| = √(a² + b²).

For 3 + 4i, |z| = √(9 + 16) = 5. The **argument** arg(z) is the angle from the positive real axis, measured counterclockwise. For 3 + 4i, tan(arg) = 4/3, so arg ≈ 53.13°. Topic 2 builds everything on these two quantities. For now, hold the picture: a complex number is an arrow from the origin, with a length and a direction. Addition will move arrows tip-to-tail, exactly like vectors. Multiplication will do something vectors cannot: rotate and scale. That extra power is the whole point.

## Addition, subtraction, and the conjugate

Add component by component:

(a + bi) + (c + di) = (a + c) + (b + d)i.

Example: (3 + 4i) + (1 − 2i) = 4 + 2i. Geometrically this is vector addition. Subtraction is the same with signs flipped: (3 + 4i) − (1 − 2i) = 2 + 6i. Check by adding back: (2 + 6i) + (1 − 2i) = 3 + 4i. Correct.

The **conjugate** of z = a + bi is z* = a − bi (also written with a bar over z). It is the mirror image across the real axis: same length, opposite angle. For 3 + 4i the conjugate is 3 − 4i. Conjugates matter because

z · z* = (a + bi)(a − bi) = a² + b² = |z|²,

a non-negative real number. Check with 2 − 3i: (2 − 3i)(2 + 3i) = 4 + 9 = 13, and |2 − 3i|² = 4 + 9 = 13. This identity is the key to division, and later to power calculations in circuits, where average power comes from a voltage times the conjugate of a current.

## Multiplication: where rotation hides

Multiply as if i were an ordinary variable, then replace i² by −1:

(a + bi)(c + di) = ac + adi + bci + bdi² = (ac − bd) + (ad + bc)i.

Worked example: (3 + 4i)(1 − 2i) = 3 − 6i + 4i − 8i² = 3 − 2i + 8 = 11 − 2i. Check the modulus: |3 + 4i| = 5 and |1 − 2i| = √5 ≈ 2.236, so the product should have modulus 5√5 ≈ 11.18. And |11 − 2i| = √(121 + 4) = √125 ≈ 11.18. It matches. This is not a coincidence: |zw| = |z||w| always. Lengths multiply. Angles, as Topic 2 shows, add.

The simplest multiplication shows the geometry. Multiply by i: i(a + bi) = ai + bi² = −b + ai. The point (a, b) goes to (−b, a): a rotation by 90° counterclockwise, length unchanged. Apply it twice: i²z = −z, a rotation by 180°. Four times returns to z. So the mysterious rule i² = −1 is geometry in disguise: two quarter-turns make a half-turn, which flips the sign. The powers cycle: i, −1, −i, 1, i, … For example i¹⁰ = (i⁴)² · i² = −1, and (2i)³ = 8i³ = −8i.

> **Misconception:** "Imaginary numbers are fake, so answers involving i cannot describe real measurements." Wrong. The pair (a, b) is as concrete as coordinates on a map. When a circuit calculation ends with a complex current, its modulus is the measured amplitude and its angle is the measured phase shift. The imaginary part is not discarded; it encodes timing. What would be fake is pretending a single real number can carry both amplitude and phase.

## Division

To divide, multiply top and bottom by the conjugate of the denominator, turning the denominator into a real number:

(3 + 4i)/(1 − 2i) = (3 + 4i)(1 + 2i)/((1 − 2i)(1 + 2i)) = (3 + 6i + 4i + 8i²)/5 = (−5 + 10i)/5 = −1 + 2i.

Check by multiplying back: (−1 + 2i)(1 − 2i) = −1 + 2i + 2i − 4i² = −1 + 4i + 4 = 3 + 4i. Correct. Also check moduli: |−1 + 2i| = √5 ≈ 2.236, and 5/√5 = √5. Consistent. The special case 1/i = −i is worth memorizing: multiply top and bottom by −i, or note i · (−i) = 1. Division by i is a 90° clockwise rotation. In circuit work, 1/(iωC) appears constantly, and this is why capacitor impedance points straight down the imaginary axis.

## Equality, zero, and solving equations

Two complex numbers are equal exactly when both parts match: a + bi = c + di means a = c and b = d. So one complex equation is really two real equations. This is a feature: it lets one equation constrain two unknowns.

Quadratics now always have solutions. Solve x² + 2x + 5 = 0 with the quadratic formula: x = (−2 ± √(4 − 20))/2 = (−2 ± √(−16))/2 = (−2 ± 4i)/2 = −1 ± 2i. Check x = −1 + 2i: x² = 1 − 4i + 4i² = −3 − 4i; then x² + 2x + 5 = (−3 − 4i) + (−2 + 4i) + 5 = 0. Correct. Notice the two roots are conjugates of each other. That always happens for quadratics with real coefficients, and more generally for any polynomial with real coefficients: complex roots come in conjugate pairs. Physically, this is why real oscillating systems have conjugate pole pairs, a fact Topic 8 uses.

The **fundamental theorem of algebra** says every polynomial of degree n has exactly n complex roots, counting multiplicity. Over the reals this fails (x² + 1 has none); over the complex numbers it is clean. This completeness is a large part of why physics prefers complex numbers: the algebra never runs out of solutions.

## What "number" means here

It is worth being precise about what was built. A complex number is an ordered pair of real numbers with two operations: componentwise addition, and multiplication defined by (a, b)(c, d) = (ac − bd, ad + bc). Writing a + bi is shorthand for the pair (a, b), with i = (0, 1). Every rule above follows from those definitions; nothing is assumed beyond real arithmetic. If the definitions ever feel like a trick, return to the pair picture: the trick is only notation.

One warning: ordering does not survive. There is no sensible meaning to "3 + 4i > 1 + 2i" that respects arithmetic. You can compare moduli (lengths) or compare parts separately, but complex numbers themselves are not ordered. Inequalities in later topics will always be about moduli.

## Exercises

1. Compute (5 − 2i) + (−3 + 7i) and (5 − 2i) − (−3 + 7i).
2. Compute (2 + 3i)(4 − i). Check the modulus of your answer against |2 + 3i| · |4 − i|.
3. Compute (6 + 8i)/(2i) two ways: by conjugate, and by noting division by i rotates.
4. Find |−5 + 12i| and the conjugate of −5 + 12i. Verify z · z* = |z|².
5. Compute i⁷, i²⁰, and (1 + i)². Then compute (1 + i)⁸ using your (1 + i)² result.
6. Solve x² − 4x + 13 = 0 and check one root by substitution.
7. Find real numbers a and b such that (a + bi)(1 + i) = 4 + 2i.
8. A voltage phasor is 120 + 0i V and an impedance is 30 + 40i Ω. Compute the current phasor V/Z, its modulus, and state what the modulus means physically.

## Solutions

1. Sum: 2 + 5i. Difference: 8 − 9i.
2. (2 + 3i)(4 − i) = 8 − 2i + 12i − 3i² = 11 + 10i. |2 + 3i| = √13 ≈ 3.606, |4 − i| = √17 ≈ 4.123, product ≈ 14.87. |11 + 10i| = √221 ≈ 14.87. Matches.
3. Conjugate method: (6 + 8i)(−2i)/((2i)(−2i)) = (−12i − 16i²)/4 = (16 − 12i)/4 = 4 − 3i. Rotation method: divide by 2 first, 3 + 4i, then divide by i (rotate 90° clockwise): (a, b) → (b, −a) gives (4, −3), i.e. 4 − 3i. Same.
4. |−5 + 12i| = √(25 + 144) = 13. Conjugate −5 − 12i. Product: 25 + 144 = 169 = 13².
5. i⁷ = i⁴ · i³ = −i. i²⁰ = (i⁴)⁵ = 1. (1 + i)² = 1 + 2i + i² = 2i. Then (1 + i)⁸ = (2i)⁴ = 16i⁴ = 16.
6. x = (4 ± √(16 − 52))/2 = (4 ± 6i)/2 = 2 ± 3i. Check 2 + 3i: x² = 4 + 12i − 9 = −5 + 12i; x² − 4x + 13 = (−5 + 12i) − (8 + 12i) + 13 = 0.
7. (a + bi)(1 + i) = (a − b) + (a + b)i = 4 + 2i, so a − b = 4 and a + b = 2, giving a = 3, b = −1. Check: (3 − i)(1 + i) = 3 + 3i − i + 1 = 4 + 2i.
8. 120/(30 + 40i) = 120(30 − 40i)/2500 = 1.44 − 1.92i A. Modulus √(1.44² + 1.92²) = √5.76 = 2.4 A. That is the amplitude (peak, if 120 V was peak) of the actual sinusoidal current; the parts 1.44 and −1.92 encode its phase relative to the voltage.

## Essay prompts

1. Explain to a skeptical shopkeeper why "imaginary" numbers are not fake, using the rotation-by-i picture and one measurable example. Do not use the word "just" to dismiss the question.
2. What would break in algebra if we refused to extend the reals — which equations, which theorems? What do we lose by extending (ordering), and why is the trade worth it?
3. One complex equation equals two real equations. Give a physical situation where that is exactly what you want, and one where it could mislead you into thinking you have more information than you do.

## Summary

A complex number z = a + bi is a point (a, b) with modulus √(a² + b²). Addition is componentwise; multiplication uses i² = −1 and multiplies moduli; division uses the conjugate; z · z* = |z|². Multiplying by i rotates 90° counterclockwise.

**What you can now do:** add, subtract, multiply, and divide complex numbers; compute modulus and conjugate; solve quadratics with complex roots; check every result by modulus or by multiplying back.

**Forward link:** Topic 2 rewrites z by length and angle, turning multiplication into angle addition — the basis of phasors (math-complex-analysis → Fourier analysis and AC circuits).
