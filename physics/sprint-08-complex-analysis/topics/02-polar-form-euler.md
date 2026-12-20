# 2. Polar Form and Euler's Formula

Multiply (1 + i) by itself eight times using rectangular arithmetic and you will fill a page with sign errors waiting to happen. But notice what 1 + i is geometrically: length √2, angle 45°. Each multiplication stretches by √2 and rotates by 45°. After eight multiplications the length is (√2)⁸ = 16 and the angle is 360°, so the result is simply 16 — which matches the exercise you did in Topic 1. Polar form makes multiplication trivial and addition hard; rectangular form does the reverse. Competent work means switching forms deliberately, the way you switch between a map and coordinates.

## Polar form

Any nonzero complex number can be written as

z = r(cos θ + i sin θ),

where r = |z| ≥ 0 is the **modulus** and θ = arg(z) is the **argument**, the angle from the positive real axis. This is just polar coordinates: a = r cos θ, b = r sin θ. Conversely r = √(a² + b²) and tan θ = b/a, with the quadrant determined by the signs of a and b. The argument is not unique: θ, θ + 360°, θ − 720° all describe the same number. The **principal argument** restricts θ to (−180°, 180°], equivalently (−π, π] radians. Radians are the working unit from here on; degrees appear only when they aid intuition.

Example: z = −1 + i. Then r = √2 and the point is in the second quadrant at θ = 135° = 3π/4. So z = √2(cos 3π/4 + i sin 3π/4). Check: √2 · (−√2/2) = −1 and √2 · (√2/2) = 1. Correct. The quadrant check is not optional: tan θ = −1 alone would also suggest −45°, which is the wrong point (1 − i direction). Always locate the point first, then compute the angle.

## Euler's formula

**Euler's formula** states

e^(iθ) = cos θ + i sin θ.

This is one of the most useful identities in all of physics, so it deserves a derivation, not just admiration. Recall the Taylor series (Calculus II): eˣ = 1 + x + x²/2! + x³/3! + …; cos θ = 1 − θ²/2! + θ⁴/4! − …; sin θ = θ − θ³/3! + θ⁵/5! − …. Substitute x = iθ into the exponential series. Powers of i cycle: i, −1, −i, 1. The even terms become 1 − θ²/2! + θ⁴/4! − …, exactly cos θ. The odd terms become i(θ − θ³/3! + θ⁵/5! − …), exactly i sin θ. So e^(iθ) = cos θ + i sin θ, provided we define the complex exponential by its series — which is the honest definition, and it agrees with everything else.

Immediate consequences. At θ = π: e^(iπ) = −1, often written e^(iπ) + 1 = 0. At θ = π/2: e^(iπ/2) = i, the quarter-turn. At θ = π/3: e^(iπ/3) = 1/2 + i(√3/2) ≈ 0.5 + 0.866i. The modulus |e^(iθ)| = √(cos²θ + sin²θ) = 1 always: the complex exponential of a purely imaginary number lives on the unit circle. Also e^(−iθ) = cos θ − i sin θ = (e^(iθ))*, the conjugate, and adding the two gives cos θ = (e^(iθ) + e^(−iθ))/2, sin θ = (e^(iθ) − e^(−iθ))/(2i). These two formulas convert trigonometry into algebra and will do heavy lifting in Fourier analysis.

Polar form now compresses to

z = r e^(iθ).

## Multiplication, division, powers

Multiply two polar numbers: r₁e^(iθ₁) · r₂e^(iθ₂) = r₁r₂ e^(i(θ₁+θ₂)), using the exponential law e^a · e^b = e^(a+b), which the series definition justifies. Lengths multiply, angles add — exactly the geometric claim from Topic 1, now proved. Division reverses it: (r₁/r₂) e^(i(θ₁−θ₂)). Conjugation negates the angle: (r e^(iθ))* = r e^(−iθ). The reciprocal 1/z = (1/r) e^(−iθ).

