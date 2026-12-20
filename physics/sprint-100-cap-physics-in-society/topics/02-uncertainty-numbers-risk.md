# Topic 2 — Uncertainty, Numbers, and Risk

Physics rarely delivers certainties; it delivers measurements with uncertainties, models with domains of validity, and probabilities that must guide decisions. Communicating those quantities honestly is a technical skill with its own mathematics. A number without an uncertainty is an unfinished statement, a percentage without a base rate is a trap, and a risk quoted only in relative terms can make a trivial danger sound enormous or a serious one sound small. This topic builds the quantitative habits that keep public statements about physics — from weather forecasts to radiation doses to climate projections — truthful under pressure.

## Absolute, relative, and percentage-point changes

Three different statements hide inside the word "increase". If a risk rises from 2 percent to 3 percent, the absolute increase is 1 percentage point, the relative increase is 50 percent, and the ratio is 1.5. All three are correct; they create very different impressions. Honest communication gives the absolute numbers first — "from 20 in 1,000 to 30 in 1,000" — and adds the relative figure only with its base attached. Natural frequencies, counts out of a stated total, are consistently understood better than percentages, because the denominator stays visible.

The same discipline applies to benefits. A measure that cuts a risk from 2 percent to 1 percent halves it relatively, yet the absolute reduction is 1 percentage point, so 100 people must adopt the measure for one to benefit: the number needed to treat is 1/0.01 = 100. Whether that is worthwhile depends on cost and side effects, which is exactly the judgement the absolute figure enables and the relative figure conceals.

$$ Δ_abs = p₂ − p₁,   Δ_rel = (p₂ − p₁)/p₁,   NNT = 1/|p₂ − p₁| $$

## Uncertainty: what the ± actually means

A measurement reported as 9.81 ± 0.02 m/s² claims that the value lies in an interval, with a stated confidence. For a normally distributed error, ±1 standard deviation covers about 68 percent of cases and ±2 covers about 95 percent. Communicators must say which convention is in use, because "the error bar" alone is ambiguous by a factor of two. They must also distinguish uncertainty in a measurement from variability in the world: tomorrow's temperature is uncertain partly because instruments are imperfect and partly because the atmosphere is chaotic; better instruments fix only the first part.

Relative uncertainty governs how many digits deserve printing. A length of 1.234 m measured to ±0.05 m should be reported as 1.23 ± 0.05 m; the fourth digit is noise wearing a uniform. Rounding to match the uncertainty is not pedantry — extra digits claim knowledge that does not exist, and audiences, including other scientists, read them as precision. When combining quantities, uncertainties combine too: for independent errors, relative uncertainties of a product add in quadrature, so two 3 percent measurements multiplied give about 4.2 percent, not 6 percent and not 3 percent.

## Base rates and Bayes' rule

The most consequential communication error in applied science is ignoring the base rate. Suppose a screening test detects a condition with 99 percent sensitivity and a 1 percent false-positive rate, and the condition affects 0.1 percent of the population. A positive result feels like near-certainty. Bayes' rule says otherwise:

$$ P(condition | positive) = P(positive | condition) P(condition) / P(positive) $$

In natural frequencies: of 100,000 people, 100 have the condition and about 99 test positive; 99,900 do not, and 1 percent of them, 999 people, also test positive. Of 1,098 positives, only 99 are true, about 9 percent. The test is excellent and the positive is still probably false, because the condition is rare. Any public claim of the form "the test is 99 percent accurate" that omits prevalence is, in effect, misinformation, however innocent the intent.

The same structure governs physics claims: an anomaly detector, a gravitational-wave trigger, a claimed new particle. A 5-sigma threshold in particle physics corresponds to a false-alarm probability of about 3 × 10⁻⁷ per trial, yet with millions of trials across many searches, base rates still discipline belief. Extraordinary claims require not just small p-values but a prior plausibility assessment, stated openly.

## Risk: probability times consequence, over time

Risk communication fails when probability and consequence are quoted separately or when time frames vanish. A one-in-a-million annual risk and a one-in-a-million lifetime risk differ by roughly a factor of eighty. Expected harm, probability multiplied by consequence, is a useful first summary, but societies reasonably treat a small chance of catastrophe differently from a certainty of small losses with the same expectation; communicators should present both the expectation and the distribution, not hide the tail inside an average.

Comparisons help if they are honest. Expressing a dose, an emission, or a failure rate against a familiar background — natural background radiation, a year of driving, a lightning strike — gives scale. The comparison must match in kind and time frame, and it must not be used to dismiss: "smaller than background" is information, not proof of safety, because risks add and because involuntary risks are judged differently from chosen ones. Stating who bears the risk and who receives the benefit is part of the number's meaning.

