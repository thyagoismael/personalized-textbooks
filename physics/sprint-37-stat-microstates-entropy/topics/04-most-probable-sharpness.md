# Topic 4 — The Most Probable Distribution and Sharpness

Toss 100 coins and you will not get exactly 50 heads every time; you will get 47, 53, 49, occasionally 60. Toss 10²³ coins and the fraction of heads will be 0.500000000000 to every digit you can measure, forever. Nothing changed in the rules between those two cases. Only N changed. This topic quantifies that transition: how wide the distribution of macrostates is, how fast the width shrinks relative to the mean, and why macroscopic physics can pretend fluctuations do not exist while still depending on them at small scales.

The distribution of n heads in N fair coins is the **binomial distribution**: P(n) = C(N, n)/2^N. Its mean is N/2. Its **standard deviation**, the typical fluctuation size, is

$$\sigma = \sqrt{N}/2$$

For N = 100, σ = 5: results within about 45 to 55 are routine, and 60 is a two-sigma event, uncommon but unremarkable. For N = 10,000, σ = 50, so the count fluctuates by about 50 around 5000 — larger in absolute terms, but the fraction fluctuates by only 50/10000 = 0.5%. The pattern is general: absolute fluctuations grow like the square root of N, relative fluctuations shrink like 1 over the square root of N. At N = 6 × 10²³, σ is about 3.9 × 10¹¹, a huge count, but the relative fluctuation is about 1.3 × 10⁻¹². A pressure gauge, a thermometer, a density measurement — all average over mole-scale N and inherit this 10⁻¹² sharpness. Macroscopic determinism is statistics with enormous N.

For large N the binomial distribution is well approximated by a **Gaussian** (bell curve) centred at the mean with width σ. The probability of a deviation x from the mean falls off as exp(−x²/(2σ²)). Deviations of a few σ are merely unlikely; deviations that are a fixed fraction of N are catastrophically unlikely, because x then grows in proportion to N while σ grows only as the square root of N, so the exponent grows in proportion to N. Concretely, for N = 100 coins, P(n = 50) = 7.96%, and the probability of 60 or more heads, or 40 or fewer, totals about 5.7%. For N = 1000, a 60–40 split is a deviation of 100 with σ = 15.8, over six sigma; Topic 3 found W(500)/W(600) = 3.3 × 10⁷. For N = 10⁶, a 60–40 split has probability of order e^(−20000), a number with no physical meaning except "never". The most probable macrostate does not win by being singled out; it wins because its neighbourhood contains essentially all the microstates, and everything outside that neighbourhood is exponentially suppressed.

This sharpness resolves an apparent paradox. The single most probable macrostate, exactly n = N/2, actually holds a shrinking share of microstates as N grows: 8.0% at N = 100, 0.8% at N = 10,000 (Topic 2, exercise 6). Yet equilibrium looks ever more definite. The resolution is that equilibrium is not the single peak macrostate but the narrow band within a few σ of it. That band's relative width, σ/(N/2) = 1/√N, shrinks to zero, while its share of microstates approaches 100%. So the system is always found in a band that is relatively narrower and probabilistically more certain as N grows. Both statements are true at once; confusing the single peak with the band is the standard error.

Sharpness also explains why the second law looks absolute while being statistical. A macroscopic entropy decrease requires a fluctuation carrying the system to a macrostate whose multiplicity is smaller by a factor exp(ΔS/k) with ΔS macroscopic, so the probability is exp(−ΔS/k) with ΔS/k of order 10²³. That is not "very unlikely" in the lottery sense; it is unlikely in the sense that the observable universe does not contain enough trials. Topic 7 develops this. Conversely, at small N fluctuations are real physics: Brownian motion, Johnson noise in resistors, and shot noise in currents are all measurable precisely because the relevant N is small enough for 1/√N to matter. Engineering lives on both sides of this line — ignoring fluctuations in a boiler, fighting them in a low-noise amplifier.