**De Moivre's theorem** is the power case: (r e^(iθ))ⁿ = rⁿ e^(inθ) for integer n. Example: (1 + i)¹⁰. Write 1 + i = √2 e^(iπ/4). Then (1 + i)¹⁰ = (√2)¹⁰ e^(i10π/4) = 32 e^(i5π/2) = 32 e^(iπ/2) = 32i, since 5π/2 minus 2π is π/2. Check plausibility: (1 + i)⁸ = 16 from before, and (1 + i)² = 2i, so (1 + i)¹⁰ = 16 · 2i = 32i. Consistent.

> **Misconception:** "e^(iθ) must grow like eˣ grows, so e^(i·100) is enormous." Wrong. Growth of the real exponential comes from the real part of the exponent. A purely imaginary exponent only rotates: |e^(iθ)| = 1 for every real θ, including θ = 100. In general |e^(x+iy)| = eˣ. The real part controls size; the imaginary part controls angle. Confusing the two is the single most common error with complex exponentials, and Topic 3 returns to it.

## Roots: going the other way

Powers are easy in polar form; roots reveal structure. Solve z³ = 8i. Write 8i = 8e^(iπ/2). A cube root has modulus ∛8 = 2 and angle (π/2 + 2kπ)/3 for k = 0, 1, 2, because adding full turns before dividing gives genuinely different angles. The three roots are 2e^(iπ/6) = √3 + i ≈ 1.732 + i; 2e^(i5π/6) = −√3 + i; and 2e^(i3π/2) = −2i. Check the last: (−2i)³ = −8i³ = 8i. Correct. Check the first by angle: three times 30° is 90°, modulus 8, so 8i. Correct.

In general every nonzero complex number has exactly n distinct n-th roots, spaced evenly around a circle. The n-th roots of 1 are e^(2πik/n) for k = 0, …, n−1, called **roots of unity**. For n = 4: 1, i, −1, −i. For n = 3: 1, e^(2πi/3) = −1/2 + i√3/2, e^(4πi/3) = −1/2 − i√3/2. These three sum to zero — three equal arrows at 120° cancel. That is not a curiosity: it is why balanced three-phase electrical power works, with three voltages 120° apart summing to zero at every instant. You will meet it again in Topic 8.

Square roots deserve a special note because calculators hide a choice. √i has two values: e^(iπ/4) = (1 + i)/√2 ≈ 0.707 + 0.707i and its negative. Check: ((1+i)/√2)² = 2i/2 = i. When a formula writes √z it usually means the **principal root**, the one with argument in (−π/2, π/2]. In physics, which root is physical is decided by the problem — for example, a decaying wave versus a growing one — not by the calculator.

## The complex logarithm, briefly

Since e^(iθ) is periodic, the logarithm must be multivalued: log(re^(iθ)) = ln r + i(θ + 2kπ) for any integer k. The principal value takes θ in (−π, π]. So log(−1) = iπ (principal), log(i) = iπ/2, log(1) = 0 but also 2πi, 4πi, …. This multivaluedness is not a defect to apologize for; it records that angle is defined only up to full turns. It does mean care is needed: log(ab) = log a + log b can fail by a multiple of 2πi for principal values. Topic 4 shows where this bites: the logarithm cannot be analytic everywhere, and the obstruction is concentrated at the origin.

## Choosing the form

Use rectangular form for addition and subtraction. Use polar/exponential form for multiplication, division, powers, and roots. Convert at the boundaries. Example combining both: compute (1 + i)⁵ + (1 − i)⁵. In polar form, (1 + i)⁵ = (√2)⁵ e^(i5π/4) = 4√2 · (−√2/2 − i√2/2) = −4 − 4i. The other term is its conjugate, −4 + 4i. Sum: −8, purely real, as it must be since conjugate pairs sum to twice the real part. Doing this by brute expansion also works but takes five times longer and invites errors.

A practical table of angles worth memorizing: e^(iπ/6) = √3/2 + i/2; e^(iπ/4) = (1+i)/√2; e^(iπ/3) = 1/2 + i√3/2; e^(iπ/2) = i; e^(i2π/3) = −1/2 + i√3/2; e^(iπ) = −1. With these, most textbook phasor arithmetic becomes mental.

## Exercises

