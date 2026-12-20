# Topic 5 — Least-Squares Fitting: Straight Lines

Often the goal is not a single number but a relationship: how voltage grows with current, how period depends on length, how count rate falls with distance. Fitting means choosing the parameters of a model curve so that it passes as close as possible to the data, in a precisely defined sense, and then stating how well those parameters are determined. The straight line is the workhorse case — many physical laws are linear, and many more become linear after a change of variables — and everything learned here generalises to the nonlinear fits of Topic 6.

## The least-squares principle

Data are points (x_i, y_i) with uncertainties σ_i in y; assume for now that x is known exactly, a good approximation when x is set by the experimenter and y is the measured response. The model is y = a + bx. For trial parameters a and b, each point contributes a residual r_i = y_i − (a + bx_i), the vertical distance from point to line. Least squares chooses a and b to minimise

$$ χ²(a,b) = Σ ((y_i − a − bx_i)/σ_i)² $$

the sum of squared residuals weighted by inverse variance. Dividing by σ_i² means precise points pull the line more strongly than imprecise ones, exactly as in the weighted mean — indeed the weighted mean is the special case of fitting a constant. For Gaussian errors, minimising χ² is equivalent to maximising the likelihood, the probability of the data given the parameters, which is the deeper justification: least squares finds the parameters under which the observed data are most probable.

Setting the derivatives of χ² with respect to a and b to zero gives two linear equations, the normal equations, whose solution is the best-fit intercept and slope. With weights w_i = 1/σ_i², and writing S = Σ w_i, S_x = Σ w_i x_i, S_y = Σ w_i y_i, S_xx = Σ w_i x_i², S_xy = Σ w_i x_i y_i, and Δ = S S_xx − S_x²:

$$ a = (S_xx S_y − S_x S_xy)/Δ, b = (S S_xy − S_x S_y)/Δ $$

Software evaluates these sums; the fit is closed-form, not a search, and its uncertainties follow from the same algebra.

## Parameter uncertainties and covariance

The uncertainties of the fitted parameters are

$$ σ_a² = S_xx/Δ, σ_b² = S/Δ, Cov(a,b) = −S_x/Δ $$

The covariance term is essential and often ignored. Intercept and slope errors are typically anticorrelated: a line pivoted about the centre of the data raises one end and lowers the other, trading intercept against slope. Predictions made from the fit must include the covariance. The predicted value at position x is ŷ = a + bx, with variance

$$ σ²(ŷ) = σ_a² + 2x Cov(a,b) + x² σ_b² $$

This variance is smallest near the weighted centre of the data, x̄_w = S_x/S, and grows quadratically away from it. Extrapolation far beyond the data range therefore carries rapidly growing uncertainty, however good the fit looks inside the range. Centring the data — fitting y = a′ + b(x − x̄_w) — makes a′ and b uncorrelated, which is why careful analyses report parameters at a central pivot value.

The slope uncertainty has an intuitive form when all σ_i equal σ: σ_b = σ/√(Σ (x_i − x̄)²). Slope precision improves with smaller point errors, more points, and — crucially — a wider spread of x values. Doubling the x range halves σ_b at fixed N. Experimental design for a slope measurement should push points toward the extremes of the accessible range, subject to checking linearity in between.

## Fitting through the origin and other constraints

Sometimes physics dictates the intercept: voltage across a resistor vanishes at zero current; extension vanishes at zero load. Fitting y = bx with one parameter gives

$$ b = (Σ w_i x_i y_i)/(Σ w_i x_i²), σ_b² = 1/(Σ w_i x_i²) $$

A constrained fit is more precise when the constraint is true and biased when it is false. The safe procedure is to fit both ways: if the free intercept agrees with zero within its uncertainty, the constrained fit is justified and its smaller σ_b may be quoted; if not, the nonzero intercept is telling you about an offset systematic, and forcing it away corrupts the slope. Constraints are physical claims and must earn their place.

## Linearising transformations

Many laws become linear after transformation. Exponential decay N = N_0 e^(−t/τ) becomes ln N = ln N_0 − t/τ, a straight line whose slope gives 1/τ. A power law y = Cx^n becomes ln y = ln C + n ln x. The pendulum relation T² = (4π²/g)L is linear in L with slope 4π²/g. Transformation is legitimate and often illuminating, but the uncertainties transform too: if y has uncertainty σ_y, then ln y has uncertainty σ_y/y, and points that had equal errors no longer do. Fitting transformed data with the original equal weights is wrong; either propagate the errors into the transformed variables and use weighted least squares, or fit the original nonlinear model directly as in Topic 6. Taking logarithms of data that include zero or negative values, possible when noise is large, is another transformation trap.

## Residuals: the real diagnostic

The fitted parameters are only half the output. The residuals r_i, plotted against x_i, reveal what the numbers hide: curvature indicates a wrong model, a trend indicates drift, a fan shape indicates errors growing with y, and one wild residual indicates an outlier. A fit should never be reported without examining residuals, ideally plotted as normalised residuals r_i/σ_i, which should scatter around zero with typical size 1 and no pattern. Topic 8 returns to residual plots; Topic 7 turns the χ² value itself into a quantitative goodness-of-fit test.

In code, a weighted linear fit with covariance is a few lines:

```python
import numpy as np
x = np.array([0, 1, 2, 3, 4.])
y = np.array([1.1, 2.9, 5.2, 6.8, 9.1])
s = np.full(5, 0.3)
A = np.vstack([np.ones_like(x), x]).T
W = np.diag(1 / s**2)
cov = np.linalg.inv(A.T @ W @ A)
par = cov @ A.T @ W @ y
print(par, np.sqrt(np.diag(cov)))
```

