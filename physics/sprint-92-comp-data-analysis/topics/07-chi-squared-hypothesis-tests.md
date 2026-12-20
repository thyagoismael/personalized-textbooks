# Topic 7 — Chi-Squared Tests and Hypothesis Testing

A fit produces a χ² value. Is it good? A measurement disagrees with theory by 2.8σ. Should anyone care? Hypothesis testing is the disciplined way to answer such questions: state a null hypothesis, compute how surprising the data would be if it were true, and decide in advance how much surprise counts as evidence against it. Used well, it prevents both gullibility and stubbornness. Used badly — and it is often used badly — it manufactures false discoveries and buries real effects. This topic covers the chi-squared test in detail and the logic, and traps, of significance testing generally.

## The chi-squared distribution

If z_1, …, z_ν are independent standard Gaussian variables, the sum of their squares, χ² = Σ z_i², follows the **chi-squared distribution** with ν degrees of freedom. Its mean is ν and its variance is 2ν, so typical values lie within about √(2ν) of ν. This is exactly the situation in fitting: each normalised residual (y_i − f_i)/σ_i is approximately a standard Gaussian if the model is correct and uncertainties are honest, and fitting p parameters removes p degrees of freedom, leaving ν = N − p. Hence the working rule from earlier topics: χ² ≈ ν for a good fit, with fluctuations of order √(2ν).

The **p-value** of a fit is the probability, assuming the model and uncertainties are correct, of obtaining a χ² at least as large as the one observed. Small p means the data would be surprising under the model. Some reference values: χ² = 12 with ν = 5 gives p = 0.035; χ² = 18 with ν = 10 gives p = 0.055; χ² = 25 with ν = 10 gives p = 0.0053; χ² = 7.5 with ν = 5 gives p = 0.19. A fit with p = 0.19 is unremarkable. A fit with p = 0.005 demands explanation: wrong model, underestimated uncertainties, unrecognised systematics, or a rare fluctuation — in roughly that order of likelihood in real laboratories.

The test is two-sided in spirit. χ² far below ν, giving p very close to 1, is also evidence of a problem: χ² = 2 with ν = 10 has p = 0.996, meaning only 0.4 percent of honest datasets would agree with the model that well. Overestimated uncertainties are the usual cause; adjusted or selected data are the worrying one. Goodness of fit should be neither too bad nor too good.

## Degrees of freedom, carefully

Degrees of freedom count independent constraints minus fitted parameters. Fitting a straight line to 5 points leaves ν = 3. Fitting a constant to 8 measurements leaves ν = 7. Testing a fully specified model with no fitted parameters — comparing data with a firm theoretical curve — leaves ν = N. For binned counts compared with a model whose normalisation is fitted to the total count, one degree is lost. Miscounting ν shifts p-values and can turn a pass into a fail, so the count should be stated explicitly whenever χ² is reported: "χ² = 12.0 for 5 degrees of freedom", never a bare χ².

The chi-squared test also applies to count data in bins: χ² = Σ (O_i − E_i)²/E_i, where O_i is the observed count and E_i the expected count under the null hypothesis, using the Poisson variance E_i. The approximation requires expected counts not too small, conventionally at least about 5 per bin; sparse bins should be merged or treated with exact Poisson methods.

## The logic of significance

A hypothesis test begins with a **null hypothesis** H_0: the model is correct, the effect is absent, the coin is fair. The p-value is the probability of data at least as extreme as observed, computed assuming H_0. If p falls below a pre-chosen threshold α, conventionally 0.05, H_0 is rejected; otherwise it is not rejected — which is not the same as accepting it as true. Failing to reject may mean H_0 is correct or merely that the experiment lacks the precision to tell. Absence of evidence is not evidence of absence, and a well-designed test states its power: the size of effect it would probably have detected.

Two error types frame the trade-off. A **Type I error** rejects a true null hypothesis; its rate is α by construction. A **Type II error** fails to reject a false null hypothesis; its rate depends on the true effect size and the data volume. Lowering α protects against false claims at the cost of missing real effects. Fields choose thresholds by the cost of each error: 5σ, p ≈ 3 × 10⁻⁷, for particle discoveries where false claims are expensive and systematics lurk; looser thresholds where follow-up is cheap.

## What p-values are not

The p-value is not the probability that the null hypothesis is true. It is a probability about data given the hypothesis, not about the hypothesis given the data; converting one to the other requires prior probabilities, the Bayesian machinery. A result with p = 0.04 does not mean a 96 percent chance the effect is real. If the effect was implausible beforehand and many similar tests were run, most such results are false alarms. Relatedly, p = 0.049 and p = 0.051 are evidentially almost identical; treating the 0.05 line as a cliff between truth and nothing is a ritual, not statistics. Report the actual p-value, the effect size, and its uncertainty, and let readers judge.

## Multiple testing and the look-elsewhere effect

Test twenty independent null hypotheses at α = 0.05 and the probability that at least one falsely rejects is 1 − 0.95²⁰ = 0.64. Searching a spectrum for a bump anywhere, trying many analysis choices, or testing many subgroups all multiply the chances of a fluke. This **look-elsewhere effect** means local significance, at the most interesting spot, overstates global significance, accounting for everywhere one could have looked. Corrections range from simple Bonferroni division of α by the number of tests to full simulation of the search procedure. The cleanest protection is to specify the test before seeing the data, or to confirm a surprising result on fresh data collected after the hypothesis was frozen. Data dredging — searching until something passes, then reporting only that test — invalidates p-values completely, because the reported test was selected precisely for its small p.

