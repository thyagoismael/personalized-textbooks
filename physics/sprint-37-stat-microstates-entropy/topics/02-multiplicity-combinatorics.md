# Topic 2 — Multiplicity and Combinatorics: Counting Without Listing

A lottery with 49 numbers, choose 6, has about 14 million combinations. Nobody lists them to learn that; a formula counts them. Statistical mechanics needs the same service at far larger scale: the multiplicity of a macrostate with 10²³ particles cannot be listed, enumerated by a computer, or even written down as a decimal number with any hope of finishing. It must be computed by combinatorics, then tamed by logarithms and approximations. This topic builds the three tools you will use constantly: factorials, binomial coefficients, and Stirling's approximation.

The **factorial** N! = N × (N−1) × ... × 2 × 1 counts the orderings, or permutations, of N distinct objects. Three labelled coins in a row can be ordered 3! = 6 ways. Factorials grow violently: 10! = 3,628,800, 20! is about 2.43 × 10¹⁸, and 100! is about 9.33 × 10¹⁵⁷. By N = 10²³ the number has roughly 10²⁴ digits. Writing it out is not a plan. Taking its logarithm is, because ln(N!) for large N is a manageable number of order N ln N.

The **binomial coefficient** C(N, n), read "N choose n", counts the ways to choose which n of N labelled objects get a property, when order among the chosen does not matter:

$$C(N, n) = N! / (n! (N-n)!)$$

This is exactly the coin multiplicity: W(n heads among N coins) = C(N, n), because a microstate is fixed by choosing which coins are heads. Check with N = 4, n = 2: C(4, 2) = 24/(2 × 2) = 6, matching Topic 1. The symmetry C(N, n) = C(N, N−n) says choosing the heads is the same act as choosing the tails. The sum over all n of C(N, n) equals 2^N, because every microstate has some number of heads; this identity is a permanent sanity check on any counting argument.

A second counting pattern distributes identical items among boxes. The number of ways to place q indistinguishable energy units into N oscillators, allowing any number per oscillator, is

$$W = C(q + N - 1, q)$$

This is the "stars and bars" count: line up q stars and N−1 bars separating N boxes, then choose positions. It governs the Einstein solid, a model of a crystal as N oscillators sharing q units of vibrational energy, which Topic 6 uses to define temperature. Example: N = 3 oscillators, q = 3 units. W = C(5, 3) = 10. Listing confirms it: the distributions (3,0,0) and permutations give 3, (2,1,0) and permutations give 6, and (1,1,1) gives 1, total 10. Note the units are indistinguishable — swapping two energy units is not a new microstate — while the oscillators sit at distinct lattice sites and are distinguishable by position.

**Stirling's approximation** estimates ln(N!) for large N:

$$ln(N!) \approx N ln N - N$$

with a small correction, + (1/2) ln(2πN), when more accuracy is needed. Test it at N = 100: the approximation gives 100 × 4.605 − 100 = 360.5, while the exact ln(100!) = 363.7. The error is under 1%, and it shrinks relatively as N grows. At N = 10²³ the relative error is negligible for any thermodynamic purpose. The practical rule: never compute W directly for large N; compute ln W using Stirling, and work with ln W thereafter. Topic 5 shows that entropy is proportional to ln W, so this is not a computational trick but the physically correct quantity.

Apply Stirling to the balanced coin macrostate, N even, n = N/2. Then ln W = ln(N!) − 2 ln((N/2)!), and Stirling gives

$$ln W(N/2) \approx N ln 2 - (1/2) ln(\pi N/2)$$

For N = 100: 69.31 − 2.53 = 66.79, against the exact ln C(100, 50) = 66.78. Excellent. Two lessons hide in this formula. First, ln W grows in proportion to N — multiplicity is exponential in system size, W roughly 2^N divided by a factor of order the square root of N. Second, the maximum multiplicity is only slightly smaller, in logarithm, than the total 2^N: the single most probable macrostate already contains a fraction about 0.08 of all microstates at N = 100, and nearby macrostates contain nearly all the rest. Topic 4 quantifies "nearby".

