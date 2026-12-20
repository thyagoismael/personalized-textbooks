# Topic 1 — Random and Systematic Errors

No measurement returns the true value of a quantity. It returns a number produced by an instrument, a procedure, and a physical system that all fluctuate and have imperfections. Data analysis begins by asking not "what is the value?" but "what range of values is consistent with what I observed, and how was that range produced?" The word *error* here does not mean a blunder — reading the wrong scale is a mistake to find and remove. It means the quantified uncertainty that remains even when everything is done correctly.

Every result therefore has two parts: a central value and an uncertainty. Writing 12.4 ± 0.1 cm can be tested, combined with other measurements, and used to decide whether results agree; writing 12.4 cm cannot. This topic separates the two great families of uncertainty, random and systematic, because they behave differently and are reduced by different means.

## Accuracy, precision, and the target analogy

Imagine repeated shots at a target. A tight cluster far from the centre is precise but not accurate; a wide scatter around the centre is accurate on average but imprecise. Precision is reproducibility; accuracy is closeness to the true value. A measurement can be extremely precise and badly wrong: a clock gaining exactly one minute per day, averaged all day, gives a very stable, very wrong answer.

Random errors limit precision. Systematic errors limit accuracy. A complete uncertainty budget accounts for both, and a result that quotes only the scatter of repeated readings while ignoring a known calibration offset is not conservative; it is simply incomplete.

## Random errors

A **random error** varies unpredictably from one repetition to the next, in both sign and size. Timing a pendulum with a stopwatch, your reaction time sometimes adds a few hundredths of a second and sometimes subtracts them. Reading a fluctuating voltage, the last digit dances. Counting radioactive decays in equal intervals, the count itself fluctuates because decay is a random process. In each case repeating the measurement gives a spread of values, and that spread is information: it tells you how much a single reading can be trusted.

Random errors average down. If each of N independent measurements has the same random uncertainty σ, the uncertainty of their mean is σ/√N. Four times as many measurements halve the random uncertainty of the mean; a hundred times as many reduce it tenfold. This square-root law, derived properly in Topic 2, is the engine of all precision measurement, and also its frustration: each further factor of two costs four times the data.

Random errors arise from many small, uncontrolled influences: thermal noise, vibration, air currents, display quantisation, and statistical processes such as counting. With no single influence dominating, their combined distribution is often close to the Gaussian distribution of Topic 2.

## Systematic errors

A **systematic error** shifts every measurement in the same direction, or by an amount that depends in a reproducible way on the quantity being measured. A ruler whose end is worn by 1 mm makes every length 1 mm too large. A voltmeter calibrated 2 percent high reads 2 percent high on every range. A thermometer placed in sunlight reads warm all afternoon. Repeating the measurement does not reveal the shift, because every repetition inherits it. Averaging a thousand readings from a miscalibrated instrument gives the wrong answer with impressive precision.

Systematic errors come in recognisable kinds. *Zero errors* add a constant offset: the balance reading 0.3 g empty. *Scale errors* multiply by a wrong factor: the stretched tape measure. *Environmental errors* depend on conditions: thermal expansion, stray magnetic fields. *Method errors* are built into the procedure, such as neglecting the mass of a string. *Personal errors* are consistent observer habits, such as always reading a meniscus from above.

Because repetition does not expose systematics, they are hunted otherwise: calibrating against a known standard, measuring a known quantity and checking the apparatus returns it, swapping components, changing the method entirely. Physics history contains cases where a systematic masqueraded as a discovery for years, precisely because random errors were small and the result looked convincing.

## Estimating each kind

Random uncertainty is estimated from the data: repeat, compute the spread, use Topic 2. Systematic uncertainty comes from knowledge of the apparatus: calibration specifications, component tolerances, neglected corrections, calibration checks. An instrument specified accurate to ±(0.5 percent of reading + 2 digits) is stating its systematic limit. A correction not applied — air buoyancy, about 0.1 percent for typical densities — belongs in the budget at full size if uncorrected, or at the uncertainty of the correction if applied.

When both kinds are present and independent, they are combined in quadrature, the rule proved in Topic 3:

$$ σ_total = √(σ_random² + σ_systematic²) $$

Quadrature combination means the larger term dominates. If σ_random = 0.03 and σ_systematic = 0.04, the total is 0.05, not 0.07. It also means that reducing the smaller term below about a third of the larger buys almost nothing. Knowing which term dominates tells you where effort pays: more repetitions for random error, better calibration for systematic error.

State the two separately, for example 9.81 ± 0.01 (random) ± 0.03 (systematic) m/s². Readers combining your result with others then know which parts are shared. Shared systematics are crucial: two measurements with the same miscalibrated instrument do not confirm each other, however well they agree.

## Resolution and reading error

Every instrument has finite resolution. A digital display showing hundredths of a volt rounds readings to the nearest 0.01 V. Rounding is a random-like error, uniform between −half a digit and +half a digit, with standard deviation equal to the digit size divided by √12 ≈ 3.46: for a 0.01 V digit, 0.0029 V. Do not quote more digits than instrument and uncertainty justify; a calculator's extra digits are not precision.

