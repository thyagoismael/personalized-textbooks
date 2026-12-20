# Topic 5 — Temperature and Energy Fluctuations

Watch a tiny thermometer — a nanoparticle, a single molecule in a trap — and its energy will not sit still. It jumps as collisions trade energy with the surroundings. A litre of water, by contrast, holds its temperature so steady that we forget fluctuations exist. Both are the same physics at different N. This topic measures the jitter and shows why macroscopic thermodynamics looks exact.

In the canonical ensemble the energy E is a random variable with probabilities P_i from Topic 3. Its **variance** is the mean squared deviation from the average:

$$(ΔE)^2\ average = <E^2> - <E>^2$$

and the **standard deviation** σ_E is the square root of the variance: the typical size of a fluctuation. Angle brackets mean ensemble average. The central result, which the next sprint derives from Z, is:

$$< (ΔE)^2 > = k_B T^2 C_V$$

where C_V is the heat capacity at constant volume of the system. Read it as: systems that soak up heat easily (large C_V) also fluctuate more in energy at fixed T. The same responsiveness appears in both. This is a first example of a **fluctuation–response relation**: how a system responds to a push is tied to how it jitters on its own. Such relations run through modern physics, from resistor noise to light scattering.

## Relative fluctuations scale as 1/sqrt(N)

For a macroscopic system, C_V is proportional to N (extensive), so σ_E is proportional to sqrt(N), while <E> is proportional to N. The relative fluctuation therefore scales as:

$$σ_E/<E> \propto 1/sqrt(N)$$

Put numbers in. For an ideal gas, C_V = (3/2) N k_B and <E> = (3/2) N k_B T, giving σ_E/<E> = sqrt(2/(3N)). For N = 100 molecules: 0.082, an 8% jitter — large. N = 10⁶: 8.2 × 10⁻⁴, under a tenth of a percent. N = 10²³: about 2.6 × 10⁻¹². That is why a gas cylinder has a definite temperature for all practical purposes, and why a 100-molecule cluster does not. Thermodynamics is the large-N limit of statistics, and 1/sqrt(N) is the price of smallness.

The same scaling governs temperature fluctuations if you try to define an instantaneous temperature for a small isolated chunk: σ_T/T is of order 1/sqrt(N), with a prefactor depending on heat capacity. For a mole, utterly negligible; for a protein-sized system in water, noticeable and sometimes functionally important.

## Worked example: fluctuations of a two-level system

One two-level system, ε = k_B T. From Topic 4, P_excited = 0.269, <E> = 0.269 ε, <E²> = ε² × 0.269. Variance = ε²(0.269 − 0.269²) = ε² × 0.197. So σ_E = 0.444 ε, larger than the mean 0.269 ε. Check against the fluctuation formula: C_V for one system is k_B × 0.197 (Topic 4, C/R = 0.197 per mole, so per system C = 0.197 k_B). Then k_B T² C_V = 0.197 k_B² T² = 0.197 ε² since ε = k_B T. Matches. A single two-level system is all fluctuation; only averaging over many systems or long times tames it.

## Noise is fluctuations with a meter attached

A resistor at temperature T produces a fluctuating voltage even with no current driven through it: **Johnson–Nyquist noise**. Its mean-square voltage in bandwidth Δf is <V²> = 4 k_B T R Δf. Numbers: R = 10 kΩ, T = 300 K, Δf = 10 kHz gives <V²> = 4 × 1.381 × 10⁻²³ × 300 × 10⁴ × 10⁴ = 1.66 × 10⁻¹² V², so V_rms ≈ 1.3 μV. That sets a floor on how small a signal an amplifier can detect, and it is why sensitive electronics are cooled. The noise is not a defect of the resistor; it is the Boltzmann distribution of its electrons' energies, made audible. Cooling helps only as sqrt(T): from 300 K to 3 K buys a factor of 10 in voltage noise, at large refrigeration cost. Trade-offs like that are engineering in one line.

Brownian motion is the mechanical twin: a pollen grain jittering in water because molecular collisions do not cancel exactly at small scales. Einstein's 1905 analysis of that jitter measured Avogadro's number. Fluctuations, properly read, are a measurement tool, not merely a nuisance.

## When fluctuations win: rare events

Gaussian intuition says a fluctuation of many σ is essentially impossible. For energy exchange with a reservoir, the Boltzmann factor gives the exact tail: a fluctuation costing extra energy ΔE is suppressed by exp(−ΔE/(k_B T)), not by a Gaussian in ΔE. Small systems therefore show occasional large excursions far more often than naive statistics suggests. Nucleation of a droplet, a protein crossing a folding barrier, a bit flipping in a memory cell — all are rare thermal fluctuations whose rates are set by Boltzmann factors (Topic 8). Design against them by counting k_B T in the barrier, not by hoping.

> **Misconception:** "Temperature fluctuations violate the second law, because heat sometimes flows from cold to hot." At microscopic scales and short times, yes, energy sometimes flows the "wrong" way; that is what a fluctuation is. The second law is a statement about averages and overwhelming probability for macroscopic systems, not a ban on every microscopic event. A single molecule does not know about entropy; 10²³ of them enforce it statistically.

