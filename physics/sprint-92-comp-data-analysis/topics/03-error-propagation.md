# Topic 3 — Error Propagation

Most quantities of interest are not measured directly. Density comes from mass and volume, resistance from voltage and current, gravitational acceleration from length and period. Each input carries uncertainty, and the calculated result inherits a combination of all of them. Error propagation is the set of rules for computing that inheritance correctly. Done well, it also answers a design question before any apparatus is built: which input measurement is worth improving, and which can be left crude because its contribution is already negligible?

## The general rule

Let a result f depend on measured quantities x and y, with uncertainties σ_x and σ_y. For small errors, a Taylor expansion gives the change in f produced by small changes in the inputs:

$$ Δf ≈ (∂f/∂x) Δx + (∂f/∂y) Δy $$

where ∂f/∂x means the rate of change of f with x holding y fixed. If the errors in x and y are independent and random, their contributions to the variance of f add, because cross terms average to zero over many repetitions:

$$ σ_f² = (∂f/∂x)² σ_x² + (∂f/∂y)² σ_y² $$

This is the master formula. Every special rule below is a case of it, and when in doubt, return to it. The derivatives are evaluated at the measured values. The formula assumes errors are small enough that f is nearly linear across the error range; for strongly nonlinear functions with large errors, the Monte Carlo method at the end of this topic is safer.

## Sums, differences, products, quotients

For a sum or difference, f = x ± y, both derivatives have magnitude 1, so absolute uncertainties add in quadrature:

$$ σ_f = √(σ_x² + σ_y²) $$

Note that subtraction does not reduce uncertainty. Measuring a small difference between two large quantities is therefore intrinsically imprecise: masses 10.2 ± 0.1 g and 9.8 ± 0.1 g differ by 0.4 ± 0.14 g, a 35 percent uncertainty from 1 percent inputs. Whenever possible, measure the small quantity directly rather than as a difference.

For a product or quotient, relative uncertainties add in quadrature. If f = xy or f = x/y, then

$$ σ_f/|f| = √((σ_x/x)² + (σ_y/y)²) $$

provided x and y are not near zero. For a power, f = x^n, the relative uncertainty is multiplied by |n|: σ_f/|f| = |n| σ_x/|x|. Squaring doubles relative error; taking a square root halves it. This is why timing a pendulum is so sensitive: g depends on 1/T², so timing errors count double, while length errors count once.

For other functions, use the derivative directly. If f = ln x, then σ_f = σ_x/x: a 1 percent error in x gives an absolute error of 0.01 in ln x. If f = e^x, then σ_f = e^x σ_x, so the relative error of the result equals the absolute error of the exponent. If f = sin θ with θ in radians, σ_f = |cos θ| σ_θ. Angles must be in radians in every derivative formula; forgetting this is a classic source of factors of 57.3.

Exact constants contribute nothing. Multiplying by 2, by π, or by a defined conversion factor scales the value and its absolute uncertainty together, leaving relative uncertainty unchanged.

## Correlated errors

The master formula assumed independence. When errors in x and y are correlated — they tend to move together — a covariance term appears:

$$ σ_f² = (∂f/∂x)² σ_x² + (∂f/∂y)² σ_y² + 2 (∂f/∂x)(∂f/∂y) Cov(x,y) $$

The covariance Cov(x,y) can be written as ρ σ_x σ_y, where the correlation coefficient ρ lies between −1 and +1. Correlation is not exotic. Two lengths measured with the same miscalibrated ruler share a scale error; two voltages measured with the same meter share its calibration error; temperature affects every part of an apparatus at once.

Correlation can help or hurt. For a difference f = x − y with positively correlated errors, the covariance term subtracts: common shifts cancel. Two lengths each uncertain by 0.10 cm with ρ = 0.8 give a difference uncertain by √(0.01 + 0.01 − 2 × 0.8 × 0.01) = √0.004 = 0.063 cm, better than the 0.14 cm for independent errors. This is why differential measurements — comparing against a reference under identical conditions — are so powerful. For a sum, the same correlation hurts. Ignoring correlation when it is present can misstate uncertainty in either direction, so shared instruments and shared conditions should always prompt the question: do these errors move together?

## Systematic errors in propagation

Random errors propagate by the quadrature rules above. Systematic errors require judgement. If a systematic effect is a shared calibration factor, it propagates like a correlated error and may cancel in ratios: the ratio of two voltages measured on the same meter is free of the meter's scale error. If systematics are independent between inputs, quadrature combination is a reasonable convention. If a systematic is a hard bound rather than a standard-deviation-like estimate — a manufacturer's maximum error, say — adding contributions linearly gives a worst-case bound, larger than the quadrature result. State which convention you used. The unforgivable option is to omit a systematic from the budget because it is awkward to classify.

## Monte Carlo propagation

When the function is strongly nonlinear, errors are large, or distributions are non-Gaussian, propagate by simulation. Draw many random samples of each input from its error distribution, compute f for each draw, and examine the distribution of results: its standard deviation is σ_f, and its percentiles give intervals even when the distribution is skewed. In Python:

```python
import numpy as np
rng = np.random.default_rng(0)
x = rng.normal(2.0, 0.05, 200000)
y = rng.normal(3.0, 0.10, 200000)
f = x * y
print(f.mean(), f.std())
```

