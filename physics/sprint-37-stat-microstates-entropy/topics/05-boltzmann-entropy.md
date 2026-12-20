# Topic 5 — Boltzmann Entropy: S = k ln W

In the thermodynamics sprint, entropy was defined by dS = dQ_rev/T, a definition that computes changes but never says what entropy is. Boltzmann's answer, carved on his tombstone in Vienna, is that entropy counts arrangements:

$$S = k \ln W$$

where W is the multiplicity of the macrostate and k is Boltzmann's constant, k = 1.380649 × 10⁻²³ J/K. This topic shows why the logarithm and the constant are forced, checks the formula against known thermodynamic results, and fixes the scale of entropy numbers so you can estimate them without a table.

Why a logarithm? Because multiplicity multiplies when systems combine, while entropy must add. Put two independent systems together: every microstate of the first can pair with every microstate of the second, so W_total = W₁ × W₂. Thermodynamics requires S_total = S₁ + S₂ for independent parts. The logarithm is the function that turns multiplication into addition: ln(W₁W₂) = ln W₁ + ln W₂. Any entropy defined as a function of W alone, additive over independent systems, must be proportional to ln W. That is not a modelling choice; it is forced by additivity.

Why the constant k? To make the statistical entropy agree in size and units with the thermodynamic entropy defined through heat and temperature. W is a pure number, ln W is a pure number, and S must carry units J/K. Boltzmann's constant is the conversion factor between counting units and thermal units. It is related to the gas constant by k = R/N_A, with N_A = 6.022 × 10²³ per mole, so Nk for one mole equals R = 8.314 J/(mol·K). Whenever a result contains Nk with N a mole-scale number, expect a few joules per kelvin. That is the natural size of molar entropy changes, matching the earlier sprint: melting ice gave 1223 J/K per kilogram, about 22 J/(mol·K), and isothermal doubling of a mole of gas gave R ln 2 = 5.76 J/K.

Now verify the formula against a known result: free expansion. One mole of ideal gas expands into double the volume, insulated, doing no work. Thermodynamics said ΔS = R ln 2 = 5.76 J/K, computed along an invented reversible path. Counting says: each molecule's accessible volume doubles, so the number of positional microstates multiplies by 2 per molecule, hence by 2^N overall. Then ΔS = k ln(2^N) = Nk ln 2 = R ln 2 for one mole. Exact agreement, with no invented path. The statistical definition does not merely mimic the thermodynamic one; it explains where the number comes from. The gas has more entropy after expansion because each molecule has twice as many places to be.

Scale checks build intuition. For 100 coins at balance, ln W = 66.78, so S = 66.78k = 9.22 × 10⁻²² J/K. Utterly negligible macroscopically, as it must be for 100 particles. For N = 10²³ two-state spins at balance, ln W is about N ln 2 = 6.93 × 10²², so S is about 0.957 J/K. For a full mole, Nk ln 2 = R ln 2 = 5.76 J/K. Entropy is extensive: it scales with system size, because ln W scales with N. Double the system at the same density and temperature and S doubles. Any proposed entropy formula that fails extensivity for ordinary matter is wrong, a test that will matter in Topic 8's mixing discussion.

Absolute entropy also becomes meaningful. A perfect crystal at 0 K, all oscillators in their ground state, has W = 1, so S = k ln 1 = 0. That is the third law, now explained rather than postulated: no alternative arrangements, no entropy. Real materials can retain residual entropy if disorder freezes in — ice has a known residual entropy from hydrogen positions, about 3.4 J/(mol·K) — which counting predicts correctly. Classical thermodynamics had to set the zero of entropy by convention; statistical mechanics fixes it by counting, provided the counting is quantum-mechanically correct, including the division by N! for identical particles.

