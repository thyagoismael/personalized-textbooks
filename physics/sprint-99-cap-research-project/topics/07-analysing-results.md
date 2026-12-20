# Topic 7 — Analysing Results and Drawing Conclusions

Analysis is where data become evidence. Its tools — graphs, fits, statistical tests, model comparison — are powerful and correspondingly easy to misuse: a fit can be forced, a significance test can be shopped for, a graph can be scaled to exaggerate or hide. This topic covers the core analysis workflow for an independent project: plotting first, fitting with uncertainties, judging goodness of fit, comparing models fairly, and drawing conclusions whose strength matches the evidence.

## Plot first, fit second

The first analysis step is a graph of the raw data with uncertainty bars, before any model is imposed. The eye detects curvature, outliers, saturation, and drift that summary statistics conceal. Axes should start at sensible values, carry units, and use scales that do not distort: a truncated axis can make a 1 percent variation look like a cliff, while an excessively wide axis can hide a real trend. Logarithmic axes are appropriate for power laws, where they turn curves into straight lines whose slope is the exponent, and for quantities spanning orders of magnitude.

Transformations chosen from the model, as in plotting T² against L for a pendulum, linearise the expected relation so that agreement or disagreement is visible at a glance. The transformed plot does not replace the raw plot; both belong in the analysis record, because transformation can distort uncertainties — squaring a quantity doubles its relative uncertainty, as Topic 6 showed — and the reader is entitled to see the data as measured.

## Fitting lines and curves

Least-squares fitting chooses parameters minimising the sum of squared residuals, weighted by uncertainties when they differ. For a straight line y = a + bx, the fit returns intercept, slope, and their standard errors. The slope's standard error depends on the scatter about the line and on the spread of x values: widely spread x anchors the slope, which is the statistical echo of Topic 5's advice to span a generous range.

A fitted parameter without its uncertainty is half a result. Slope b = 1.94 ± 0.09 units tells a reader that values between roughly 1.76 and 2.12 are compatible at about 95 percent confidence, using ±2 standard errors as the approximate interval. Whether that interval includes the theoretically predicted value is the quantitative form of the question "does the model agree with data?" Overlap judgements should be made with numbers, not by eyeballing whether a line passes near points.

Correlation and the coefficient of determination R² describe how much of the variance in y is accounted for by the fit. R² near 1 means points hug the fitted curve relative to their overall spread. It does not mean the model is correct: a wrong model can fit well over a narrow range, and R² can be inflated simply by widening the x range. R² also says nothing about whether residuals match the stated uncertainties. It is a description of association, not a certificate of mechanism.

## Goodness of fit and residuals

The chi-square statistic, Σ((y_i − model_i)/σ_i)², tests fit against claimed uncertainties. Divided by degrees of freedom — data points minus fitted parameters — it should be near 1 for an adequate model with honest uncertainties. Values well above 1 indicate missing structure or underestimated uncertainties; values well below 1 suggest overestimated uncertainties or overfitting.

Residual plots carry the diagnostic detail that a single statistic compresses away. Residuals scattered randomly around zero, with size consistent with uncertainty bars, support the model. A curved pattern indicts the functional form. A trend indicts a slope or a drifting condition. A fan shape, growing with x, indicates proportional rather than constant uncertainty, calling for weighting or transformation. Analysis that reports a fit without examining residuals has skipped the step most likely to reveal new physics or hidden error.

## Comparing models and avoiding self-deception

Rival models are compared on equal terms: same data, same weighting, and a penalty for extra parameters. The Akaike information criterion,

$$ AIC = n ln(RSS/n) + 2k $$

combines fit quality (residual sum of squares RSS over n points) with parameter count k; lower is better, and differences of more than about 4 to 6 are considered meaningful support. The criterion formalises parsimony: extra parameters must earn their keep by improving fit enough to offset their penalty. Cross-validation takes a complementary approach, fitting on part of the data and testing prediction on the held-out remainder, which directly measures the generalisation that science cares about.

Statistical significance needs careful language. A p-value is the probability, assuming the null hypothesis, of obtaining data at least as extreme as those observed. It is not the probability that the null is true, nor the probability that the effect is real. Small p-values can accompany trivially small effects when n is huge, and large p-values can accompany important effects when n is small. Effect size with its confidence interval — how big, and how precisely known — is usually the more informative report. A null result, properly quantified as an upper limit ("any effect is smaller than X with 95 percent confidence"), is a genuine contribution, not a failed project.

Multiple testing inflates false discoveries: test twenty hypotheses at the 5 percent level and about one false positive is expected by chance. Exploratory analysis, which searches data for patterns, is therefore hypothesis generation; confirmation requires fresh data or a pre-stated test. The pre-commitment of Topic 1 and the protocol of Topic 5 exist precisely to keep this boundary visible. Sensitivity analysis completes the defences: repeat the analysis with flagged points included and excluded, with alternative reasonable models, with uncertainties scaled up. Conclusions that survive these perturbations are robust; conclusions that flip were never established.