1. Write −3 + 3i and 2 − 2√3 i in the form r e^(iθ) with principal θ.
2. Compute (2e^(iπ/3))(3e^(−iπ/6)) and give the result in rectangular form.
3. Compute (1 − i)⁶ using polar form. Check with a second method.
4. Find all cube roots of −8. Verify one by cubing it in rectangular form.
5. Compute e^(2 + iπ/2) exactly, and its modulus. Explain which part of the exponent did what.
6. Find r and principal θ for −√3 + i, then give the principal value of log(−√3 + i). (Hint: r = 2.)
7. Show that the three cube roots of unity sum to zero, using rectangular forms.
8. A phasor has modulus 10 and angle −30°. Another has modulus 10 and angle 90°. Find their sum in rectangular form, then its modulus and angle.

## Solutions

1. −3 + 3i: r = 3√2 ≈ 4.243, θ = 3π/4. 2 − 2√3 i: r = √(4 + 12) = 4, θ = −π/3 (fourth quadrant, tan θ = −√3). So 4e^(−iπ/3).
2. Product = 6e^(iπ/6) = 6(√3/2 + i/2) = 3√3 + 3i ≈ 5.196 + 3i.
3. 1 − i = √2 e^(−iπ/4). Sixth power: (√2)⁶ e^(−i6π/4) = 8e^(−i3π/2) = 8e^(iπ/2) = 8i. Check: (1 − i)² = −2i, so (1 − i)⁶ = (−2i)³ = −8i³ = 8i. Matches.
4. −8 = 8e^(iπ). Roots: 2e^(iπ/3) = 1 + i√3; 2e^(iπ) = −2; 2e^(i5π/3) = 1 − i√3. Check (1 + i√3)³: modulus 2³ = 8, angle 3 · 60° = 180°, so −8. Rectangular check: (1 + i√3)² = 1 + 2i√3 − 3 = −2 + 2i√3; multiply by (1 + i√3): −2 − 2i√3 + 2i√3 + 2i² · 3 = −2 − 6 = −8.
5. e^(2+iπ/2) = e² · e^(iπ/2) = i e² ≈ 7.389i. Modulus e² ≈ 7.389. The real part 2 set the size; the imaginary part π/2 set the angle (straight up).
6. −√3 + i: r = 2, θ = 5π/6 (second quadrant). Principal log = ln 2 + i5π/6 ≈ 0.693 + 2.618i.
7. 1 + (−1/2 + i√3/2) + (−1/2 − i√3/2) = (1 − 1/2 − 1/2) + i(√3/2 − √3/2) = 0.
8. First: 10(cos(−30°) + i sin(−30°)) = 5√3 − 5i ≈ 8.66 − 5i. Second: 10i. Sum ≈ 8.66 + 5i. Modulus √(75 + 25) = 10. Angle arctan(5/8.66) = 30°. So the sum is 10e^(iπ/6): two length-10 arrows 120° apart sum to another length-10 arrow. This is the roots-of-unity geometry again.

## Essay prompts

1. Euler's formula is sometimes presented as a mystical coincidence. Explain, using the Taylor series, why it is instead forced once the complex exponential is defined by its series. What is definition and what is theorem here?
2. Why does every nonzero complex number have n distinct n-th roots, while positive reals have one positive root people usually quote? Where did the other roots "go" in school algebra?
3. The complex logarithm is multivalued. Is that a flaw in the logarithm or honest bookkeeping about angles? Connect your answer to a physical situation where the number of full turns matters, not just the final angle.

## Summary

Polar form z = r e^(iθ) with e^(iθ) = cos θ + i sin θ turns multiplication into multiplying lengths and adding angles. Powers use De Moivre; roots split the angle n ways after adding full turns. |e^(x+iy)| = eˣ: real part sizes, imaginary part rotates.

**What you can now do:** convert between rectangular and polar form with correct quadrants; multiply, divide, raise to powers, and extract all roots; use Euler identities for cos and sin.

**Forward link:** Topic 3 lets θ grow with time, θ = ωt, turning e^(iωt) into the phasor that represents every sinusoid in physics and engineering.