Entropy differences are what matter most, and they are ratios in disguise: ΔS = k ln(W_final/W_initial). A macroscopic ΔS of 1 J/K corresponds to a multiplicity ratio of exp(1/k) = exp(7.24 × 10²²). Numbers like that are why Topic 4's sharpness and Topic 7's irreversibility are so extreme. Conversely, an entropy change of k ln 2 = 9.57 × 10⁻²⁴ J/K is the entropy of one binary choice — one bit, in the language of Topic 8. The whole subject lives between those scales: bits at the bottom, joules per kelvin at the top, 10²³ apart.

> **Misconception:** "S = k ln W means entropy is disorder, so a messy room has high entropy." The W in the formula counts microscopic arrangements of the system's particles and energy consistent with the macrostate, not human judgements of tidiness. A messy room and a tidy room at the same temperature differ in thermodynamic entropy by an amount so small it is not worth computing; the molecules do not care where the books are. Where "disorder" language works — gas spreading, ice melting — it works because molecular arrangements genuinely multiply. Use the formula, not the slogan.

> **Misconception:** "Entropy can be negative if W is less than 1." W is a count of microstates; it is a positive integer, minimum 1. So S = k ln W is never negative for a correctly counted system. Negative entropy changes are common; negative absolute entropy is a sign of wrong counting, usually a missing N! or a classical approximation used outside its range.

## Worked checks

**Check 1 — spin system entropy.** N = 100 spins, n = 50: ln W = 66.78, S = 9.22 × 10⁻²² J/K. At n = 100, W = 1, S = 0. At n = 60, ln W is about 64.76, S = 8.94 × 10⁻²² J/K. The entropy difference between balance and 60–40 is only about 3% of the total, yet Topic 3 showed the probability ratio is about 7.5. Small fractional entropy differences still mean large probability ratios, because probability goes as exp(S/k) and k is tiny.

**Check 2 — free expansion, general ratio.** One mole of ideal gas expands from V to 3V. Counting: multiplicity multiplies by 3^N, ΔS = Nk ln 3 = R ln 3 = 9.13 J/K. Thermodynamics: ΔS = nR ln(V₂/V₁) = R ln 3. Same. For expansion to 10V: R ln 10 = 19.1 J/K. The logarithm of the volume ratio, times R per mole, is the whole story.

**Check 3 — Einstein solid entropy.** N = 10 oscillators, q = 10: W = 92,378, ln W = 11.43, S = 11.43k = 1.58 × 10⁻²² J/K. At q = 20: W = C(29, 20) = 10,015,005, ln W = 16.12, S = 2.23 × 10⁻²² J/K. Doubling the energy raised S by about 41%, not 100%. Entropy grows slower than energy; the slope dS/dU falls as U rises. That falling slope is 1/T falling, meaning T rising, as Topic 6 formalises.

**Check 4 — additivity.** Two independent systems, W₁ = 10²⁰ and W₂ = 10³⁰. Combined W = 10⁵⁰. S₁ = k × 20 ln 10 = 46.05k, S₂ = 69.08k, sum 115.13k. Directly: S = k ln 10⁵⁰ = 50k ln 10 = 115.13k. Additive, as required. If entropy had been defined as kW or k√W, this check would fail catastrophically.

## Calculation exercises

1. Compute S for N = 10 coins at n = 5 (W = 252) and at n = 10 (W = 1). Give answers in J/K and in units of k.
2. One mole of ideal gas expands isothermally from V to 4V. Compute ΔS by counting and by nR ln(V₂/V₁). Confirm agreement.
3. A system goes from W = 10¹⁰⁰ to W = 10¹²⁰. Compute ΔS in J/K. How many moles of gas doubling their volume would produce the same ΔS?
4. Estimate the maximum entropy of N = 10²³ two-state spins, and of one mole of such spins. Compare with R ln 2.
5. An Einstein solid, N = 20, q = 20: W = C(39, 20) = 6.89 × 10¹⁰. Compute S. If q doubles to 40, W = C(59, 40) = 1.40 × 10¹⁵; compute the new S and ΔS.
6. Ice melts: ΔS = 22.0 J/(mol·K) approximately. By what factor does the multiplicity per mole increase on melting? Express as exp of a number and as a power of 10. Why is the factor not a useful number to write out?
7. A crystal at 0 K has W = 1. A second crystal has frozen-in disorder with W = 2^N for N = 6.022 × 10²³ sites, one binary choice per site. Compute its residual entropy per mole and compare with the measured ice value of about 3.4 J/(mol·K). What fraction of sites would need a binary choice to match 3.4?
8. Show that if entropy were defined as S = kW, combining two identical systems each with W = 10¹⁰ would violate additivity, and by how much. Repeat the check for S = k ln W.