Drawing conclusions means calibrating claim strength to evidence. "Consistent with", "supports", "rules out at the stated precision", and "inconclusive because" are distinct verdicts, and choosing among them honestly is the researcher's final scientific act in the project. Limitations are stated specifically — which systematic dominated, which range was not explored, which assumption went untested — because specific limitations tell the next researcher exactly where to push.

> **Misconception:** A high R² or a small p-value proves the model or the effect. R² measures association over the sampled range and can reward wrong models; p-values measure surprise under a null, not truth or importance. A second error is fitting until the curve passes through every point, mistaking flexibility for understanding. A third is reporting only the analysis that worked. Undisclosed flexibility — trying many models, subsets, and tests, then presenting the best as if it were the plan — manufactures significance from noise.

## Worked examples

**Example 1 — Linear fit with uncertainties.** Data points (x, y): (1, 2.1), (2, 3.9), (3, 6.2), (4, 7.8). Least squares gives slope b = 1.94 and intercept a = 0.15. Predicted values are 2.09, 4.03, 5.97, 7.91; residuals are +0.01, −0.13, +0.23, −0.11, with residual sum of squares 0.082. The residual standard deviation is √(0.082/2) ≈ 0.20, and the slope standard error is about 0.09, so b = 1.94 ± 0.09. A theoretical slope of 2.00 lies within one standard error: the data are consistent with theory. R² ≈ 0.996, high but, as argued, not by itself proof of the linear mechanism.

**Example 2 — Model comparison by AIC.** Thirty data points are fitted by a 2-parameter model with RSS = 12.0 and a 4-parameter model with RSS = 9.0. AIC for the simpler model is 30 ln(12.0/30) + 4 = 30 × (−0.916) + 4 ≈ −23.5. For the complex model: 30 ln(9.0/30) + 8 = 30 × (−1.204) + 8 ≈ −28.1. The complex model wins by about 4.6 AIC units despite its penalty, suggesting its extra structure captures something real — provided residuals also lose their pattern and the extra parameters have a physical interpretation.

**Example 3 — Interpreting a null result.** A claimed effect of 0.50 units is tested; the measured difference is 0.06 ± 0.10 units (standard error). The 95 percent interval is roughly 0.06 ± 0.20, from −0.14 to +0.26 units. The claimed 0.50 lies well outside, so the claim is ruled out at this precision, while effects up to about 0.26 units remain possible. Reporting the upper limit converts an apparently empty result into a quantitative constraint.

## Exercises

1. A fit gives slope 3.20 ± 0.15. Theory predicts 3.50. How many standard errors separate fit and theory, and what is the approximate 95 percent interval for the slope?
2. Residuals from a quadratic fit show a clear S-shaped pattern against x. What does this suggest, and what is a reasonable next step?
3. Twenty independent tests are run at the 5 percent significance level on data where all nulls are true. How many false positives are expected?
4. A model with k = 3 parameters fits n = 25 points with RSS = 10.0. Compute its AIC. A rival with k = 2 has RSS = 11.0: compute its AIC and state which is preferred.
5. Chi-square is 9 for a fit with 18 degrees of freedom. Interpret chi-square per degree of freedom.
6. An effect is measured as 0.02 ± 0.01 units with very large n, p < 0.05, while the application needs effects above 0.20 units to matter. Comment on significance versus importance.

### Solutions

1. Separation = (3.50 − 3.20)/0.15 = 2.0 standard errors. The 95 percent interval is approximately 3.20 ± 0.30, from 2.90 to 3.50. Theory sits at the edge: tension worth investigating, not yet a decisive rejection.
2. Structured residuals indicate the functional form is missing something — perhaps a cubic term, a saturation, or a second mechanism. Next steps: examine whether the pattern is physically interpretable, try a motivated alternative model, and compare by AIC and residual structure, not by R² alone.
3. Expected false positives = 20 × 0.05 = 1. A single "significant" result among twenty tests is therefore weak evidence without correction or replication.
4. Model 1: AIC = 25 ln(10.0/25) + 6 = 25 × (−0.916) + 6 ≈ −16.9. Model 2: AIC = 25 ln(11.0/25) + 4 = 25 × (−0.821) + 4 ≈ −16.5. The 3-parameter model is preferred, but by only 0.4 units: essentially a tie, so parsimony and physical interpretation should decide.
5. Chi-square per degree of freedom = 9/18 = 0.5. The fit is better than the uncertainties predict, suggesting uncertainties were overestimated, or the model is overfitting. Either way, the uncertainty budget deserves review.
6. The effect is statistically distinguishable from zero but practically negligible against the 0.20-unit requirement. Significance answers "is it nonzero?"; importance answers "is it big enough to matter?" Reports need the effect size and interval to address the second question.

## Essay prompts

1. "The residual plot is the conscience of the fit." Discuss what residuals reveal that R² and p-values cannot.
2. Exploratory and confirmatory analysis serve different purposes. Explain the boundary between them and the costs of blurring it.
