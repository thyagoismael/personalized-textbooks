# Topic 3 — Noise and the Limits of Measurement

Every measurement competes with noise: random fluctuations that obscure the signal and set the smallest detectable change. Noise is not a defect of careless apparatus alone. Thermal agitation, the discrete arrival of charge carriers and photons, and the flickering of materials impose floors that good design approaches but never crosses. Understanding noise turns vague disappointment — the trace will not sit still — into arithmetic: how large is each contribution, in what bandwidth, and what trade of time, power, or temperature reduces it?

## Signal-to-noise ratio and bandwidth

The **signal-to-noise ratio**, SNR, compares signal power or amplitude with noise in a stated bandwidth. In decibels, using amplitudes, SNR is 20 log10(signal/noise). A signal ten times the noise amplitude has SNR 20 dB; one hundred times, 40 dB. Noise quoted without bandwidth is meaningless, because most noise sources deliver power across a range of frequencies. White noise has equal power per hertz, so total noise amplitude grows as the square root of bandwidth. Halving bandwidth reduces white noise by a factor of √2, about 1.41. Averaging N independent readings does the same: noise falls as 1/√N while a steady signal survives unchanged. Both are purchases of precision with time.

$$ SNR(dB) = 20 log10(signal amplitude / noise amplitude) $$

The square-root law is unforgiving. Improving SNR by a factor of ten by averaging requires one hundred times as many readings. Before committing an afternoon to averaging, check whether the noise is actually independent between readings. Slow drift, often called 1/f noise because its power rises toward low frequencies, does not average away; longer averaging can make it worse. The standard escapes are modulation — moving the signal to a frequency where noise is lower, as in a lock-in amplifier — and differential or chopped measurement, which converts slow drift into a removable offset.

## Thermal noise

A resistor at temperature T generates fluctuating voltage from thermal motion of charge carriers: **Johnson–Nyquist noise**. Its mean-square voltage in bandwidth Δf is

$$ Vn² = 4 kB T R Δf $$

where kB is the Boltzmann constant, 1.38 × 10⁻²³ J per kelvin. At room temperature, about 300 K, a 10 kΩ resistor in 10 kHz bandwidth gives Vn = √(4 × 1.38 × 10⁻²³ × 300 × 10000 × 10000) ≈ √(1.66 × 10⁻¹²) ≈ 1.3 μV. A 50 Ω resistor in the same bandwidth gives about 0.091 μV. High source resistance is therefore intrinsically noisy, and cooling helps only as the square root of absolute temperature: cooling from 300 K to 75 K merely halves thermal noise voltage. This is one reason cryogenic amplifiers, Topic 7, are reserved for measurements that truly need them.

Thermal noise also explains why the first amplifier stage dominates a chain. Noise added later, divided by the gain of earlier stages when referred to the input, contributes little if early gain is substantial. The design rule follows: put a low-noise amplifier close to the sensor, before cable losses and later stages can degrade the signal, and give it enough gain that subsequent noise is negligible, without saturating on interference.

## Shot noise and counting statistics

Where current consists of discrete carriers arriving randomly, **shot noise** appears. For average current I in bandwidth Δf, the mean-square noise current is

$$ In² = 2 e I Δf $$

with e the elementary charge, 1.602 × 10⁻¹⁹ C. A photodiode current of 1.0 μA in 1.0 MHz bandwidth has In = √(2 × 1.602 × 10⁻¹⁹ × 1.0 × 10⁻⁶ × 1.0 × 10⁶) ≈ √(3.2 × 10⁻¹⁹) ≈ 5.7 × 10⁻¹⁰ A, or 0.57 nA, which is 0.057 percent of the signal current. The same Poisson statistics govern photon counting: N counted events carry fluctuation √N, so relative uncertainty is 1/√N. Counting 10,000 photons gives 1 percent statistics; 1,000,000 gives 0.1 percent. No detector improvement beats this floor for a given number of detected quanta; only collecting more signal, for longer or with larger area or efficiency, helps.

## Interference is not noise

Much of what pollutes traces is not fundamental noise but **interference**: power-line hum and harmonics, switching power supplies, radio transmitters, digital clocks, ground loops, and vibration coupling into cables. Interference differs from noise in being structured and often removable at the source. Its spectrum shows lines rather than a smooth floor. The diagnostic habit is to look at the spectrum, not only the time trace: a peak at the line frequency indicts grounding or shielding; a comb of harmonics indicts a switching supply; broadband elevation suggests genuine noise or radio pickup. Turning equipment off one item at a time, moving cables, and shorting the amplifier input to see what remains are unglamorous tests that locate most problems. A shorted-input trace establishes the amplifier's own noise floor; anything above it enters through the sensor, cables, or environment.

Quantisation noise from digitisation, treated in Topic 5, adds a further floor, and amplifier voltage and current noise add their own. Independent noise contributions combine in quadrature: total mean-square is the sum of individual mean-squares. Two equal uncorrelated noises give √2 times either one, not twice. This quadrature rule has a practical corollary: reducing the largest contribution matters; polishing a contribution already three times smaller than the dominant one changes the total by only about 5 percent.

## Detection limits and averaging strategy