## Significance versus importance

With enough data, trivially small effects become statistically significant. A difference measured to 0.01 percent that differs from theory by 0.03 percent is 3σ and may matter greatly for fundamental physics or not at all for engineering. Always pair significance with effect size: how large is the deviation, in physical units, and does that size matter for the question at hand? Conversely, an important effect measured imprecisely may fail significance while remaining the most interesting lead available. Statistics quantifies surprise; judgement decides importance.

> **Misconception:** A p-value of 0.03 means there is a 3 percent chance the result is a fluke and a 97 percent chance the effect is real. This inverts the conditional probability. The p-value assumes the null hypothesis and asks about data; the probability that the effect is real depends also on how plausible it was before the experiment and how many tests were performed. A second misconception: χ²/ν near 1 proves the model is correct. It proves the model is consistent with the data at the stated uncertainties — a wrong model with generous error bars passes easily, and a correct model with underestimated errors fails. The test examines model and uncertainties jointly, never the model alone.

## Worked examples

**Example 1 — Judging a fit.** A model fitted to 12 points with 2 parameters gives χ² = 18.0, so ν = 10 and p = 0.055. The fit is borderline: about 1 dataset in 18 would look this bad under a correct model. Verdict: acceptable but worth scrutiny — examine residuals for structure, check whether uncertainties might be slightly underestimated, and avoid strong claims resting on this fit alone. Had χ² been 25.0, p = 0.0053, the model or uncertainties would need revision before proceeding.

**Example 2 — Testing a die.** A die rolled 120 times gives counts 18, 22, 15, 25, 20, 20 for faces 1 to 6. Under fairness each expectation is 20, so χ² = (4 + 4 + 25 + 25 + 0 + 0)/20 = 58/20 = 2.9 with ν = 5, giving p ≈ 0.71. No evidence against fairness. Had the counts been 30, 10, 20, 20, 20, 20, χ² = (100 + 100)/20 = 10.0, p ≈ 0.075: suggestive but not conclusive; roll more times rather than accusing the die.

**Example 3 — A coin and a claim.** A coin tossed 100 times lands heads 60 times. Under fairness the expected count is 50 with standard deviation √(100 × 0.5 × 0.5) = 5, so the result is (60 − 50)/5 = 2.0σ, p ≈ 0.046 two-sided. By the 0.05 ritual this "rejects fairness", yet 1 fair coin in 22 does this. If the coin was chosen for testing because it looked suspicious in earlier tosses, the true p-value is larger still. The sensible response is more tosses with a pre-registered stopping rule, not a conclusion.

## Exercises

1. A fit to 15 points with 3 parameters gives χ² = 30.0. State ν, estimate p from the reference values in this topic or a table, and give a verdict.
2. A fit gives χ² = 3.0 with ν = 12. Why is this worrying, and what are two possible causes?
3. Explain, in one or two sentences each, Type I error, Type II error, and statistical power.
4. A researcher tests 50 independent effects, all truly absent, at α = 0.05. About how many significant results are expected, and what is the probability of at least one?
5. Binned counts observed: 12, 18, 30 against expectations 15, 15, 30. Compute χ² and ν, assuming no fitted parameters, and comment.
6. A result is significant at p = 0.001 but the effect size is 0.01 percent, irrelevant for the application. A second result has p = 0.08 with a large, important effect. Discuss how each should be reported and acted on.

### Solutions

1. ν = 15 − 3 = 12. χ² = 30 with ν = 12 gives p ≈ 0.0027. The model, the uncertainties, or both are very likely wrong; do not proceed without investigation.
2. χ² far below ν means agreement far better than the uncertainties predict; p is above 0.99. Causes: uncertainties overestimated, or data selected, smoothed, or adjusted toward the model. Either way the stated errors cannot be taken at face value.
3. Type I: rejecting a true null hypothesis, rate α. Type II: failing to reject a false null hypothesis. Power: the probability of correctly rejecting when an effect of a stated size is present; one minus the Type II rate for that effect size.
4. Expected false positives: 50 × 0.05 = 2.5. Probability of at least one: 1 − 0.95⁵⁰ = 0.92. A few "significant" results are guaranteed by chance alone.
5. χ² = (9 + 9 + 0)/15 = 1.2, ν = 3, p ≈ 0.75. The counts are entirely consistent with expectations.
6. Report both significance and effect size. The first is a real but unimportant effect; note it and move on. The second is inconclusive evidence for something that matters; the correct action is a better-powered experiment, not dismissal. Significance alone ranks neither importance nor the right next step.

## Essay prompts

1. "The p-value is the most misunderstood number in science." Explain the misunderstanding, why it persists, and what should be reported alongside or instead of p-values to support sound conclusions.
2. Discovery thresholds range from p = 0.05 in some fields to 5σ in particle physics. What factors should set a field's threshold? Discuss false positives, systematics, replication, and the cost of missing real effects.
