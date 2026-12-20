# Topic 2 — The Boltzmann Factor

A neon sign, a hot filament, and the thin air over a mountain all ask the same question: given two states separated by an energy difference, how are particles divided between them at temperature T? Topic 1 derived the weight. This topic names it, learns to handle degeneracy, and builds the ratio habit you will use for the rest of the sprint.

The **Boltzmann factor** for a microstate of energy E at temperature T is:

$$f(E) = exp(-E/(k_B T))$$

It is a *relative* probability weight, not a probability. It can be close to 1, tiny, but never negative and never above 1 if E is measured from the lowest state. To get probabilities you divide by the sum of weights over all microstates. That sum is the partition function, the subject of the next sprint (stat-partition-functions); here we mostly work with ratios, where the sum cancels.

## Ratios are the working tool

For two microstates with energies E_1 and E_2:

$$P_2/P_1 = exp(-(E_2 - E_1)/(k_B T))$$

Only the *difference* matters. Shift the zero of energy and every weight multiplies by the same constant; ratios and probabilities are unchanged. This is why you may set the ground state to E = 0 for convenience. It is also a warning: quoting an absolute Boltzmann factor without saying where zero is, is meaningless.

The exponent is dimensionless, as it must be: E in joules, k_B T in joules. Per mole, replace E by molar energy and k_B by R: the factor is exp(−ΔE_molar/(RT)). Mixing the two — molar energy with k_B, or per-particle energy with R — is the most common arithmetic error in this whole subject. Decide first: per particle or per mole? Then pick the constant.

A useful table at any temperature, with x = ΔE/(k_B T):

| x | exp(−x) |
|---|---|
| 0.1 | 0.905 |
| 0.5 | 0.607 |
| 1 | 0.368 |
| 2 | 0.135 |
| 3 | 0.0498 |
| 5 | 0.00674 |
| 10 | 4.54 × 10⁻⁵ |
| 20 | 2.06 × 10⁻⁹ |
| 40 | 4.25 × 10⁻¹⁸ |

Read the table as a cliff, not a slope. Each extra k_B T of energy difference multiplies the population by another 0.368. Ten k_B T is not "ten times rarer"; it is about twenty-two thousand times rarer. Exponential thinking is the skill: differences in the exponent become orders of magnitude in the result.

## Degeneracy: when a level has many microstates

A **level** or macrostate may contain g microstates of the same energy; g is its **degeneracy**. Each microstate gets the Boltzmann weight, so the level as a whole gets g times as much:

$$P(level) \propto g\ exp(-E/(k_B T))$$

$$P_2/P_1 = (g_2/g_1)\ exp(-(E_2 - E_1)/(k_B T))$$

Degeneracy is entropy in miniature: g = exp(S/k_B) for that level. A higher level with many more microstates can beat a lower level with few. Example: g_2/g_1 = 3 and ΔE = 2 k_B T gives ratio 3 × 0.135 = 0.406, not 0.135. If g_2/g_1 = 100 and ΔE = 3 k_B T, the ratio is 100 × 0.0498 = 4.98: the excited level is *more* populated despite costing energy. This competition — energy penalty versus multiplicity reward — is the microscopic version of ΔG = ΔH − TΔS from the second-law sprint. Free energy is exactly this tug of war, written macroscopically.

Temperature tips the balance. At low T the exponential crushes everything and the ground level wins. At high T, ΔE/(k_B T) shrinks toward zero, the exponential approaches 1, and populations approach the degeneracy ratio g_2/g_1. "High temperature" always means high *compared with ΔE/k_B*, never an absolute number.

## Worked example

An atom has a ground level (g_1 = 1, E_1 = 0) and an excited level (g_2 = 3, E_2 = 0.10 eV). Find the excited fraction at 300 K and at 3000 K.

Solution: at 300 K, k_B T = 0.0259 eV, x = 0.10/0.0259 = 3.86, ratio = 3 exp(−3.86) = 3 × 0.0210 = 0.0630. Excited fraction = 0.0630/(1 + 0.0630) = 0.059, about 6%. At 3000 K, k_B T = 0.259 eV, x = 0.386, ratio = 3 exp(−0.386) = 3 × 0.680 = 2.04. Excited fraction = 2.04/3.04 = 0.67, about 67%.

Check: at infinite T the fraction would approach g_2/(g_1 + g_2) = 3/4 = 75%. The 3000 K value, 67%, is below that ceiling and above the 300 K value, as it must be. Also note the fraction is ratio/(1 + ratio), not the ratio itself; confusing the two is a standard error when the ratio is not small.

## Reading energies off populations

The formula runs backwards, which is how spectroscopists measure temperatures of stars and plasmas. Measure a population ratio, know ΔE and the degeneracies, solve for T:

$$T = -(E_2 - E_1) / (k_B\ ln[(P_2/g_2)/(P_1/g_1)])$$

Because T sits inside a logarithm's reciprocal, modest ratio errors give modest T errors — the method is robust, which is why it is used on objects nobody can touch with a thermometer.