This prints a mean near 6.00 and a standard deviation near 0.25, matching the analytic rule: relative errors 2.5 percent and 3.3 percent combine to 4.2 percent of 6.0, which is 0.25. Monte Carlo is also the honest way to handle quantities like ratios with denominators that can approach zero, where analytic formulas explode while the simulated distribution simply shows heavy tails.

> **Misconception:** Uncertainties always add directly: σ_f = σ_x + σ_y. Direct addition assumes errors always conspire in the same direction at full size, which overstates the uncertainty of independent random errors — sometimes by a large factor when many inputs contribute. Quadrature addition reflects that independent errors partially cancel. The opposite misconception is that the largest input uncertainty is the answer. Contributions must be weighted by their derivatives: a 10 percent error in a quantity that enters as a square root contributes 5 percent, and a precisely measured input can still dominate if its derivative is large. Always compute each term (∂f/∂x) σ_x separately and compare them; that comparison is the uncertainty budget, and it tells you where to improve the experiment.

## Worked examples

**Example 1 — Area.** A rectangle measures 12.4 ± 0.1 cm by 8.2 ± 0.1 cm. The area is 101.7 cm². Relative errors are 0.1/12.4 = 0.81 percent and 0.1/8.2 = 1.22 percent, combining to √(0.81² + 1.22²) = 1.46 percent. So σ_A = 0.0146 × 101.7 = 1.5 cm², and A = 101.7 ± 1.5 cm². The shorter side contributes more; measuring it more carefully pays best.

**Example 2 — Resistance.** Voltage V = 6.00 ± 0.05 V and current I = 0.50 ± 0.01 A give R = V/I = 12.0 Ω. Relative errors: 0.83 percent and 2.0 percent, combining to 2.17 percent, so σ_R = 0.26 Ω and R = 12.0 ± 0.3 Ω. The current measurement dominates by more than a factor of two in variance terms (2.0² against 0.83²), so a better ammeter, not a better voltmeter, improves the result.

**Example 3 — Density of a cylinder.** Mass m = 250.0 ± 0.5 g, radius r = 2.00 ± 0.02 cm, height h = 5.00 ± 0.05 cm. Volume = πr²h = 62.83 cm³, density = 250.0/62.83 = 3.98 g/cm³. Relative errors: mass 0.20 percent, radius doubled to 2.0 percent, height 1.0 percent. Combined: √(0.20² + 2.0² + 1.0²) = 2.24 percent, so σ = 0.09 g/cm³ and the density is 3.98 ± 0.09 g/cm³. The radius, entering squared, dominates the budget despite being measured to 1 percent.

## Exercises

1. Two resistors, 100 ± 2 Ω and 200 ± 3 Ω, are connected in series. Find the total resistance and its uncertainty, assuming independent errors. What if both errors are the same calibration factor?
2. A quantity f = x²y with x = 3.0 ± 0.03 and y = 2.0 ± 0.04. Compute f and σ_f.
3. An angle θ = 30° ± 1°. Compute sin θ and its uncertainty, converting the angle error to radians.
4. f = √x with x = 16.0 ± 0.4. Compute f and σ_f. Compare the relative errors.
5. Temperatures before and after heating are 20.0 ± 0.2 and 35.0 ± 0.2 degrees, measured with the same thermometer whose calibration offset is common. If the quoted errors are entirely the shared offset, what is the uncertainty in the temperature rise? If entirely independent reading noise?
6. A result depends on three inputs whose propagated contributions are 0.30, 0.10, and 0.05. Compute σ_f. How much does halving the smallest contribution help? Halving the largest?

### Solutions

1. Total = 300 Ω, σ = √(2² + 3²) = 3.6 Ω if independent. If both share one calibration factor, errors add linearly in the worst case: up to 5 Ω, and the relative error stays that of the calibration.
2. f = 9 × 2.0 = 18.0. Relative: x contributes 2 × 1 percent = 2 percent, y contributes 2 percent; combined 2.83 percent, so σ_f = 0.51. Report 18.0 ± 0.5.
3. sin 30° = 0.500. σ_θ = 1° = 0.01745 rad; σ_f = cos 30° × 0.01745 = 0.866 × 0.01745 = 0.015. So sin θ = 0.500 ± 0.015.
4. f = 4.0. Relative error in x is 2.5 percent; in f it is half, 1.25 percent, so σ_f = 0.05. Report 4.00 ± 0.05.
5. Shared offset cancels in the difference: uncertainty in the rise is zero from that source. Independent noise: √(0.2² + 0.2²) = 0.28 degrees. Real cases lie between, which is why the error budget must say which kind each term is.
6. σ_f = √(0.09 + 0.01 + 0.0025) = √0.1025 = 0.32. Halving the smallest: √(0.09 + 0.01 + 0.000625) = 0.317, negligible gain. Halving the largest: √(0.0225 + 0.01 + 0.0025) = 0.187, a large gain. Improve the dominant term.

## Essay prompts

1. Error propagation is as much a design tool as an analysis tool. Explain how an uncertainty budget, computed before building an apparatus, decides where money and effort should go. Use a concrete multi-input measurement and show the budget changing as components improve.
2. Correlated errors can cancel or compound. Explain covariance with a physical example of each, and discuss why differential measurement against a reference is such a recurring strategy in precision physics.
