# Topic 6 — Measurement, Uncertainty, and Data Management

Data are the project's memory. If they are recorded carelessly — units dropped, conditions unlabelled, raw values overwritten by corrected ones — no later brilliance can reconstruct what happened. This topic covers the quantitative core of measurement: describing scatter, propagating uncertainties through calculations, distinguishing random from systematic error, and managing data so that every number in the final report can be traced back to a raw observation.

## Describing a set of measurements

Repeated measurements of the same quantity are summarised by a mean and a standard deviation. For values x_1 to x_n, the sample standard deviation

$$ s = √( Σ(x_i − x_mean)²/(n − 1) ) $$

measures the scatter of single measurements. The denominator n − 1, rather than n, corrects for the fact that the mean itself was estimated from the same data. The standard error of the mean, s/√n, measures how precisely the mean is known and is usually the uncertainty that belongs beside a reported average. Confusing s with s/√n is a classic error: the first describes the instrument and procedure, the second describes the estimate.

Consider five period measurements in seconds: 2.01, 2.03, 1.99, 2.02, 2.00. The mean is 10.05/5 = 2.01 s. Deviations are 0.00, +0.02, −0.02, +0.01, −0.01; squared and summed they give 0.0010 s². The sample variance is 0.0010/4 = 0.00025 s², so s = 0.016 s. The standard error is 0.016/√5 ≈ 0.007 s. The result is reported as T = 2.010 ± 0.007 s, where the uncertainty is the standard error. Reporting T = 2.010000 s because a calculator produced it would be a false claim about knowledge.

The median and range complement the mean when data may contain outliers or skew. A single wild value drags the mean but barely moves the median, so comparing the two is a quick contamination check. Outliers are investigated, not silently deleted: a value far from the rest may signal a recording error, a transient disturbance, or genuine physics. The protocol's pre-stated failure criteria from Topic 5 decide exclusion; statistical unusualness alone is a reason to look, not automatically to discard, and any exclusion must be reported with its effect on the result.

## Random and systematic uncertainty

Random uncertainty scatters repeated measurements and shrinks with averaging as 1/√n. Systematic uncertainty shifts all measurements in the same direction — a miscalibrated balance, a length measured to the wrong point, a timer running fast — and averaging does nothing to it. The distinction decides the remedy: more repetitions for random error, calibration and method changes for systematic error. A result can be extremely precise and badly inaccurate, with tiny scatter around a wrong value; precision is visible in the data, accuracy is not, which is why calibration records matter.

Systematic uncertainties are estimated by bounding: how large could the effect plausibly be? A ruler's zero error, a sensor's stated accuracy, a temperature drift during the session each contribute a bound. Independent uncertainty contributions combine in quadrature — square, sum, square-root — because independent errors partially cancel rather than always adding in the worst direction:

$$ σ_total = √(σ_1² + σ_2² + σ_3²) $$

Contributions of 0.03, 0.04, and 0.00 units combine to √(0.0009 + 0.0016) = √0.0025 = 0.05 units, notably less than the worst-case sum 0.07. Quadrature also reveals dominance: a contribution ten times smaller than the largest adds almost nothing, since √(1² + 0.1²) ≈ 1.005. Effort should go to the dominant term; polishing the smallest is decoration.

## Propagating uncertainty through calculations

Derived quantities inherit uncertainty from their inputs. For sums and differences, absolute uncertainties combine in quadrature. For products and quotients, relative uncertainties combine in quadrature. For a power, the relative uncertainty multiplies by the exponent: if x has 1 percent uncertainty, x² has about 2 percent and √x has about 0.5 percent.

Density illustrates the quotient rule. A block has mass m = 240.0 ± 0.5 g and volume V = 80.0 ± 1.0 cm³. Density ρ = 240.0/80.0 = 3.00 g/cm³. Relative uncertainties are 0.5/240.0 ≈ 0.21 percent and 1.0/80.0 = 1.25 percent. Combined: √(0.21² + 1.25²) ≈ 1.27 percent, so σ_ρ ≈ 0.038 g/cm³ and ρ = 3.00 ± 0.04 g/cm³. Volume dominates; a better balance would barely improve the result, while a better volume measurement would. Propagation arithmetic thus feeds back into design: it identifies where improvement pays.

Significant figures are the typographic shadow of uncertainty. A value should be reported to the decimal place of its uncertainty: 3.00 ± 0.04, not 3.0000 ± 0.04 and not 3 ± 0.04. Uncertainties themselves are usually quoted to one or two significant figures. Intermediate calculations should carry extra digits to avoid rounding error, with rounding applied once at reporting. Units accompany every number, in tables as column headings and in text beside values; a number without a unit is an unfinished measurement.

## Data management: raw, processed, and traceable

Sound data management rests on three rules. First, raw data are immutable: the original record — notebook page, sensor file, photograph of a display — is never edited. Corrections and calculations happen in copies or in analysis scripts, so any derived number can be regenerated and audited. Second, every record carries its metadata: date, conditions, instrument, settings, operator, and flags for anomalies, recorded at the time rather than reconstructed from memory. Third, files are named and organised so that a stranger could navigate them: consistent names encoding date, condition, and replicate, a plain-text log explaining the structure, and backups in at least two places.