## Essay prompts

1. Derive why entropy must be proportional to ln W from additivity, in your own words, and explain what fixes the constant of proportionality.
2. "Entropy measures disorder." Give one case where this slogan gives the right answer for the right reason, one where it misleads, and state the definition you would use instead in each case.
3. Classical thermodynamics defines entropy changes; statistical mechanics defines absolute entropy. Explain what extra physical input the statistical definition needs, and how the third law and residual entropy test it.

## Solutions

1. ln 252 = 5.529, S = 5.529k = 7.63 × 10⁻²³ J/K. At n = 10, S = k ln 1 = 0.
2. Counting: each molecule's volume ×4, W multiplies by 4^N, ΔS = Nk ln 4 = R ln 4 = 11.5 J/K. Thermodynamic: nR ln 4 = 11.5 J/K. Agreement exact.
3. ΔS = k ln(10²⁰) = k × 46.05 = 6.36 × 10⁻²² J/K. One mole doubling gives 5.76 J/K, so this ΔS equals about 1.1 × 10⁻²² moles doubling — a microscopic amount. Multiplicity ratios that look huge as powers of 10 can still be entropically tiny; only ratios with exponents of order 10²³ are macroscopic.
4. S_max ≈ Nk ln 2 = 10²³ × 1.381 × 10⁻²³ × 0.693 = 0.957 J/K. Per mole: R ln 2 = 5.76 J/K. The small correction −(k/2) ln(πN/2) is negligible at these N.
5. ln(6.89 × 10¹⁰) = 24.96, S = 3.45 × 10⁻²² J/K. ln(1.40 × 10¹⁵) = 34.87, S = 4.81 × 10⁻²² J/K. ΔS = 1.37 × 10⁻²² J/K = 9.92k. Doubling q raised ln W by 9.92, about 40%.
6. ΔS = k ln(W₂/W₁) gives ln ratio = 22.0/k = 1.59 × 10²⁴, ratio = exp(1.59 × 10²⁴) = 10^(6.9 × 10²³). The exponent itself has 24 digits; writing the factor out is meaningless. Entropy exists precisely to compress such ratios into usable numbers.
7. S = Nk ln 2 = R ln 2 = 5.76 J/(mol·K). Measured ice residual is about 3.4, which is 59% of 5.76. So the effective binary choices per molecule are fewer than one per site — in ice the hydrogen-bond rules constrain the arrangements, giving W = (3/2)^N and S = R ln(3/2) = 3.37 J/(mol·K), matching measurement. Counting with correct constraints predicts a measured number.
8. S = kW: each system S = 10¹⁰k, sum 2 × 10¹⁰k. Combined W = 10²⁰, S_combined = 10²⁰k, which is 5 × 10⁹ times the sum. Additivity destroyed. With S = k ln W: each S = 23.03k, sum 46.05k; combined k ln 10²⁰ = 46.05k. Exact.

## Summary

Boltzmann entropy S = k ln W is forced by additivity — W multiplies over independent systems, S must add — with k converting counting to J/K, and Nk = R per mole. It reproduces thermodynamic results such as ΔS = R ln(V₂/V₁) for expansion, gives S = 0 for a unique ground state, and scales extensively with N. Entropy differences are logarithms of multiplicity ratios; macroscopic ΔS means ratios like exp(10²³). You can now compute entropies from multiplicities, estimate their size, and reject disorder slogans in favour of counting. Forward: Topic 6 defines temperature as the slope of entropy against energy, 1/T = dS/dU, and shows heat flow equalising that slope.