> **Misconception:** "The Boltzmann factor is the probability." It is a weight. Probabilities need normalisation: divide by the sum over all microstates. With only two states the excited probability is ratio/(1 + ratio); reporting the ratio 2.04 as a "204% probability" is the tell-tale sign of this error.

> **Misconception:** "Higher energy states are always less populated." Per microstate, yes. Per level, no: degeneracy can outweigh the exponential, as the g-ratio 100 example shows. Always ask whether a quoted population is per microstate or per level.

## A habit worth building: exponent first

Before touching a calculator, estimate the exponent x = ΔE/(k_B T) and say the order of magnitude out loud. If x is near 1, populations are comparable and details like degeneracy matter. If x is near 5, you are at the percent level. If x is above 15, the upper state is decoration unless degeneracy or sheer numbers rescue it — and sheer numbers sometimes do: a mole of systems with individual probability 10⁻¹⁸ still contains about 10⁵ excited systems. Probability per system and expected count in a macroscopic sample are different questions, and confusing them causes errors in both directions. The exponent-first habit also protects against unit slips: if your exponent comes out as 10²³ or 10⁻²³, you have mixed per-particle and per-mole quantities, and no amount of careful button-pressing downstream will save the answer. Sanity lives in the exponent.

## Exercises

### Calculation

1. Two microstates differ by 0.020 eV. Find P_2/P_1 at 300 K and at 600 K.
2. A level has g_2 = 5, ΔE = 4 k_B T, ground g_1 = 1. Find the population ratio and the excited fraction.
3. At what ΔE/(k_B T) does a non-degenerate excited level hold 1% of the population (two levels only)?
4. A molar energy difference is 10 kJ/mol. Find the Boltzmann factor at 300 K using RT, and confirm the same exponent using per-particle energies.
5. Measured ratio P_2/P_1 = 0.20 with g_2 = g_1 and ΔE = 0.050 eV. Find T.
6. Ground g_1 = 2, excited g_2 = 6, ΔE = 0.030 eV, T = 300 K. Find the ratio and excited fraction.
7. How many k_B T of energy difference reduce a population ratio to 10⁻⁶? To 10⁻¹²?
8. A state lies 1.0 eV above ground. Find its relative population at 300 K and at 5800 K (roughly the Sun's surface, k_B T ≈ 0.50 eV).

### Essay

1. Explain why only energy *differences* matter, and what goes wrong if someone reports an absolute Boltzmann factor as a physical probability.
2. "At high temperature all states are equally likely." Correct this statement precisely, using degeneracy. When is it a good approximation?
3. A colleague mixes molar energy with k_B and gets an exponent 10²³ times too large. Explain how a units check catches this before any calculator work.

## Solutions

1. At 300 K, x = 0.020/0.0259 = 0.773, ratio = exp(−0.773) = 0.462. At 600 K, k_B T doubles, x = 0.386, ratio = 0.680.
2. Ratio = 5 exp(−4) = 5 × 0.0183 = 0.0916. Fraction = 0.0916/1.0916 = 0.0839, about 8.4%.
3. Fraction 0.01 means ratio = 0.01/0.99 = 0.0101, so x = −ln(0.0101) = 4.60. About 4.6 k_B T.
4. RT = 2.494 kJ/mol, exponent = 10/2.494 = 4.01, factor = exp(−4.01) = 0.0181. Per particle: 10,000 J/mol divided by 6.022 × 10²³ = 1.66 × 10⁻²⁰ J; k_B T = 4.14 × 10⁻²¹ J; ratio = 4.01. Same exponent, as required.
5. ln(0.20) = −1.609, so k_B T = 0.050/1.609 = 0.0311 eV, T = 0.0311/(8.617 × 10⁻⁵) ≈ 361 K.
6. Ratio = (6/2) exp(−0.030/0.0259) = 3 exp(−1.16) = 3 × 0.314 = 0.941. Fraction = 0.941/1.941 = 0.485, about 49%.
7. x = ln(10⁶) = 13.8 for 10⁻⁶; x = ln(10¹²) = 27.6 for 10⁻¹². Each factor of 10 costs ln 10 ≈ 2.303 k_B T.
8. At 300 K, x = 1.0/0.0259 = 38.6, ratio ≈ 1.7 × 10⁻¹⁷: effectively zero. At 5800 K, x = 1.0/0.50 = 2.0, ratio = 0.135: common. Same atom, different reservoir.

## Summary

The Boltzmann factor exp(−E/(k_B T)) weights microstates; ratios depend only on energy differences; levels carry an extra degeneracy factor g. The exponent ΔE/(k_B T) is the one number to compute first: near 0 means comparable populations, near 5 means under 1%, near 14 means one in a million. Per mole, use RT in place of k_B T.

What you can now do: compute population ratios and fractions with degeneracy, invert a measured ratio to get temperature, and estimate orders of magnitude from the exponent alone.

Forward: Topic 3 packages all weights into the canonical ensemble; stat-partition-functions builds the normalisation sum into a full theory.