Spreadsheets and scripts both serve, with different risks. Spreadsheets make inspection easy but hide formulas inside cells and invite accidental overwriting; scripts make the analysis reproducible and reviewable but require care with versions. Either way, the analysis should be repeatable from raw data by following recorded steps. If a result in the report cannot be regenerated, it is not yet a result; it is a memory.

Plotting early and often is part of data management, not a final cosmetic step. A dated logbook entry for each session, noting setup changes, calibration checks, and anything unusual, ties the files to the physical circumstances that produced them and often explains an outlier weeks later. A plot after each block of runs exposes drift, saturation, mislabelled conditions, and apparatus faults while correction is still possible. The final report's figures then descend from plots that were already scrutinised, rather than being drawn for the first time under deadline.

> **Misconception:** Uncertainty is an admission of failure, to be minimised in the report. The opposite holds: a result without uncertainty is uninterpretable, because no comparison — with theory, with prior work, between conditions — can be judged. A second error is believing that averaging fixes all error; it fixes only the random part, and a precise average of biased measurements is precisely wrong. A third is editing raw data to remove awkward values. Exclusions may be justified by pre-stated criteria, but the raw record, flags included, must survive intact for audit.

## Worked examples

**Example 1 — Mean, scatter, and standard error.** Five length measurements in metres: 0.502, 0.498, 0.501, 0.499, 0.500. The mean is 2.500/5 = 0.500 m. Deviations: +0.002, −0.002, +0.001, −0.001, 0.000; squared sum = (4 + 4 + 1 + 1 + 0) × 10⁻⁶ = 1.0 × 10⁻⁵ m². Sample variance = 1.0 × 10⁻⁵/4 = 2.5 × 10⁻⁶ m², s ≈ 0.0016 m. Standard error = 0.0016/√5 ≈ 0.0007 m. Report L = 0.5000 ± 0.0007 m.

**Example 2 — Combining uncertainty contributions.** A period estimate carries timing uncertainty 0.008 s, length-related uncertainty 0.006 s, and amplitude-correction uncertainty 0.002 s, all independent. Total = √(0.008² + 0.006² + 0.002²) = √(64 + 36 + 4) × 10⁻³ = √104 × 10⁻³ ≈ 0.010 s. Timing dominates; halving the amplitude term would change the total from 0.0102 s to about 0.0100 s, a negligible gain.

**Example 3 — Propagation through a power.** Pendulum length L = 1.000 ± 0.004 m, a relative uncertainty of 0.4 percent. Period scales as √L, so its relative uncertainty from length alone is half: 0.2 percent. For T ≈ 2.006 s that is about 0.004 s. Conversely, g derived from g = 4π²L/T² inherits twice the relative uncertainty of T: a 0.3 percent period uncertainty becomes 0.6 percent in g before length uncertainty is even added.

## Exercises

1. Measurements: 4.2, 4.4, 4.3, 4.5, 4.1 units. Compute the mean, sample standard deviation, and standard error.
2. Independent uncertainties 0.06, 0.08, and 0.00 units combine to what total? Compare with the worst-case sum.
3. Speed v = d/t with d = 12.00 ± 0.02 m and t = 3.00 ± 0.03 s. Compute v and its uncertainty.
4. A quantity x has 2 percent uncertainty. What are the relative uncertainties of x³ and of 1/x?
5. A balance is miscalibrated by +1 percent. One hundred mass measurements are averaged. What happens to random and systematic uncertainty?
6. State three metadata items that should accompany every data file, and why raw data must never be edited.

### Solutions

1. Mean = 21.5/5 = 4.3. Deviations: −0.1, +0.1, 0.0, +0.2, −0.2; squared sum = 0.01 + 0.01 + 0 + 0.04 + 0.04 = 0.10. Variance = 0.10/4 = 0.025, s ≈ 0.158. Standard error = 0.158/√5 ≈ 0.071. Report 4.30 ± 0.07 units.
2. Total = √(0.0036 + 0.0064) = √0.0100 = 0.10 units. The worst-case sum is 0.14 units; quadrature is smaller because independent errors rarely peak together in the same direction.
3. v = 12.00/3.00 = 4.00 m/s. Relative uncertainties: 0.02/12.00 ≈ 0.17 percent and 0.03/3.00 = 1.00 percent. Combined ≈ √(0.17² + 1.00²) ≈ 1.01 percent, so σ_v ≈ 0.04 m/s. v = 4.00 ± 0.04 m/s, dominated by timing.
4. x³ has about 3 × 2 = 6 percent relative uncertainty. 1/x has the same 2 percent relative uncertainty, with opposite sign of error.
5. Random uncertainty of the mean falls by √100 = 10. The +1 percent systematic bias is unchanged: the average is a very precise estimate of a value 1 percent too high.
6. Examples: date and time, condition settings, instrument identity and calibration state, operator, anomaly flags. Raw data are the audit trail; editing them destroys the ability to check corrections, exclusions, and calculations, and makes every derived result unverifiable.

## Essay prompts

1. "Precision is visible in the data; accuracy is not." Explain, and describe how a project establishes accuracy rather than assuming it.
2. Discuss the ethics and the practical mechanics of excluding data points: pre-stated criteria, flagging, sensitivity checks, and reporting.