Forecasts add calibration: a forecaster who says "70 percent chance of rain" on many days should be rained on about 70 percent of those days. Calibration can be checked, plotted, and improved, and publishing the track record is the strongest trust-building move available to any forecasting institution. A single forecast being wrong proves nothing; a miscalibrated record proves a great deal.

> **Misconception:** Uncertainty means ignorance, so admitting it weakens a scientific claim. In reality a quantified uncertainty is a stronger claim than a bare number, because it states how the number was obtained and how far it might be wrong. The bare number hides its weakness; the interval exposes and bounds it. Publics generally reward this honesty when it is explained plainly, and punish its absence when a confident prediction fails. The communicator's task is to present uncertainty as a measurement result, not as an apology.

## Worked examples

**Example 1 — Relative versus absolute.** A headline says an exposure "raises risk by 50 percent". The underlying rates are 2 in 1,000 without exposure and 3 in 1,000 with it. The absolute increase is 1 in 1,000, or 0.1 percentage point; the relative increase is (3 − 2)/2 = 50 percent. Among 100,000 exposed people, the expected excess is 100 cases. All three framings are true; only the natural frequencies let a reader judge personal significance.

**Example 2 — Combining uncertainties.** A resistor network's power is P = V²/R with V measured to 1 percent and R to 2 percent, independently. The relative uncertainty from V doubles because V is squared: 2 percent. Combining in quadrature with R's 2 percent gives √(2² + 2²) percent ≈ 2.8 percent. If P = 50 W, the report is 50 ± 1.4 W at one standard deviation. Adding errors linearly would give 4 percent and overstate the uncertainty; ignoring the square would understate it.

**Example 3 — Calibration check.** A forecast service issued "80 percent chance of rain" on 200 days and rain fell on 140 of them. The observed frequency is 140/200 = 70 percent, ten percentage points below the stated probability. The standard error of the observed frequency is √(0.7 × 0.3/200) ≈ 0.032, about 3.2 percentage points, so the shortfall is roughly three standard errors: evidence of overconfidence, not mere bad luck. The repair is to recalibrate the probabilities downward or improve the model, and to publish the check.

## Exercises

1. A risk falls from 4 percent to 3 percent under an intervention. Give the absolute reduction, the relative reduction, and the number needed to treat.
2. A test has 95 percent sensitivity, a 5 percent false-positive rate, and the condition's prevalence is 1 percent. In 10,000 people, how many true and false positives occur, and what fraction of positives are true?
3. A length is measured as 2.50 ± 0.05 m and a time as 4.00 ± 0.04 s. Compute the speed and its relative and absolute uncertainty, combining in quadrature.
4. An event has annual probability 1 in 50,000. Estimate its probability over 80 years, assuming independence, and express it as "1 in N".
5. A forecaster says 30 percent on 400 days and the event occurs on 150. Compute the observed frequency, its standard error, and whether the forecaster looks calibrated.
6. A quantity is reported as 3.14159 ± 0.02. Rewrite it correctly and explain the error in the original.

### Solutions

1. Absolute reduction 1 percentage point; relative reduction (4 − 3)/4 = 25 percent; number needed to treat 1/0.01 = 100.
2. Of 10,000 people, 100 have the condition and 95 test positive. Of 9,900 without it, 5 percent, or 495, test positive falsely. Total positives 590, of which 95 are true: about 16 percent. Prevalence dominates the interpretation.
3. Speed v = 2.50/4.00 = 0.625 m/s. Relative uncertainties: length 0.05/2.50 = 2.0 percent, time 0.04/4.00 = 1.0 percent. Combined √(2.0² + 1.0²) ≈ 2.24 percent, so the absolute uncertainty is 0.625 × 0.0224 ≈ 0.014 m/s. Report 0.625 ± 0.014 m/s.
4. Over 80 years the probability is approximately 80/50,000 = 0.0016, more precisely 1 − (1 − 1/50,000)⁸⁰ ≈ 0.0016. That is about 1 in 625 over a lifetime — a very different impression from the annual figure, which is why the time frame must be stated.
5. Observed frequency 150/400 = 37.5 percent. Standard error √(0.375 × 0.625/400) ≈ 0.024, about 2.4 percentage points. The stated 30 percent is about three standard errors below the observed frequency, suggesting underconfidence: the event happens more often than forecast.
6. The uncertainty 0.02 affects the second decimal place, so the value should be 3.14 ± 0.02. The original prints five decimal places, claiming precision a thousand times finer than the stated uncertainty supports.

## Essay prompts

1. A public agency must announce a small increase in a health risk. Draft the announcement twice — once using only relative risk, once using natural frequencies with base rates — and analyse how each version could mislead or inform, and what ethical duties govern the choice.
2. "Scientists should wait until they are certain before speaking." Discuss using uncertainty quantification and calibration: what would be lost, and what gained, if that rule were adopted for weather, medicine, and climate?
