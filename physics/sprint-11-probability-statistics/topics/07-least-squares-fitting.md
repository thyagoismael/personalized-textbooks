# 7. Least-Squares Fitting

Hang masses on a spring and measure extension: (0 kg, 1.1 cm), (1, 2.9), (2, 5.2), (3, 6.8), (4, 9.1). Hooke's law says extension should be proportional to mass, but the points do not lie exactly on any line, because measurement noise exists. Which line? Drawing by eye gives a different answer per person. **Least squares** gives one defensible answer: the line minimizing the sum of squared vertical deviations (**residuals**) between data and line. It is the workhorse of experimental physics — calibration curves, sensor characterization, extracting constants like g or a spring constant from noisy data.

## The straight-line fit

Model: y = a + bx, with intercept a and slope b to determine from data (xᵢ, yᵢ), i = 1..n. Residual rᵢ = yᵢ − (a + bxᵢ). Minimize S = Σrᵢ². Setting partial derivatives to zero gives the normal equations, whose solution is

b = Σ(xᵢ − x̄)(yᵢ − ȳ) / Σ(xᵢ − x̄)², and a = ȳ − b x̄,

where x̄, ȳ are sample means. The fitted line always passes through (x̄, ȳ), the centre of the data. Slope is covariance of x and y divided by variance of x — regression of y on x. Note the asymmetry: fitting x as a function of y gives a different line. Choose the direction matching the experiment: usually x is the controlled variable (mass hung, voltage set) and y is the noisy response, so residuals are vertical in y.

Why squares? Three reasons. Mathematically, squares give a unique minimum with closed-form solution. Statistically, if errors are independent normal with equal σ, least squares is the maximum-likelihood estimate — the parameters making the observed data most probable. Practically, squaring penalizes large residuals heavily, which is right if large residuals are rare blunders... and wrong if they are common, because one outlier can drag the line. Robust methods exist; first learn the standard tool and its failure mode.

Worked example: the spring data. x̄ = 2, ȳ = 25.1/5 = 5.02. Σ(xᵢ−x̄)² = 4+1+0+1+4 = 10. Σ(xᵢ−x̄)(yᵢ−ȳ): (−2)(−3.92) + (−1)(−2.12) + 0 + (1)(1.78) + (2)(4.08) = 7.84 + 2.12 + 0 + 1.78 + 8.16 = 19.90. Slope b = 19.90/10 = 1.99 cm/kg. Intercept a = 5.02 − 1.99×2 = 1.04 cm. Fitted line: extension ≈ 1.04 + 1.99×mass. The intercept near 1 cm suggests the ruler zero was offset or the spring pre-stretched — the fit is telling you about your apparatus, not only the spring. Residuals: at x=0, 1.1−1.04 = 0.06; x=1, 2.9−3.03 = −0.13; x=2, 5.2−5.02 = 0.18; x=3, 6.8−7.01 = −0.21; x=4, 9.1−9.00 = 0.10. Small, alternating signs, no obvious curve: model adequate.

## Uncertainty of slope and intercept

Residuals estimate the noise level: s² = Σrᵢ²/(n − 2). The denominator is n − 2 because two parameters (a, b) were fitted. For the spring: Σrᵢ² = 0.0036+0.0169+0.0324+0.0441+0.0100 = 0.107. s² = 0.107/3 ≈ 0.0357, s ≈ 0.189 cm. Standard errors:

σ_b = s/√(Σ(xᵢ−x̄)²), and σ_a = s√(1/n + x̄²/Σ(xᵢ−x̄)²).

Spring: σ_b = 0.189/√10 ≈ 0.060 cm/kg. σ_a = 0.189×√(0.2 + 4/10) = 0.189×√0.6 ≈ 0.146 cm. Report slope 1.99 ± 0.06 cm/kg, intercept 1.04 ± 0.15 cm. The intercept is about 7σ from zero: a real offset, not noise. Slope precision improves with wider x-range (larger Σ(xᵢ−x̄)²) — spread your measurements to the extremes of the safe range rather than clustering them in the middle. That is experimental design falling out of a formula.

