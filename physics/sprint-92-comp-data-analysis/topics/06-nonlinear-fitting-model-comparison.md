# Topic 6 — Nonlinear Fitting and Model Comparison

Nature is under no obligation to be linear. Decay curves fall exponentially, resonances peak, oscillations swing sinusoidally, and inverse-square laws curve steeply. Nonlinear least squares extends Topic 5 to such models: the same χ² is minimised, but the minimisation must be done iteratively by computer, and parameter uncertainties come from the local curvature of χ² near its minimum. This topic covers how those fits work, how their uncertainties and correlations are obtained, and the harder question that follows: when several models fit, which should be believed?

## Minimising χ² iteratively

For a model f(x; θ) with parameters θ — amplitude and lifetime for a decay, centre and width for a peak — define

$$ χ²(θ) = Σ ((y_i − f(x_i; θ))/σ_i)² $$

Unlike the linear case, setting derivatives to zero gives equations that cannot be solved in closed form. Algorithms such as Levenberg–Marquardt start from an initial guess, approximate the model locally by its tangent plane, solve the resulting linear problem for a step, and repeat until χ² stops improving. Good initial guesses matter: a decay fit started with a lifetime a hundred times too large may wander or converge to a false minimum. Plotting the data and estimating parameters by eye first — amplitude from the first point, lifetime from the time to fall by a factor of e — is not old-fashioned; it is how fits are made reliable.

Verify convergence: restart from perturbed starting values, check parameters are not stuck at bounds, and inspect residuals. A fit whose residuals curve systematically is the best version of a wrong model, not a good fit.

## Parameter uncertainties from curvature

Near the minimum, χ² rises quadratically as parameters move away. The parameter covariance matrix is obtained from the curvature: roughly, Cov = 2 × (matrix of second derivatives of χ²/2)⁻¹, evaluated at the minimum, generalising the linear formulas of Topic 5. A sharply curved χ² valley means well-determined parameters; a shallow valley means poor determination; a tilted valley means correlated parameters. The rule for one parameter, holding others re-optimised, is that its 1σ interval is where χ² rises by Δχ² = 1 above the minimum; Δχ² = 4 gives 2σ, and Δχ² = 9 gives 3σ. For joint regions of two parameters the thresholds are larger: Δχ² = 2.30 for the 68 percent contour. Confusing these is a standard source of wrong confidence regions.

When the model is strongly nonlinear, χ² valleys are asymmetric and symmetric ± errors misrepresent the uncertainty. Reporting asymmetric intervals from the Δχ² = 1 crossings — for example τ = 2.0 with +0.3/−0.2 — is then more honest. Software that returns only a covariance matrix is making a local quadratic approximation; for small datasets or parameters near physical boundaries, such as a variance that cannot go below zero, that approximation can fail badly.

## Degeneracy and identifiability

Sometimes two parameters trade against each other almost perfectly: a decay observed for much less than one lifetime constrains mainly the initial slope, so amplitude and lifetime are strongly correlated and individually uncertain. The covariance matrix reveals this through correlation coefficients near ±1. Remedies are physical, not mathematical: take data over a wider range, fix one parameter from an independent measurement, or reparametrise in terms of the combination the data actually constrain. Quoting two parameters with huge anticorrelated errors, without the correlation, invites readers to use them wrongly.

## Comparing models

Adding parameters always reduces χ², because a more flexible model can chase noise as well as signal. Model comparison therefore asks whether the improvement justifies the extra complexity. For nested models — one obtained from the other by fixing parameters — the change Δχ² is itself chi-squared distributed under the simpler model, with degrees of freedom equal to the number of added parameters. Improving χ² by 9 with one extra parameter is a 3σ effect; improving it by 1 is nothing. This likelihood-ratio logic underlies significance claims for new effects: a bump in a spectrum is a candidate discovery only if adding the peak improves χ² by an amount chance cannot plausibly produce, conventionally Δχ² corresponding to 5σ in particle physics.

For non-nested models, information criteria balance fit quality against parameter count. The Akaike information criterion,

$$ AIC = χ² + 2k $$

for Gaussian errors with known σ, where k is the number of parameters, penalises each parameter by 2. Lower AIC is better; differences below about 2 are negligible, above about 6 are strong evidence. The Bayesian information criterion penalises more heavily, k ln N, favouring simpler models as data accumulate. Neither criterion proves a model true; both estimate which model will predict new data best, which is usually the practical question. Physical plausibility remains a legitimate and necessary input: a model that fits marginally better but violates a conservation law should lose to one that respects it.

## Overfitting

A polynomial of degree N−1 passes exactly through N points, giving χ² = 0 and learning nothing: it has memorised the noise. Between the straight line and that extreme lies a continuum of overfitting, where the model bends to accommodate fluctuations and predicts new data worse than a simpler model would. Warning signs are parameters with huge correlated uncertainties, wild behaviour between or beyond data points, and χ² far below the degrees of freedom. Cross-validation — fitting part of the data and testing prediction on the rest — exposes overfitting directly and is standard practice when models are flexible.

## When least squares is not enough

Least squares assumes Gaussian errors in y with known σ_i and negligible error in x. When counts are small, Poisson likelihood replaces χ². When x has significant uncertainty, both coordinates must be fitted, accounting for error in each. When outliers contaminate data, robust loss functions that grow more slowly than the square for large residuals limit their pull. The unifying principle is maximum likelihood: write down the probability of the data given the parameters, under an honest noise model, and maximise it. Least squares is the Gaussian special case, not a law of nature.

In code, a weighted exponential fit is:

