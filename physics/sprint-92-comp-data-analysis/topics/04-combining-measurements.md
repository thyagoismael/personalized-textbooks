# Topic 4 — Combining Measurements and Judging Consistency

Science rarely rests on one measurement. Different runs, different instruments, and different laboratories measure the same quantity with different precisions, and someone must combine them into a single best value — or decide that they disagree too much to combine at all. This topic gives the optimal combination rule, the weighted mean, and the consistency checks that must accompany it. The same mathematics reappears inside least-squares fitting, so it is worth learning here in its simplest form.

## The weighted mean

Suppose independent measurements x_i have known uncertainties σ_i, not necessarily equal. The best combined estimate weights each measurement by the inverse of its variance, w_i = 1/σ_i²:

$$ x̄_w = (Σ w_i x_i)/(Σ w_i), σ_x̄_w = 1/√(Σ w_i) $$

where both sums run over all measurements. A measurement with half the uncertainty of another receives four times the weight. The combined uncertainty is smaller than any individual σ_i, as it must be: more information cannot make a correct analysis worse. If all σ_i are equal, the weighted mean reduces to the ordinary mean and σ_x̄_w = σ/√N, recovering Topic 2.

Why inverse variance? Among all weighted averages with weights summing to one, this choice minimises the variance of the result; it is also the maximum-likelihood estimate for Gaussian errors. Any other weighting — equal weights despite unequal precisions, or weights proportional to 1/σ_i instead of 1/σ_i² — gives a less precise combination, sometimes much less. One very precise measurement should dominate; inverse-variance weighting lets it, in exact proportion to the information it carries.

Two warnings. First, the σ_i must be honest. A measurement that understates its uncertainty grabs excessive weight and drags the combination toward itself while shrinking the quoted error — the worst of both worlds. Second, the measurements must be independent, or correlations must be included. Ten results sharing one calibration systematic are not ten independent confirmations; combining them as if independent understates the uncertainty, because the shared component does not average down. In careful work the shared systematic is carried separately, as in Topic 1, and only the independent parts are combined by inverse variance.

## Are the measurements consistent?

Before combining, ask whether the scatter of the x_i around x̄_w matches their quoted uncertainties. The test statistic is

$$ χ² = Σ ((x_i − x̄_w)/σ_i)² $$

the sum of squared deviations measured in units of each uncertainty. If the uncertainties are correct and errors Gaussian, χ² is expected to be about ν = N−1, the number of degrees of freedom (one parameter, the mean, was fitted). Each term contributes about 1 on average. A χ² much larger than ν means the measurements disagree more than their error bars allow: some uncertainty is understated, or a systematic difference exists between methods. A χ² much smaller than ν means uncertainties were overestimated, or the data were unconsciously selected or adjusted toward agreement — also a warning sign, since honest independent data rarely agree too well.

Topic 7 develops χ² into a full hypothesis test with probabilities. Here the working rule suffices: χ²/ν near 1, combine confidently; χ²/ν of several, investigate before combining; χ²/ν far below 1, ask why the agreement is suspiciously good.

When measurements are inconsistent but must still be combined — as happens when world averages of physical constants are formed — one convention is to scale all uncertainties up by √(χ²/ν), the factor that would make χ²/ν = 1, and then combine. This "scale factor" approach admits that errors were underestimated while preserving relative weights. It is a pragmatic patch, not a cure: it cannot fix a biased measurement, and it should always be reported when used.

## Comparing two results

The simplest consistency question: do two results, x_1 ± σ_1 and x_2 ± σ_2, agree? Their difference d = x_1 − x_2 has uncertainty σ_d = √(σ_1² + σ_2²) if independent. The ratio |d|/σ_d, sometimes called the pull or z-score, measures disagreement in standard deviations. Below about 2, agreement is unremarkable. Between 2 and 3, tension worth noting. Above 3, something is likely wrong with at least one result or its uncertainty — though with many comparisons being made across a field, occasional 3σ disagreements occur by chance, a point Topic 7 quantifies.

Comparing with a theoretical prediction works identically, treating the prediction as a measurement with its own uncertainty, often zero. A measured value 3σ from a firm prediction is not automatically a discovery; the history of physics is littered with 3σ effects that vanished. The burden of proof rises with the surprisingness of the claim, and systematic error, not statistics, is the usual culprit.

## Outliers

Sooner or later a data point sits far from the rest. The rules are strict because the temptation is strong. A point may be rejected if there is an independent, recorded reason: the instrument glitched, the sample was dropped, a log entry notes interference. A point may not be rejected merely because it is far away; that is selecting data to fit expectations, and it biases every subsequent statistic. Statistical tests for outliers exist — Chauvenet's criterion rejects a point if the expected number of points at least that extreme is below 0.5 — but they assume Gaussian errors and honest σ, and they should be decided before looking at which point they remove.

The safe practice is sensitivity reporting: analyse with and without the suspect point, and show both. If conclusions survive either way, the outlier does not matter. If they do not, the honest conclusion is that more data are needed. Robust estimators such as the median offer a middle path, limiting any single point's influence without deleting it.

## Calibration and reference measurements

Combining is also how instruments are calibrated: measure a known standard repeatedly, and the weighted mean of (reading − standard) estimates the offset, with uncertainty from the combination rule. Interleaving standard measurements with unknown measurements converts slow drift from a systematic error into a tracked, correctable quantity. The general principle: any systematic you can measure, you can subtract, leaving only the uncertainty of the correction. Experimental design is largely the art of arranging such self-calibration.