Counting rules must match the physics of the objects. Labelled coins and spins fixed at lattice sites: binomial counting. Identical energy units among oscillators: stars and bars. Identical gas molecules: divide by N! to avoid counting permutations of identical particles as distinct, a correction whose absence produces the Gibbs paradox in mixing, met in Topic 8. Using the wrong rule is not a small error; it changes ln W by terms of order N, which changes entropy by macroscopic amounts. When you set up a counting problem, the first question is always: what, exactly, distinguishes one microstate from another in this model?

> **Misconception:** "C(N, n) counts orderings, so C(4, 2) should be 12 because choosing coin A then coin B differs from B then A." That counts ordered selections, called permutations. A microstate H T T H does not record the order in which you chose the heads. Dividing by n! in the binomial formula removes exactly that fictitious ordering. If your count depends on the order of your own choosing process, you have counted your procedure, not the system.

> **Misconception:** "Stirling's approximation is rough, so results using it are rough." At macroscopic N it is one of the most accurate approximations in physics. The relative error in ln(N!) falls like (ln N)/N. For N = 10²³, thermodynamic predictions from Stirling are exact for every practical purpose; the approximation is not the limiting factor in any real calculation.

## Worked checks

**Check 1 — binomial by hand.** C(10, 5) = 10!/(5! 5!) = (10 × 9 × 8 × 7 × 6)/(5 × 4 × 3 × 2 × 1) = 30240/120 = 252. This matches Topic 1's W(5 heads in 10 coins). Cancelling factorials before multiplying keeps numbers small; always cancel first.

**Check 2 — sum check.** N = 5: C(5,0) through C(5,5) are 1, 5, 10, 10, 5, 1. Sum = 32 = 2⁵. If a set of multiplicities does not sum to the total number of microstates, the counting is wrong somewhere. Run this check whenever N is small enough.

**Check 3 — Einstein solid.** N = 10 oscillators, q = 10 energy units: W = C(19, 10) = 92,378. With q = 5: W = C(14, 5) = 2002. With q = 15: W = C(24, 15) = 1,307,504. Multiplicity rises steeply with energy: adding energy opens many more distributions. That steepness, measured precisely, is temperature — Topic 6.

**Check 4 — Stirling at work.** Estimate ln C(1000, 500). Using ln W ≈ N ln 2 − (1/2) ln(πN/2): 693.15 − (1/2) ln(1570.8) = 693.15 − 3.68 = 689.47. So W is about e^689, roughly 10²⁹⁹. The exact integer has 300 digits. The logarithm is the only sane way to carry such numbers, and differences of logarithms are what physics uses.

## Calculation exercises

1. Compute C(6, 3), C(6, 2), and C(7, 3) by cancelling factorials. Verify C(7, 3) = C(7, 4) by computing both.
2. Eight coins: find W(4 heads), W(8), W(7), and check that the full set W(0) to W(8) sums to 256. The values are 1, 8, 28, 56, 70, 56, 28, 8, 1 — verify two of them from the formula.
3. An Einstein solid has N = 4 oscillators and q = 4 energy units. Compute W from stars and bars, and list the distribution types with their counts to verify.
4. An Einstein solid has N = 20 oscillators. Compute W for q = 0, q = 1, and q = 2. Why is W(q = 0) exactly 1, and what does that mean physically?
5. Use Stirling to estimate ln(1000!) and ln(10⁶!). Give both to three significant figures. (ln 1000 = 6.908, ln 10⁶ = 13.816.)
6. Estimate ln W for the balanced macrostate of N = 10,000 coins using ln W ≈ N ln 2 − (1/2) ln(πN/2). Compare with ln(2^10000) and find the fraction of all microstates in the single balanced macrostate.
7. Two Einstein solids, each N = 10, share a total of q = 20 units. Using Check 3 values and symmetry, compute total W for the split (10, 10) and for the split (0, 20). Find their ratio.
8. A system has ln W = 500 in one macrostate and ln W = 520 in another. By what factor do the multiplicities differ? If only these two macrostates are accessible, what is the probability of the smaller one, approximately?