> **Misconception:** "A high correlation coefficient proves the model is correct and causal." The **correlation coefficient** r = Σ(xᵢ−x̄)(yᵢ−ȳ)/√(Σ(xᵢ−x̄)²Σ(yᵢ−ȳ)²) lies between −1 and 1 and measures linear association only. r² is the fraction of y-variance explained by the line. A curved relationship can have r near 0 despite being deterministic (y = x² over symmetric x). Two unrelated quantities both trending with time correlate spuriously. And a perfect r = 0.99 fit through a wrong model extrapolates badly outside the data range. Residual plots — residuals versus x — reveal curvature, outliers, and changing spread that r hides. Always look at residuals; a number is not a substitute.

## Weighted fits and other models

If points have unequal uncertainties σᵢ, weight each by wᵢ = 1/σᵢ² and minimize Σwᵢrᵢ². Precise points pull the line more. This is the correct handling when, say, timing error is constant but you plot against 1/T², transforming errors unequally. Transforming variables to linearize — plotting ln y versus x for exponential decay, 1/f versus 1/u for lenses — is legitimate and powerful, provided uncertainties are transformed too, or at least the distortion is acknowledged.

Least squares generalizes: any model linear in its parameters (polynomials, sums of basis functions) solves with linear algebra (Sprint PHYS-004). Nonlinear models (exponentials with unknown rate, sinusoids with unknown frequency) need iterative fitting, but the objective — minimize weighted squared residuals — is unchanged. Overfitting is the standing temptation: a polynomial of degree n−1 passes through n points exactly with zero residuals and usually predicts terribly between and beyond them. More parameters always reduce Σrᵢ² on the fitted data; the question is whether they capture structure or memorize noise. Prefer the simplest model whose residuals look like noise: no pattern, size consistent with known σ.

Worked example: data (1,2), (2,4), (3,5), (4,8). x̄ = 2.5, ȳ = 4.75. Σ(xᵢ−x̄)² = 2.25+0.25+0.25+2.25 = 5. Σ(xᵢ−x̄)(yᵢ−ȳ) = (−1.5)(−2.75)+(−0.5)(−0.75)+(0.5)(0.25)+(1.5)(3.25) = 4.125+0.375+0.125+4.875 = 9.5. b = 1.9, a = 4.75 − 4.75 = 0. Line y = 1.9x. Residuals 0.1, 0.2, −0.7, 0.4. Σrᵢ² = 0.01+0.04+0.49+0.16 = 0.70, s² = 0.35, s ≈ 0.59, σ_b = 0.59/√5 ≈ 0.26. Slope 1.9 ± 0.26. With n = 4, uncertainty is honestly large; the formulas say so, which is their virtue.

Extrapolation warning, with numbers: the spring fit predicts extension at 10 kg of 1.04 + 19.9 = 20.9 cm, but the spring may yield, coils may bind, Hooke's law may fail. The fit knows nothing outside 0–4 kg. Interpolation is statistics; extrapolation is a physical claim requiring physical argument.

## Exercises

1. Data (0,1), (1,3), (2,4), (3,6). Find a, b, and residuals.
2. For Exercise 1, compute s, σ_b, σ_a.
3. Data (1,3), (2,5), (3,9). Find the fitted line. Is a quadratic through all three points a better model? Discuss briefly.
4. x values 0,1,2,3,4 versus x values 1.9,2.0,2.1 (same s). Which design gives smaller σ_b, and why? Compute Σ(xᵢ−x̄)² for both.
5. Correlation: data (1,1), (2,2), (3,3), (4,5). Compute r approximately. (Σ(xᵢ−x̄)²=5, Σ(yᵢ−ȳ)²=8.75, Σ(xᵢ−x̄)(yᵢ−ȳ)=6.5.)
6. A fit gives slope 9.81 ± 0.05 m/s² for g. A second gives 9.65 ± 0.02. Which is more precise? Which is closer to the accepted 9.81? What might explain the second?
7. Residuals from a linear fit: +0.5, +0.1, −0.4, −0.4, +0.1, +0.5 as x increases. What pattern do you see and what model change suggests itself?
8. Weighted idea: two measurements of one quantity, 10.0 ± 0.1 and 11.0 ± 1.0. Weighted mean with w = 1/σ²: compute it. Which measurement dominates?