This prints intercept 1.04, slope 1.99, with uncertainties 0.23 and 0.095 — the numbers used in Example 1 below.

> **Misconception:** A high correlation coefficient, or R² close to 1, proves the model is correct and the fit is good. R² measures how much of the variance in y is explained by x, which is large whenever y varies a lot across the dataset, even if the model is systematically wrong in detail. Data following a curve can give R² = 0.99 for a straight line while residuals show unmistakable curvature and χ² is enormous. Judge fits by residuals and χ² relative to the known uncertainties, not by R². A second misconception: the line should pass through as many points as possible, or through the first and last points. Least squares balances all points weighted by precision; with honest errors, about a third of points should lie more than 1σ from the line.

## Worked examples

**Example 1 — A complete linear fit.** Points (x, y): (0, 1.1), (1, 2.9), (2, 5.2), (3, 6.8), (4, 9.1), each σ_y = 0.3. The fit gives a = 1.04 ± 0.23 and b = 1.99 ± 0.095, with Cov(a,b) = −0.018, a correlation of −0.82. Predicted values are 1.04, 3.03, 5.02, 7.01, 9.00; residuals are +0.06, −0.13, +0.18, −0.21, +0.10, all within 1σ. χ² = (0.06² + 0.13² + 0.18² + 0.21² + 0.10²)/0.09 = 1.19 with ν = 5 − 2 = 3 degrees of freedom: a good fit. Predicting at x = 10 gives ŷ = 1.04 + 19.9 = 20.94 with σ(ŷ) = √(0.054 + 2 × 10 × (−0.018) + 100 × 0.009) = √0.594 = 0.77 — extrapolation uncertainty dominated by the slope term.

**Example 2 — Fit through the origin.** Data (1, 2.1), (2, 3.9), (3, 6.2), (4, 7.8), σ_y = 0.2. The constrained slope is b = Σx_i y_i/Σx_i² = (2.1 + 7.8 + 18.6 + 31.2)/(1 + 4 + 9 + 16) = 59.7/30 = 1.99, with σ_b = 0.2/√30 = 0.037. Residuals: +0.11, −0.08, +0.23, −0.16; χ² = (0.0121 + 0.0064 + 0.0529 + 0.0256)/0.04 = 2.43 with ν = 3. Acceptable, and the slope is determined to under 2 percent.

**Example 3 — Design for slope precision.** Ten points with σ_y = 0.5 spread uniformly over x from 0 to 1 give Σ (x_i − x̄)² ≈ 10 × (1/12) = 0.83, so σ_b ≈ 0.5/√0.83 = 0.55. Placing five points at x = 0 and five at x = 1 gives Σ (x_i − x̄)² = 10 × 0.25 = 2.5 and σ_b = 0.5/√2.5 = 0.32, nearly twice as good with the same effort. The price: no interior points to verify linearity. A common compromise places most points near the extremes and a few in the middle as a model check.

## Exercises

1. For the data of Example 1, compute the predicted y and its uncertainty at x = 2, the centre of the data. Compare with the uncertainty at x = 10 and explain the difference.
2. A fit gives slope b = 2.50 ± 0.10. A theory predicts 2.70. How many standard deviations separate them, and what are the possible conclusions?
3. Data follow y = Cx². Describe a linearising transformation, state what slope and intercept represent, and how σ_y transforms.
4. Fitting y = a + bx to data with x from 100 to 110 gives a huge σ_a and strong anticorrelation. Explain why, and how centring fixes the reporting problem.
5. Ten points, σ_y = 1.0, x spread with Σ (x_i − x̄)² = 25. Compute σ_b. How does σ_b change if σ_y halves, or if the x range doubles at fixed N?
6. A free fit gives intercept a = 0.30 ± 0.10 where theory expects zero. Should you refit through the origin? What does the intercept suggest?

### Solutions

1. ŷ = 1.04 + 2 × 1.99 = 5.02. σ²(ŷ) = 0.054 + 4 × (−0.018) + 4 × 0.009 = 0.018, so σ(ŷ) = 0.13. At the centre, intercept and slope errors anticorrelate and partially cancel; far outside the range the slope error, amplified by x, dominates, giving 0.77 at x = 10.
2. Separation = 0.20/0.10 = 2σ. Mild tension: could be a fluctuation (about 5 percent probability for Gaussian errors), an understated uncertainty, a systematic, or a wrong theory. Two sigma alone decides nothing; it motivates scrutiny, not headlines.
3. Plot ln y against ln x: slope is the exponent 2, intercept is ln C. Uncertainty in ln y is σ_y/y, so weights must be recomputed point by point; equal σ_y becomes unequal errors in ln y, larger where y is small.
4. The intercept is the value at x = 0, far outside the data, so it is an extreme extrapolation with huge uncertainty, tightly anticorrelated with slope. Centring at x̄ = 105, fitting y = a′ + b(x − 105), makes a′ the value at the data centre, well determined and uncorrelated with b.
5. σ_b = 1.0/√25 = 0.20. Halving σ_y halves σ_b to 0.10. Doubling the x range quadruples Σ (x_i − x̄)² to 100, so σ_b = 1.0/10 = 0.10. Range is as valuable as point precision.
6. No. The intercept is 3σ from zero, evidence of an offset systematic or a wrong model. Forcing the line through the origin would bias the slope. Investigate the offset; report the free fit.

## Essay prompts

1. Least squares is maximum likelihood for Gaussian errors. Explain what likelihood means, why minimising χ² maximises it, and what changes when errors are not Gaussian or when x also has significant uncertainty.
2. "All models are wrong, but some are useful." Discuss in the context of fitting: how do residuals and χ² reveal model wrongness, and when is a wrong-but-useful model acceptable in physics?