## Essay prompts

1. Explain why physicists compute ln W instead of W, using the size of 100! and of W for a mole of particles. What property of logarithms makes entropy additive when systems combine?
2. "Choosing which coins are heads" and "distributing energy units among oscillators" give different formulas. Explain what physical difference between coins and energy units forces the different counting.
3. A student counts gas microstates by treating molecules as labelled and gets an entropy that doubles wrongly when two identical gases mix. Without full detail, explain which counting assumption is at fault and what division fixes it.

## Solutions

1. C(6,3) = 720/(6 × 6) = 20. C(6,2) = 720/(2 × 24) = 15. C(7,3) = 5040/(6 × 24) = 35. C(7,4) = 5040/(24 × 6) = 35. Equal, as symmetry requires.
2. W(4) = C(8,4) = 70. W(8) = 1. W(7) = 8. Sum: 1+8+28+56+70+56+28+8+1 = 256 = 2⁸. Spot check: C(8,2) = 40320/(2 × 720) = 28. Correct.
3. W = C(7, 4) = 35. Types: (4,0,0,0): 4 permutations; (3,1,0,0): 12; (2,2,0,0): 6; (2,1,1,0): 12; (1,1,1,1): 1. Total 4+12+6+12+1 = 35. Verified.
4. W(0) = C(19, 0) = 1. W(1) = C(20, 1) = 20. W(2) = C(21, 2) = 210. At q = 0 there is exactly one distribution — every oscillator empty — so the ground macrostate has multiplicity 1. Physically, a crystal at zero temperature in its ground state has no microscopic alternatives, the statistical root of the third law.
5. ln(1000!) ≈ 1000 × 6.908 − 1000 = 5908. (Exact: 5912.) ln(10⁶!) ≈ 10⁶ × 13.816 − 10⁶ = 1.282 × 10⁷. Stirling improves rapidly with N.
6. ln W ≈ 10000 × 0.6931 − (1/2) ln(15708) = 6931.5 − 4.83 = 6926.6. ln(2^10000) = 6931.5. Fraction = e^(6926.6 − 6931.5) = e^(−4.83) = 0.008. The single balanced macrostate holds 0.8% of microstates at N = 10,000, down from 8% at N = 100 — but macrostates near balance hold nearly 100%, as Topic 4 shows.
7. Split (10,10): W = 92,378² = 8.53 × 10⁹. Split (0,20): W(0) = 1, W(20) = C(29, 20) = 10,015,005, product about 1.0 × 10⁷. Ratio about 850. Equal energy sharing is roughly 850 times as probable as all energy in one solid, even for these tiny solids. For macroscopic solids the ratio is beyond astronomical.
8. Ratio = e^(520−500) = e²⁰ = 4.85 × 10⁸. Probability of the smaller macrostate is about 1/(4.85 × 10⁸) = 2.1 × 10⁻⁹. A difference of 20 in ln W, small compared with 500, already decides the outcome completely. Remember this scale: ln W differences of tens are decisive; macroscopic entropy changes correspond to ln W differences of order 10²³.

## Summary

Factorials count orderings, binomial coefficients C(N, n) = N!/(n!(N−n)!) count choices such as heads among coins, and stars and bars C(q+N−1, q) counts distributions of identical energy units among oscillators. Stirling's approximation ln(N!) ≈ N ln N − N makes large multiplicities computable through their logarithms, with ln W growing in proportion to N. Always check small cases by summing multiplicities to the total, and always ask what distinguishes one microstate from another before choosing a counting rule. You can now compute multiplicities for coins and Einstein solids at any size, exactly for small N and by logarithm for large N. Forward: Topic 3 applies this to the two-state spin system, the cleanest model of energy, multiplicity, and temperature.