```python
import numpy as np
from scipy.optimize import curve_fit
t = np.array([0, 1, 2, 3, 4.])
y = np.array([102, 58, 39, 20, 15.])
s = np.sqrt(y)
def model(t, A, tau):
    return A * np.exp(-t / tau)
par, cov = curve_fit(model, t, y, sigma=s,
                     absolute_sigma=True, p0=[100, 2])
print(par, np.sqrt(np.diag(cov)))
```

This gives A ≈ 100.4 ± 8.9 counts and τ ≈ 1.99 ± 0.21 in the time units used, Example 1 below. Note `absolute_sigma=True`: without it, the covariance is rescaled so that χ²/ν = 1, silently assuming the error bars were wrong by a common factor.

> **Misconception:** The model with the smallest χ² is the best model. Extra parameters always reduce χ², even when fitting pure noise, so raw χ² comparison rewards complexity without limit. Compare Δχ² against the number of added parameters, or use an information criterion, and demand that improvements be large compared with what chance provides. A second misconception: a converged fit with small parameter errors must be correct. Small errors mean the data constrain the parameters of that model sharply; if the model family is wrong, they constrain the wrong quantities sharply. Residual structure and χ²/ν test the model; parameter errors do not.

## Worked examples

**Example 1 — Exponential decay.** Counts at t = 0, 1, 2, 3, 4 are 102, 58, 39, 20, 15, with Poisson uncertainties √y: about 10.1, 7.6, 6.2, 4.5, 3.9. The fit A e^(−t/τ) gives A = 100.4 ± 8.9 and τ = 1.99 ± 0.21, with χ² = 0.69 for ν = 5 − 2 = 3. The lifetime is determined to about 11 percent. The small χ² is not suspicious at this level; Topic 7 shows χ² this small or smaller occurs about 12 percent of the time for ν = 3.

**Example 2 — Line versus quadratic.** Data (0, 0.8), (1, 2.3), (2, 4.9), (3, 10.4), (4, 16.8), σ = 0.4 each. A straight-line fit gives χ² = 73.3 with ν = 3 — hopeless; residuals curve obviously. A quadratic gives coefficients approximately 0.91, 0.38, 0.83 for the constant, linear, and quadratic terms, with χ² = 1.31 and ν = 2. The improvement Δχ² = 72 for one added parameter is overwhelming evidence for curvature. AIC agrees: line 73.3 + 4 = 77.3 against quadratic 1.31 + 6 = 7.31.

**Example 3 — Is the extra parameter worth it?** A model with k = 2 gives χ² = 20; adding a parameter (k = 3) gives χ² = 14; adding another (k = 4) gives χ² = 13.5, all on the same data. AIC values: 24, 20, and 21.5. The third parameter earns its keep (Δχ² = 6, about 2.4σ for one parameter, and AIC improves by 4); the fourth does not (Δχ² = 0.5, AIC worsens). Choose k = 3, while noting the evidence is moderate, not decisive.

## Exercises

1. A fit minimum has χ² = 12.0. For one parameter of interest, at what χ² values do the 1σ and 3σ interval boundaries lie, with other parameters re-optimised?
2. Adding a peak to a spectrum model improves χ² from 60 to 51. How significant is the peak, roughly, in standard deviations? Would this claim a discovery in particle physics?
3. Two models on N = 50 points: model A, k = 2, χ² = 55; model B, k = 5, χ² = 48. Compute AIC for each and state which is preferred and how strongly.
4. A decay fit over t much shorter than τ returns A and τ with correlation −0.99 and huge individual errors. Explain physically and give two remedies.
5. Why can a degree-9 polynomial through 10 points have χ² = 0 yet be a terrible model? Name a practical test that exposes this.
6. Counts in a bin are 3 events. Why is Gaussian least squares with σ = √3 questionable here, and what should replace it?

### Solutions

1. Δχ² = 1 gives χ² = 13.0 for 1σ; Δχ² = 9 gives χ² = 21.0 for 3σ.
2. Δχ² = 9 for one added parameter (roughly, if peak position is fixed) corresponds to 3σ. Interesting, not a discovery; the conventional discovery threshold is 5σ, Δχ² = 25, partly because systematic errors and searching many positions inflate false alarms.
3. AIC_A = 55 + 4 = 59. AIC_B = 48 + 10 = 58. Model B is preferred by only 1 unit — negligible evidence. The simpler model A remains entirely viable.
4. Over a short interval the exponential is nearly linear, so data constrain mainly the initial value and slope, that is A and A/τ; increasing A while increasing τ keeps both nearly fixed, hence anticorrelation. Remedies: observe for several lifetimes, or fix A from an independent measurement, or report the constrained combination.
5. With as many parameters as points, the model interpolates noise exactly and oscillates wildly between points; it has memorised, not learned. Cross-validation — fit a subset, predict the held-out points — exposes the failure, as does χ² far below ν on training data with poor prediction elsewhere.
6. Poisson fluctuations with mean 3 are strongly asymmetric: the count can fall by at most 3 but can rise much further, so symmetric Gaussian errors misrepresent the likelihood and can bias fits. Use Poisson maximum likelihood, comparing observed counts with model means through the Poisson probability directly.

## Essay prompts

1. Model selection balances fit quality against complexity. Explain why, using Δχ², AIC, and overfitting, and discuss the role of physical plausibility that no criterion captures. When should a worse-fitting model be preferred?
2. A 3σ bump appears in a spectrum. Trace everything that must be checked — statistics, systematics, search effects, replication — before it should be believed, and explain why discovery thresholds are set as high as 5σ in some fields.
