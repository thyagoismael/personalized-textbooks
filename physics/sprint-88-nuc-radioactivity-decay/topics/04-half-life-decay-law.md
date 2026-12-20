# Topic 4 — Half-Life and the Decay Law

Radioactive decay is the cleanest random process in physics. Each unstable nucleus has a fixed probability of decaying in the next second, independent of how long it has already survived, of its neighbours, and of temperature, pressure, or chemical state. From that single assumption follows an exact statistical law governing large populations: the number of surviving nuclei falls exponentially with time. Half-life, decay constant, mean life, and activity are four faces of this one law, and fluency in converting among them is the basic arithmetic of everything that follows — dating, chains, medicine, and dose.

## From constant probability to exponential decay

Let λ, the decay constant, be the probability per unit time that a given nucleus decays. For a population of N nuclei, the expected number decaying in a short interval dt is λN dt, so the population changes by dN = −λN dt:

$$ dN/dt = −λN $$

The solution is the decay law:

$$ N(t) = N₀ exp(−λt) $$

where N₀ is the initial number. The same law governs the surviving fraction, the mass of the nuclide, and, for a single nuclide with no production, its activity. Note what the law does not say: it does not predict when any individual nucleus decays. With N large, the expected behaviour is sharp; with N small, fluctuations dominate and the exponential describes only averages over many identical samples.

The memoryless character deserves emphasis. A nucleus that has survived a billion years has exactly the same probability of decaying in the next hour as a freshly created one. Nuclei do not age, weaken, or become overdue. This is the same property as a fair coin: a run of heads does not make tails due. All the apparent order of radioactivity — the smooth exponential — emerges from memoryless randomness plus large numbers.

## Half-life and mean life

The half-life, written T½, is the time for half the nuclei to decay. Setting N = N₀/2 in the decay law gives exp(−λT½) = 1/2, hence:

$$ λ = ln 2 / T½ ≈ 0.693 / T½ $$

After n half-lives, the surviving fraction is (1/2)ⁿ: one half, one quarter, one eighth, about 3 percent after five half-lives, about 0.1 percent after ten. To fall to 1 percent takes log₂(100) ≈ 6.64 half-lives; to 0.1 percent, about 9.97 half-lives. These benchmarks recur constantly: after ten half-lives a source is, for most practical purposes, gone — though "gone" means reduced a thousandfold, which may still matter for a very strong source.

The mean life τ is the average survival time of a nucleus, and equals 1/λ:

$$ τ = 1/λ = T½ / ln 2 ≈ 1.443 × T½ $$

The mean exceeds the half-life because the exponential has a long tail: a few nuclei survive many half-lives and pull the average up. After one mean life, the surviving fraction is exp(−1) ≈ 36.8 percent. Half-life is the customary quoted quantity; mean life is often handier in formulas, especially decay chains.

Half-lives span an extraordinary range. Some excited states live picoseconds; technetium-99m lives 6 hours; iodine-131 about 8 days; caesium-137 about 30 years; carbon-14 about 5,730 years; uranium-238 about 4.47 billion years, comparable to the age of the Earth. No chemical or physical treatment available in a laboratory changes these numbers appreciably, because decay is governed by nuclear and weak-interaction physics at MeV energies, insulated from eV-scale chemistry. Tiny exceptions exist where decay involves orbital electrons — electron capture rates shift slightly with chemical environment or extreme ionization — but for ordinary purposes half-life is a constant of nature for each nuclide.

## Activity: decays per second

What a detector registers, and what determines dose rate, is not how many nuclei remain but how fast they decay. The activity A is the decay rate:

$$ A = λN $$

measured in becquerels, where 1 Bq is one decay per second. The older unit, the curie, is 3.7 × 10¹⁰ Bq, originally tied to the activity of one gram of radium-226. Activity follows the same exponential: A(t) = A₀ exp(−λt). Combining the formulas, a sample's activity is fixed by its mass, molar mass, and half-life: N is the number of atoms, λ comes from the half-life. Short half-life means high activity per gram; long half-life means low activity per gram. One gram of caesium-137 (half-life 30 years) has activity about 3.2 × 10¹² Bq. One gram of uranium-238 has activity only about 1.2 × 10⁴ Bq. One gram of radium-226, half-life 1,600 years, sits near 3.7 × 10¹⁰ Bq, the historical curie. A microgram of iodine-131, half-life 8 days, already gives about 4.6 × 10⁹ Bq. Mass alone says almost nothing about radioactivity; half-life is the multiplier that matters.

This also explains why the most dangerous period for a given number of atoms is when the half-life is comparable to human timescales. Very short-lived nuclides decay away before they can accumulate or be encountered; very long-lived ones decay so rarely that their activity is negligible. Nuclides with half-lives of years to decades, such as caesium-137 and strontium-90, combine persistence with substantial activity.

## Counting statistics

Detectors count individual decays, and counts obey Poisson statistics: if the expected count in an interval is M, the standard deviation is √M. Counting 10,000 events gives about 1 percent statistical precision; counting 100 gives 10 percent. Every measurement of activity, half-life, or age in later topics carries this irreducible noise, reducible only by counting longer or detecting a larger fraction of decays. The same statistics govern the dice-and-coins analogies in the practical project: exponential decay of a population is what memoryless individual randomness looks like from outside.