A detection limit is usually defined by a chosen SNR, often signal equal to three times the noise for a claim of detection, with stricter criteria for quantitative measurement. Stating a limit therefore requires stating bandwidth or averaging time, the noise measure used, and the criterion. A sensor advertised as detecting picograms in a one-hertz bandwidth will detect far less impressively in a kilohertz. Conversely, a measurement may legitimately trade time for sensitivity when the phenomenon is steady or repeatable: synchronous averaging of a periodic signal, lock-in detection at a known frequency, and photon counting over long integrations all exploit prior knowledge of where the signal lives in frequency or time to reject noise elsewhere. The art is matching the detection bandwidth to the signal's actual extent — no wider, which admits noise, and no narrower, which distorts or misses the signal.

A related discipline is quoting noise spectral density and integrating it honestly over the actual measurement bandwidth, including the equivalent noise bandwidth of filters, which exceeds the nominal cutoff bandwidth by a factor depending on filter shape. For a single-pole resistor-capacitor low-pass filter, equivalent noise bandwidth is π/2 times the cutoff frequency, about 1.57 times larger. Ignoring this factor understates noise by about 25 percent in voltage. Precision noise work also states whether figures are root-mean-square or peak-to-peak; for Gaussian noise, peak-to-peak excursions over a typical record span roughly six times the root-mean-square value. Mixing the two conventions manufactures apparent discrepancies, or apparent agreement, out of pure bookkeeping.

> **Misconception:** Noise can always be averaged away, and a quieter trace is always a better measurement. Drift and 1/f noise defeat naive averaging; over-filtering distorts fast signals and can manufacture smooth, plausible, wrong curves. A trace with no visible noise at a sensitivity where thermal noise should be visible is not excellent — it is over-filtered, disconnected, or mis-scaled. Expected noise is a sanity check on the whole chain.

## Worked examples

**Example 1 — Thermal noise budget.** A 100 kΩ source at 300 K is measured in 1.0 kHz bandwidth. Vn = √(4 × 1.38 × 10⁻²³ × 300 × 100000 × 1000) = √(1.66 × 10⁻¹²) ≈ 1.3 μV. If the signal is 13 μV, SNR is a factor of ten in amplitude, 20 dB. Reducing bandwidth to 10 Hz lowers noise by √100 = 10, to 0.13 μV, if the signal is slow enough to allow it.

**Example 2 — Averaging.** Single readings scatter with standard deviation 2.0 mV around a steady signal. Averaging 100 independent readings reduces the standard error to 2.0/√100 = 0.20 mV. Reaching 0.020 mV needs 10,000 readings, one hundred times longer, and succeeds only if drift over that period stays well below 0.020 mV.

**Example 3 — Photon counting.** A detector counts 40,000 photons in one second. The statistical fluctuation is √40000 = 200 counts, 0.50 percent. To measure a 0.10 percent change at roughly one standard deviation requires about 1,000,000 counts, twenty-five seconds at the same rate, assuming the source itself is stable to better than 0.10 percent over that time.

## Exercises

1. A signal of 5.0 mV sits in noise of 50 μV in the measurement bandwidth. Find the amplitude SNR as a ratio and in decibels.
2. Compute thermal noise voltage of a 1.0 kΩ resistor at 300 K in 100 kHz bandwidth.
3. A resistor is cooled from 300 K to 4.2 K, the temperature of liquid helium. By what factor does its thermal noise voltage fall, other things equal?
4. A current of 10 nA is measured in 10 kHz bandwidth. Estimate shot noise current and its size relative to the signal.
5. Two independent noise sources contribute 3.0 μV and 4.0 μV. What is the total? If the smaller is eliminated entirely, by what percentage does the total fall?
6. How many independent readings must be averaged to reduce noise by a factor of 20, and what assumption does the calculation make?

### Solutions

1. Ratio = 5.0 mV/50 μV = 100. SNR = 20 log10(100) = 40 dB.
2. Vn = √(4 × 1.38 × 10⁻²³ × 300 × 1000 × 100000) = √(1.66 × 10⁻¹²) ≈ 1.3 μV.
3. Noise scales as √T: factor √(300/4.2) = √71.4 ≈ 8.5. Cooling to helium temperature buys less than one order of magnitude in voltage noise.
4. In = √(2 × 1.602 × 10⁻¹⁹ × 1.0 × 10⁻⁸ × 1.0 × 10⁴) = √(3.2 × 10⁻²³) ≈ 5.7 × 10⁻¹² A, or 5.7 pA. Relative to 10 nA this is 0.057 percent.
5. Total = √(3.0² + 4.0²) = 5.0 μV. Eliminating the 3.0 μV source leaves 4.0 μV, a fall of 20 percent. Attack the largest term first.
6. Noise falls as 1/√N, so N = 20² = 400 readings. The assumption is independence: no drift or correlated interference between readings.

## Essay prompts

1. Thermal noise, shot noise, 1/f noise, and interference each demand different remedies. Compare their origins, spectra, and scaling with bandwidth, resistance, current, and time, and describe a diagnostic procedure for an unknown noisy trace.
2. "We averaged for an hour, so the result must be accurate." Criticise this claim, distinguishing random noise, drift, and systematic error, and state what evidence would make long averaging trustworthy.