> **Misconception:** "A bigger system fluctuates more, so its temperature is less well defined." Absolute σ_E grows as sqrt(N), but relative σ_E/<E> falls as 1/sqrt(N). Definitions care about the relative size. Bigger is steadier, fractionally.

## Averaging time and the price of precision

Fluctuations also set how long you must measure. A single instantaneous reading of a fluctuating quantity has uncertainty σ. Averaging M independent readings reduces the uncertainty of the mean to σ/sqrt(M). Halving the error costs four times the measurement time; gaining a factor of ten costs a hundred times. This square-root tax governs everything from weighing nanoparticles to averaging spectra in astronomy, and it is why precision instruments are slow or expensive or both. It also explains a common disappointment: the first minute of averaging improves a noisy measurement dramatically, and the next hour barely helps. Nothing is broken; the 1/sqrt(M) law is collecting its fee. When you design a measurement — or judge a claim based on one — ask how many independent samples stand behind the number and what σ was before averaging. A result quoted without those is a number without a price tag.

## Exercises

### Calculation

1. Ideal gas, N = 10⁴ molecules. Find σ_E/<E>. Repeat for N = 10¹².
2. A system has C_V = 25 J/K at T = 300 K. Find σ_E using <(ΔE)²> = k_B T² C_V. Compare with a typical thermal energy scale C_V T.
3. One two-level system with ε = 2 k_B T: find <E>, σ_E, and σ_E/<E>.
4. Johnson noise: R = 1.0 kΩ, T = 300 K, Δf = 1.0 MHz. Find V_rms. How much does cooling to 75 K reduce it?
5. How large must N be for an ideal gas to have σ_E/<E> below 10⁻⁶?
6. A nanoparticle has C_V = 10⁴ k_B. Estimate σ_T/T using σ_T/T ≈ 1/sqrt(C_V/k_B). (This follows from the fluctuation formula with ΔE ≈ C_V ΔT.)
7. A fluctuation requires ΔE = 15 k_B T from the reservoir. By what factor is it suppressed relative to ΔE = 0? If attempts occur 10¹² times per second, roughly how often does it happen?
8. Two-level systems, N = 10⁶ independent, ε = k_B T. Using Topic 4 values per system, find total <E> and σ_E in units of ε, and the relative fluctuation.

### Essay

1. Explain why thermodynamics appears exact for macroscopic systems even though its microscopic foundation is probabilistic. Use the 1/sqrt(N) scaling with a concrete N.
2. A colleague says Johnson noise can be engineered away with a better resistor material at the same temperature. Refute or qualify, using <V²> = 4 k_B T R Δf and the fluctuation–response idea.
3. Explain how a fluctuation can move energy from cold to hot without breaking the second law, and why you will never see it happen for a cup of coffee.

## Solutions

1. σ_E/<E> = sqrt(2/(3N)). N = 10⁴: sqrt(6.67 × 10⁻⁵) = 0.00816, about 0.8%. N = 10¹²: 8.2 × 10⁻⁷.
2. <(ΔE)²> = 1.381 × 10⁻²³ × 90,000 × 25 = 3.11 × 10⁻¹⁷ J², σ_E = 5.6 × 10⁻⁹ J. C_V T = 7500 J. Relative fluctuation about 7 × 10⁻¹³: invisible.
3. P_excited = 1/(exp(2)+1) = 0.119. <E> = 0.119 ε. Variance = ε²(0.119 − 0.0142) = 0.105 ε², σ_E = 0.324 ε. σ_E/<E> = 2.7. One system fluctuates more than its mean.
4. <V²> = 4 × 1.381 × 10⁻²³ × 300 × 1000 × 10⁶ = 1.66 × 10⁻¹¹ V², V_rms = 4.1 μV. Cooling to 75 K quarters T, so V_rms halves to about 2.0 μV: sqrt(T) scaling.
5. sqrt(2/(3N)) < 10⁻⁶ gives 2/(3N) < 10⁻¹², N > 6.7 × 10¹¹ molecules. Still far below a mole.
6. σ_T/T ≈ 1/sqrt(10⁴) = 0.01, a 1% temperature jitter: about 3 K at 300 K. Small systems have genuinely fuzzy temperature.
7. Suppression exp(−15) = 3.1 × 10⁻⁷. Rate ≈ 10¹² × 3.1 × 10⁻⁷ = 3.1 × 10⁵ per second. A 15 k_B T barrier is crossed constantly at molecular attempt rates; remember this in Topic 8.
8. Per system <E> = 0.269 ε, variance 0.197 ε². Total <E> = 2.69 × 10⁵ ε. Variances add for independent systems: total variance = 10⁶ × 0.197 ε², σ_E = 444 ε. Relative: 444/269,000 = 0.00165, about 0.17%. Averaging works.

## Summary

Canonical energy fluctuations obey <(ΔE)²> = k_B T² C_V. Absolute fluctuations grow as sqrt(N); relative ones fall as 1/sqrt(N), which is why macroscopic temperature and energy look sharp. Johnson noise and Brownian motion are fluctuations made measurable, and rare-event tails follow the Boltzmann factor.

What you can now do: estimate relative fluctuations for a given N, use the fluctuation–heat-capacity relation, compute Johnson noise, and judge when a system is too small for sharp thermodynamics.

Forward: Topic 6 revisits equipartition as the classical, high-temperature limit; stat-partition-functions derives the fluctuation formula from Z.