## Solutions

1. x̄ = 1.5, ȳ = 3.5. Σ(xᵢ−x̄)² = 5. Σ(xᵢ−x̄)(yᵢ−ȳ) = (−1.5)(−2.5)+(−0.5)(−0.5)+(0.5)(0.5)+(1.5)(2.5) = 3.75+0.25+0.25+3.75 = 8. b = 1.6, a = 3.5 − 2.4 = 1.1. Line y = 1.1 + 1.6x. Residuals: −0.1, 0.3, −0.3, 0.1.
2. Σrᵢ² = 0.01+0.09+0.09+0.01 = 0.20. s² = 0.20/2 = 0.10, s ≈ 0.316. σ_b = 0.316/√5 ≈ 0.141. σ_a = 0.316×√(0.25 + 2.25/5) = 0.316×√0.7 ≈ 0.264.
3. x̄ = 2, ȳ = 17/3 ≈ 5.667. Σ(xᵢ−x̄)² = 2. Σ(xᵢ−x̄)(yᵢ−ȳ) = (−1)(−2.667)+0+(1)(3.333) = 6. b = 3, a = 5.667 − 6 = −0.333. Line y = 3x − 0.33. A quadratic fits exactly but with 3 parameters for 3 points leaves zero degrees of freedom to estimate noise; it memorizes, and extrapolation is unconstrained. Prefer the line unless theory demands curvature.
4. First: Σ = 10. Second: x̄ = 2, deviations −0.1,0,0.1, Σ = 0.02. σ_b = s/√Σ: first design smaller by factor √(10/0.02) ≈ 22. Wide x-spread pins the slope.
5. r = 6.5/√(5×8.75) = 6.5/√43.75 ≈ 6.5/6.61 ≈ 0.98. Strong linear association; still not proof of causation or of linearity outside range.
6. Second is more precise (smaller σ) but inaccurate: 9.65 is 8 of its own σ from 9.81, signalling systematic error (timing offset, length mismeasure) rather than noise. Precision without accuracy again.
7. Residuals positive at ends, negative in middle: curvature. A quadratic term, or the true model is nonlinear; linear fit is misspecified despite possibly high r.
8. Weights 100 and 1. Weighted mean = (100×10 + 1×11)/101 = 1011/101 ≈ 10.01. The precise measurement dominates, correctly.

## Essay prompts

1. Why does least squares square the residuals, and when does that choice become a liability?
2. What would break if you extrapolated a calibration line far beyond the measured range in a safety-critical sensor?
3. Explain to a shopkeeper why the best line through scattered points is not simply the line through the first and last points.

## Summary

Least squares chooses parameters minimizing Σ(residuals)²; for a line, b = Σ(xᵢ−x̄)(yᵢ−ȳ)/Σ(xᵢ−x̄)², a = ȳ − bx̄. Residuals estimate noise s with n − 2 degrees of freedom, giving σ_b and σ_a; wide x-spread improves slope precision. Correlation measures linear association, not correctness or causation. Residual patterns diagnose curvature, outliers, and misspecification; extrapolation is a physical claim, not a statistical one.

What you can now do: fit a line by hand or spreadsheet, quote slope and intercept with uncertainties, read residuals for model failure, and design x-spread for precision.

Forward link: fitting underlies extracting physical constants throughout the mechanics and electromagnetism sprints; weighted least squares and χ² tests return in Topic 8's significance discussion.