When a detector sees only a fraction ε of decays — because of geometry, absorption, and intrinsic efficiency — the count rate is εA plus background. Inferring activity from counts requires knowing ε and subtracting background, and both steps carry uncertainty. A Geiger counter clicking faster near a source is measuring count rate, not activity or dose directly; converting clicks to dose needs calibration for the radiation type and energy.

## Production balanced against decay

If nuclei are produced at a constant rate R while decaying, the population obeys dN/dt = R − λN and approaches an equilibrium N = R/λ, where production balances decay and activity equals R. Cosmic rays produce carbon-14 in the atmosphere at a roughly steady rate, maintaining the inventory that dating relies on. Reactors and accelerators exploit the same balance: irradiate a target and activity grows toward saturation, with the approach governed by the same half-life; after a few half-lives of irradiation, longer exposure adds little. When production stops, pure exponential decay resumes. This production-decay balance is the simplest decay chain, and Topic 5 generalizes it.

> **Misconception:** After two half-lives everything has decayed, because half plus half makes a whole. Each half-life halves what remains: after two, one quarter survives; after ten, about one thousandth. The decay never quite reaches zero in the exponential model, though eventually the last nucleus decays at some random moment. A companion error is that an old nucleus is more likely to decay soon because it is "due". Decay is memoryless; survival confers no increased risk, which is precisely why the population law is a clean exponential.

## Worked examples

**Example 1 — Iodine-131 decay.** A medical sample of iodine-131 has activity 400 MBq at calibration, half-life 8.02 days. After 16 days, about two half-lives, activity is near 100 MBq. After 24 days, about 50 MBq. Precisely, after 10 days the fraction is exp(−0.693 × 10/8.02) = exp(−0.864) ≈ 0.42, so about 170 MBq remains. Scheduling therapy around decay is routine arithmetic of this kind.

**Example 2 — Activity from mass.** One gram of caesium-137 contains N = 6.022 × 10²³/137 ≈ 4.40 × 10²¹ atoms. The decay constant is λ = 0.693/(30.1 years) with 30.1 years ≈ 9.50 × 10⁸ s, so λ ≈ 7.30 × 10⁻¹⁰ per second. Activity A = λN ≈ 3.2 × 10¹² Bq, about 87 curies. A gram is a very large source; environmental contamination is measured in far smaller activities spread over large areas.

**Example 3 — How long until negligible.** A source has half-life 6.0 hours and initial activity 10 GBq. To fall below 10 MBq is a factor of 1000, about ten half-lives, roughly 60 hours. To fall to 1 percent takes 6.64 half-lives, about 40 hours. Both estimates come from counting halvings, no calculator needed beyond log₂.

## Exercises

1. A nuclide has half-life 12.3 years (tritium). What fraction remains after 49 years? What is its mean life? What fraction remains after one mean life?
2. A sample's activity falls from 800 Bq to 100 Bq in 9.0 hours. Find the half-life and decay constant in per hour.
3. Estimate the activity of 1.0 microgram of technetium-99m, half-life 6.01 hours, molar mass about 99 g/mol. Compare with the activity of 1.0 gram of uranium-238, about 1.2 × 10⁴ Bq.
4. A detector records 2,500 counts in 100 s from a source, with background 100 counts in 100 s. Estimate the net count rate and its statistical uncertainty.
5. A target is irradiated producing nuclei at rate R = 1.0 × 10⁹ per second; the product half-life is 2.0 hours. What activity is reached at saturation, and roughly what activity after 2.0 hours of irradiation starting from none?
6. Explain, using memorylessness, why the decay law is exponential rather than linear, and what a linear law would wrongly imply about old nuclei.

### Solutions

1. 49 years is about four half-lives, so about 1/16 ≈ 6.3 percent remains. Mean life τ ≈ 1.443 × 12.3 ≈ 17.7 years. After one mean life, exp(−1) ≈ 36.8 percent remains.
2. 800 to 100 is a factor of 8, three half-lives, so T½ = 3.0 hours. λ = 0.693/3.0 ≈ 0.231 per hour.
3. N = 10⁻⁶/99 × 6.022 × 10²³ ≈ 6.1 × 10¹⁵ atoms. λ = 0.693/(6.01 × 3600 s) ≈ 3.20 × 10⁻⁵ per second. A = λN ≈ 1.9 × 10¹¹ Bq, roughly ten million times the gram of uranium-238. Short half-life wins over small mass.
4. Net counts 2,400 in 100 s, rate 24 per second. Uncertainty on total counts √2500 = 50; background contributes √100 = 10; combined about √(50² + 10²) ≈ 51 counts, so net rate 24.0 ± 0.5 per second, about 2 percent.
5. At saturation activity equals production rate, 1.0 × 10⁹ Bq. Growth follows A = R(1 − exp(−λt)); after one half-life, half of saturation, about 5.0 × 10⁸ Bq.
6. A constant probability per unit time removes a constant fraction of what remains, giving exponential decay. A linear law, removing a constant number per unit time, would require each surviving nucleus to become steadily more likely to decay as the population thins — aging — which nuclei do not do.

## Essay prompts

1. "Half-life is a property of a population, not of a nucleus." Discuss: what is fixed for the individual nucleus, what the exponential law predicts, where fluctuations matter, and why memorylessness is the key assumption.
2. Activity depends on both mass and half-life. Explain why a gram of one nuclide can be almost harmless and a microgram of another a major source, and how this shapes which nuclides dominate environmental and medical concern.