A practical estimation rule follows. Whenever a quantity is a sum or average over N roughly independent microscopic contributions, expect relative fluctuations of order 1/√N. A gas sample with 10⁶ molecules in a small volume has density fluctuations of order 0.1%, relevant to precision measurements. A sample with 10¹² molecules fluctuates at 10⁻⁶ relative, relevant to metrology. A mole fluctuates at 10⁻¹², relevant to almost nothing. Before trusting a macroscopic average, ask what N is; the answer tells you how sharp the average is.

> **Misconception:** "The law of large numbers says fluctuations disappear as N grows." Absolute fluctuations grow, as √N. What disappears is the relative fluctuation. A mole of coins fluctuates by hundreds of billions of heads — and that is utterly negligible compared with 3 × 10²³. Both halves matter: noise engineers care about absolute fluctuation in their small system; thermodynamicists care about the relative one.

> **Misconception:** "Equilibrium means the system sits in the single most probable macrostate." It wanders within a band a few σ wide around the peak. For macroscopic N the band is relatively so narrow that the distinction is invisible, which is why the misconception survives. For N = 100 spins the distinction is the whole phenomenon: the system is at exactly 50 only 8% of the time.

## Worked checks

**Check 1 — width table.** N = 100: mean 50, σ = 5, relative width 10%. N = 10,000: mean 5000, σ = 50, relative 1%. N = 10⁶: mean 500,000, σ = 500, relative 0.1%. N = 6 × 10²³: σ = 3.9 × 10¹¹, relative 1.3 × 10⁻¹². Each factor of 100 in N buys a factor of 10 in relative sharpness. That slow square-root improvement is why you need mole-scale N for macroscopic certainty, and why mole-scale N delivers it so completely.

**Check 2 — Gaussian estimate.** N = 400 coins, probability of 230 or more heads. Mean 200, σ = 10. Deviation 30 = 3σ. Gaussian tail beyond 3σ is about 0.13% on one side. So roughly 1 toss in 750 gives 230 or more heads. Compare a fixed-fraction deviation at larger N: N = 40,000, 57.5% heads means 23,000, deviation 3000, σ = 100, a 30σ event with probability around e^(−450), effectively zero. Same fraction, utterly different probability. Fraction alone means nothing without N.

**Check 3 — multiplicity ratio near the peak.** N = 100: W(50)/W(55). Using ln W from Stirling's general form, ln W(50) = 66.78 and ln W(55) is about 66.28, a difference of 0.50, so the ratio is e^0.50 = 1.65. Five steps from the peak costs less than a factor of 2. But W(50)/W(60): ln W(60) is about 64.76, difference 2.02, ratio about 7.5. And W(50)/W(90) is about 10²⁹/10¹³ = 10¹⁶. The hill is flat on top and cliffs at the sides; the Gaussian exponent −x²/(2σ²) is exactly that shape in logarithmic form.

**Check 4 — density fluctuation in a small volume.** Air at standard conditions has about 2.5 × 10²⁵ molecules per cubic metre. A cubic micrometre, (10⁻⁶ m)³ = 10⁻¹⁸ m³, contains about 2.5 × 10⁷ molecules. Relative density fluctuation: 1/√N = 1/5000 = 0.02%. A cube 10 nm on a side contains about 25 molecules; relative fluctuation about 20%. At nanometre scales "the density" and "the pressure" stop being sharp properties and become fluctuating averages. This is a real design constraint in nanofluidics and in the smallest semiconductor devices, not a philosophical point.

## Calculation exercises