> **Misconception:** Repeating a measurement many times and averaging removes error. Averaging reduces only the random part, and only as 1/√N. Systematic error is untouched: the mean converges to the wrong value with ever smaller random scatter, which can make a biased result look deceptively trustworthy. A second misconception is that a small quoted uncertainty means a good measurement. An uncertainty is a claim, not a decoration; if it omits a systematic effect larger than itself, the measurement is worse than one with a larger, honest uncertainty, because the honest one can be used correctly in further calculations.

## Worked examples

**Example 1 — Separating the two errors.** A pendulum of length L = 1.000 ± 0.001 m has period T = 2.006 ± 0.002 s, where the period uncertainty is the random scatter of repeated timings and the length uncertainty comes from the ruler calibration. From g = 4π²L/T², the central value is g = 4π² × 1.000 / 2.006² = 9.811 m/s². The relative random uncertainty from timing is 2 × 0.002/2.006 = 0.00199, about 0.20 percent, contributing 0.020 m/s². The relative systematic uncertainty from length is 0.001/1.000 = 0.10 percent, contributing 0.010 m/s². Combined in quadrature, σ_total = √(0.020² + 0.010²) = 0.022 m/s². Timing dominates, so better timing, not a better ruler, is where effort pays. Timing ten periods at once would cut the timing error roughly tenfold.

**Example 2 — A zero error.** A balance reads 0.3 g empty, and a sample then reads 52.7 g. The corrected mass is 52.4 g. If the zero reading itself is uncertain by ±0.1 g, every mass from this balance carries a shared systematic uncertainty of 0.1 g, however repeatable the readings. Weighing the sample ten times and averaging reduces reading scatter but leaves the 0.1 g zero uncertainty fully intact. Checking the zero before and after, and subtracting it, converts a potentially large bias into a small residual uncertainty.

**Example 3 — Resolution limit.** A voltmeter displays to 0.01 V and the reading is perfectly steady at 3.42 V. The true voltage lies between 3.415 V and 3.425 V if rounding is the only error. Treating the rounding as uniform over a width of 0.01 V gives a standard deviation of 0.01/√12 = 0.0029 V. Reporting 3.420 ± 0.003 V is honest; reporting 3.4200 V implies a precision the instrument never provided. If the manufacturer's accuracy specification is ±0.5 percent, the systematic uncertainty is 0.017 V and dwarfs the resolution term, so the honest report is closer to 3.42 ± 0.02 V.

## Exercises

1. Classify each as mainly random or mainly systematic: (a) stopwatch reaction time; (b) a tape measure stretched by 0.5 percent; (c) thermal noise in an amplifier; (d) a thermometer in direct sunlight; (e) counting fluctuations in a decay experiment; (f) neglecting the resistance of connecting leads.
2. A measurement has σ_random = 0.06 and σ_systematic = 0.08 in the same units. Compute the total uncertainty. If repetitions quadruple, what is the new total? If instead the systematic is halved, what is the total? Which improvement pays more?
3. An instrument has resolution 0.1 units and no other error. What standard deviation does rounding contribute? How many digits should a single reading carry?
4. Two groups measure the same quantity with the same instrument and agree to 0.1 percent, but the instrument is later found to read 2 percent high. Were the groups' results accurate? Precise? What does their agreement actually establish?
5. A current meter is specified accurate to ±(1 percent of reading + 0.02 A). It reads 3.50 A. Estimate the systematic uncertainty and write the result properly.
6. You can either take 100 readings with an instrument having a 1 percent scale error, or 4 readings after recalibrating it to 0.1 percent. Random error per reading is 2 percent. Compare the total uncertainty of the mean in each plan.

### Solutions

1. Random: (a), (c), (e). Systematic: (b) scale error, (d) environmental, (f) method error.
2. Total = √(0.06² + 0.08²) = 0.10. Quadrupling repetitions halves σ_random to 0.03: total = √(0.03² + 0.08²) = 0.085. Halving the systematic to 0.04: total = √(0.06² + 0.04²) = 0.072. Reducing the larger term pays more, as quadrature predicts.
3. σ = 0.1/√12 = 0.029 units. A reading should be quoted to the 0.1 place, for example 7.3 ± 0.03, not with invented hundredths.
4. Precise but not accurate. Agreement establishes reproducibility of the procedure, not closeness to truth, because both groups shared the same systematic error.
5. Systematic ≈ 0.01 × 3.50 + 0.02 = 0.055 A. Report 3.50 ± 0.06 A (systematic), rounding the uncertainty to one significant figure and the value to match.
6. Plan A: random uncertainty of mean = 2 percent/√100 = 0.2 percent; total = √(0.2² + 1²) ≈ 1.02 percent. Plan B: random = 2 percent/√4 = 1 percent; total = √(1² + 0.1²) ≈ 1.005 percent. The plans are nearly equal; recalibration with modest repetition matches brute-force repetition, and further repetition in Plan B would quickly win.

## Essay prompts

1. "A measurement without an uncertainty is not a measurement but an anecdote." Discuss, using the accuracy–precision distinction and at least one case where a precise but systematically wrong result misled its makers. What checks would have caught it?
2. Explain why random and systematic errors demand opposite strategies — repetition versus calibration and method changes — and why confusing them leads to wasted effort. Illustrate with an experiment of your design, with a numerical uncertainty budget.