> **Misconception:** If two measurements disagree, one of them must be wrong and the better-looking one should be kept. Disagreement beyond error bars means at least one uncertainty budget is incomplete; it does not identify which. Discarding the inconvenient result and keeping the agreeable one is confirmation bias with arithmetic attached. The correct responses are to find the missing systematic, enlarge uncertainties honestly, or take more data — and to report the tension either way. A related misconception: averaging many results automatically cancels systematics. It cancels only independent errors; shared systematics survive averaging at full strength.

## Worked examples

**Example 1 — Weighted mean of three results.** Measurements of g: 9.81 ± 0.03, 9.78 ± 0.05, 9.85 ± 0.02 m/s². Weights are 1/0.03² = 1111, 1/0.05² = 400, and 1/0.02² = 2500, summing to 4011. The weighted mean is (1111 × 9.81 + 400 × 9.78 + 2500 × 9.85)/4011 = 9.832 m/s², with σ = 1/√4011 = 0.016 m/s². The most precise measurement pulls the result toward 9.85, as it should. Consistency: χ² = ((9.81−9.832)/0.03)² + ((9.78−9.832)/0.05)² + ((9.85−9.832)/0.02)² = 0.54 + 1.08 + 0.81 = 2.43 with ν = 2, so χ²/ν = 1.2 — acceptable agreement.

**Example 2 — Tension between two results.** Two methods give 5.20 ± 0.05 and 5.00 ± 0.05 in the same units. The difference is 0.20 with σ_d = √(0.05² + 0.05²) = 0.071, a pull of 0.20/0.071 = 2.8σ. This is tension, not yet proof of error in either. Combining them naively gives 5.10 ± 0.035, but χ² = 8.0 with ν = 1 warns that the quoted uncertainties are probably too small. Scaling by √(8.0/1) = 2.83 gives the more honest 5.10 ± 0.10 — or better, find the systematic difference between the methods.

**Example 3 — An outlier.** Six values: 10.1, 10.3, 10.2, 10.4, 10.2, 11.5. With all six, the mean is 10.45 and s = 0.52; the last point is (11.5 − 10.45)/0.52 = 2.0 standard deviations from the mean — not extreme by Chauvenet's criterion for N = 6, which requires roughly 1.73σ... in fact 2.0 exceeds that, so the criterion would reject it, but the criterion's verdict is only as good as the Gaussian assumption. Without it, the mean is 10.24 and s = 0.11. The two analyses differ by 0.21, about twice the smaller s. Report both, check the logbook, and take more data rather than silently deleting.

## Exercises

1. Combine 10.0 ± 0.1, 10.4 ± 0.2, and 9.9 ± 0.1 by inverse-variance weighting. Compute χ² and comment.
2. Two results: 3.40 ± 0.04 and 3.52 ± 0.03. Compute the pull. Do they agree at the 2σ level?
3. A measurement with σ = 0.01 is combined with nine measurements each with σ = 0.03. What fraction of the total weight does the precise measurement carry? What is the combined σ?
4. Five measurements of one quantity give χ² = 0.8 about their weighted mean. Is this reassuring or suspicious? Explain.
5. Results A and B share a calibration systematic of 0.5 percent; each also has independent random error of 0.5 percent. What is the uncertainty of their average? What would naive inverse-variance combination claim?
6. State Chauvenet's criterion and one reason it can mislead. What should be reported when a point is rejected by it?

### Solutions

1. Weights 100, 25, 100 sum to 225. Mean = (1000 + 260 + 990)/225 = 10.00, σ = 1/√225 = 0.067. χ² = 0 + (0.4/0.2)² + (0.1/0.1)² = 0 + 4 + 1 = 5.0 with ν = 2, χ²/ν = 2.5: noticeable tension, driven by the middle value; investigate or scale uncertainties by √2.5 = 1.58.
2. Difference 0.12, σ_d = √(0.04² + 0.03²) = 0.05, pull = 2.4σ. They do not agree at 2σ; there is moderate tension.
3. Weights: 10000 against nine lots of 1111, totalling 20000. The precise measurement carries half the weight. Combined σ = 1/√20000 = 0.0071.
4. Suspicious. With ν = 4, χ² should average 4; 0.8 means agreement far better than the error bars predict, suggesting overestimated uncertainties or data adjusted toward each other. Topic 7 gives the probability: χ² this small or smaller occurs only about 6 percent of the time.
5. Random parts average down: 0.5/√2 = 0.35 percent. The shared systematic stays 0.5 percent. Total = √(0.35² + 0.5²) = 0.61 percent. Naive combination treats each total error, √(0.5² + 0.5²) = 0.71 percent, as independent and claims 0.71/√2 = 0.50 percent — understating the true uncertainty.
6. Reject a point if the expected number of points at least as extreme, N times the Gaussian tail probability beyond its deviation, is below 0.5. It misleads when errors are non-Gaussian or σ is estimated from the same small sample including the outlier. Report the rejection, the criterion, and the analysis both with and without the point.

## Essay prompts

1. World averages of physical constants sometimes scale uncertainties when experiments disagree. Defend and criticise this practice. What information is lost when a single combined number replaces the individual results?
2. "Never throw away data" and "never let one bad point ruin a result" are both heard in laboratories. Reconcile them into a defensible outlier policy, covering recorded faults, statistical tests, robust estimators, and reporting.