1. For N = 36, 3600, and 360,000 coins, find the mean, σ, and relative fluctuation σ/mean.
2. N = 900 coins are tossed. What range of head counts covers mean ± 2σ? About what fraction of tosses fall outside it? (Gaussian: about 4.6% outside ±2σ.)
3. A sample contains N = 10⁸ molecules. Estimate the relative fluctuation in molecule number in a sub-volume containing on average half of them. Repeat for N = 10⁴.
4. Using exp(−x²/(2σ²)) as a rough probability density factor, compare the likelihood of a 4σ deviation with a 2σ deviation. How many times less likely is the 4σ event, in density terms?
5. Topic 3 found W(500)/W(600) = 3.3 × 10⁷ for N = 1000. Verify the scale with the Gaussian: deviation x = 100, σ = √1000/2 = 15.8. Compute exp(x²/(2σ²)) and compare.
6. How large must N be for the relative fluctuation 1/√N to fall below 10⁻⁶? Below 10⁻⁹? Comment on why precision metrology still fights noise.
7. A resistor's Johnson noise and a photodiode's shot noise are fluctuation effects. If a measurement averages over 100 times as many independent events, by what factor does the noise fall? What does this imply for averaging time versus precision?
8. For N = 100 coins, P(50) = 7.96% and P(60 or more, or 40 or fewer) = 5.7%. Estimate P(between 45 and 55 inclusive) roughly, given σ = 5 and the Gaussian rule that ±1σ holds about 68%. Why is the exact-50 probability so much smaller than the band probability?

## Essay prompts

1. "Macroscopic physics is deterministic, microscopic physics is random, and the two contradict each other." Resolve this using √N scaling, with one numerical example at each scale.
2. Explain the difference between the single most probable macrostate and the equilibrium band, and why the band's share of microstates grows toward 100% while the peak's share shrinks.
3. An engineer says fluctuations can always be ignored in a system containing many particles. Give two counterexamples from this topic where the relevant N is small despite the device being macroscopic, and explain what sets the relevant N.

## Solutions

1. N = 36: mean 18, σ = 3, relative 16.7%. N = 3600: mean 1800, σ = 30, relative 1.67%. N = 360,000: mean 180,000, σ = 300, relative 0.167%. Absolute σ grows tenfold each time; relative falls tenfold.
2. Mean 450, σ = 15. Range 420 to 480. About 4.6% of tosses fall outside, roughly 1 in 22. A result of 485 is unusual, not impossible, and not evidence of a biased coin by itself.
3. Relative fluctuation about 1/√N: for 10⁸, 10⁻⁴ = 0.01%. For 10⁴, 10⁻² = 1%. Small samples are intrinsically noisy; no instrument quality fixes counting statistics.
4. Density factor at 2σ: exp(−2) = 0.135. At 4σ: exp(−8) = 3.35 × 10⁻⁴. Ratio 0.135/3.35 × 10⁻⁴ = 403. A 4σ deviation is about 400 times less likely per unit interval than a 2σ one. Gaussian tails punish deviations quadratically in the exponent.
5. x²/(2σ²) = 10000/(2 × 250) = 20. exp(20) = 4.85 × 10⁸. Same order as the exact ratio 3.3 × 10⁷; the Gaussian estimate overshoots by a factor of about 15 because 100 is over 6σ, far in the tail where the approximation strains. Order-of-magnitude agreement is what the estimate is for.
6. 1/√N below 10⁻⁶ needs N above 10¹². Below 10⁻⁹ needs N above 10¹⁸. Metrology fights noise because the relevant N is often the number of events in the measurement time or bandwidth, not the number of atoms in the apparatus; averaging longer raises effective N only as the square root.
7. Noise falls by √100 = 10. Precision improves only as the square root of averaging time: ten times better precision costs one hundred times longer. This square-root tax governs every averaging measurement, from astronomy to analytical chemistry.
8. The band 45–55 is mean ±1σ, holding about 68% of probability. Exactly 50 is one macrostate among the eleven in the band, holding 7.96%. Equilibrium certainty is a property of the band, not the peak. At larger N the band holds the same 68% within ±σ while the peak's share falls like 1/√N.

## Summary

The binomial distribution has mean N/2 and standard deviation √N/2: absolute fluctuations grow as √N, relative fluctuations shrink as 1/√N, reaching about 10⁻¹² at mole scale. Equilibrium is a narrow band a few σ wide holding nearly all microstates, not the single peak macrostate, whose share shrinks as N grows. Fixed-fraction deviations are suppressed as exp(−const × N) and become physically impossible at macroscopic N, while small-N fluctuations remain measurable physics. You can now estimate fluctuation sizes, judge whether an average is sharp, and explain macroscopic determinism statistically. Forward: Topic 5 defines entropy as k ln W, turning these multiplicity ratios into the thermodynamic quantity you already know.
