# Topic 3 — Bell Theorem and the CHSH Inequality

Two detectors stand far apart. A source between them emits pairs of spin-1/2 particles in the singlet state. At each station an experimenter chooses a direction, measures spin along that direction, and records only +1 or −1, in units of h/(4π). Repeat millions of times, vary the two directions, and tally how often the outcomes agree or disagree. The question Bell asked in 1964 is sharp: could each particle simply carry a set of pre-written answers, one for every possible direction, with no influence passing between the stations? If so, the tallies must obey a numerical bound. Quantum mechanics predicts tallies that break it. That is the whole theorem: a counting bound on a class of explanations, and a quantum prediction outside it.

## Terms and setup

Call the stations Alice and Bob. Alice chooses between two unit vectors a and a′, Bob between b and b′. A unit vector here is just a direction in space; its components are ordinary numbers with a·a = 1. The outcome at Alice is A = ±1 and at Bob is B = ±1. For a fixed pair of settings, the **correlation** is the average product of the outcomes:

$$ E(a,b) = ⟨AB⟩ = P(same) − P(different) $$

Because P(same) + P(different) = 1, this also gives P(same) = (1 + E)/2 and P(different) = (1 − E)/2. Perfect agreement gives E = +1, perfect disagreement gives E = −1, and no correlation gives E = 0.

The **singlet state** is the rotationally symmetric entangled state of two spin-1/2 particles with total spin zero. It has no preferred direction: whichever common direction both stations choose, the outcomes are always opposite. Quantum mechanics predicts, for settings separated by an angle θ,

$$ E(a,b) = −a·b = −cos θ $$

At θ = 0°, E = −1: always opposite. At θ = 180°, E = +1: always the same label. At θ = 90°, E = 0: uncorrelated. Between these the correlation follows a cosine, which no pre-written answer sheet reproduces at all angles at once.

**Local realism** names the class of explanations Bell bounded. It is a bundle of assumptions, and the bundle matters more than the label. First, **realism**, in the operational sense used here: each pair carries some state λ, the hidden variables, which together with the local setting determines (or fixes the probabilities of) the outcome. In the simplest deterministic version, A(a, λ) = ±1 is defined even for settings Alice does not choose; these unchosen values are counterfactuals, answers the particle would have given. Second, **locality**: Alice's outcome may depend on her setting a and on λ, but not on Bob's distant setting b or his outcome, and symmetrically for Bob. Third, **measurement independence**, sometimes called freedom of choice: the distribution of λ does not depend on which settings are chosen, so the source does not conspire with the experimenters' choices. A model satisfying all three is a local hidden-variable model. Bell's theorem says every such model obeys an inequality that quantum mechanics violates. Note what is not assumed: nothing about determinism in general, nothing about consciousness, nothing about signals. Stochastic local models, where λ fixes only probabilities, obey the same bound, because their randomness can be absorbed into λ.

> **Misconception:** Bell's theorem proves that “everything is connected” or that measuring one particle instantly changes the other in a usable way. It proves no such thing. It rules out one specific kind of explanation — local, pre-set answers independent of the settings. It does not by itself select among the remaining explanations, and it does not permit faster-than-light signalling, as Topic 4 shows.

## The CHSH inequality

Bell's original 1964 inequality used three settings. The version used in nearly all experiments is the CHSH inequality of Clauser, Horne, Shimony, and Holt (1969), with two settings per side. Define the combination

$$ S = E(a,b) + E(a,b′) + E(a′,b) − E(a′,b′) $$

For any local hidden-variable model, |S| ≤ 2. The derivation is short enough to do honestly. Fix one pair, hence one λ. Locality and realism say four numbers exist: A = A(a, λ), A′ = A(a′, λ), B = B(b, λ), B′ = B(b′, λ), each equal to +1 or −1, even though only one A-value and one B-value are actually measured. Form the same combination for this single pair:

$$ S(λ) = AB + AB′ + A′B − A′B′ = A(B + B′) + A′(B − B′) $$

Now B and B′ are each ±1, so either B = B′, in which case B − B′ = 0 and B + B′ = ±2, or B = −B′, in which case B + B′ = 0 and B − B′ = ±2. Either way one bracket vanishes and the other has magnitude 2, so S(λ) = ±2 exactly, for every λ. The measured S is the average of S(λ) over many pairs, weighted by the distribution ρ(λ). An average of numbers each lying between −2 and +2 also lies between −2 and +2. Hence |S| ≤ 2. Measurement independence is what licenses using the same ρ(λ) for all four setting pairs; without it, different sub-ensembles could be sampled for different settings and the argument collapses.

No assumption was made about what λ is: instructions, a field, gears. The bound follows from the structure — two binary answers per side, fixed in advance, each side ignorant of the other's setting.

## The quantum prediction

Insert E(a,b) = −cos θ into S and choose the angles to make all four terms pull the same way. Take a at 0°, a′ at 90°, b at 45°, and b′ at −45°. The separations are: a to b, 45°; a to b′, 45°; a′ to b, 45°; a′ to b′, 135°. The correlations are E(a,b) = −cos 45° = −√2/2, E(a,b′) = −√2/2, E(a′,b) = −√2/2, and E(a′,b′) = −cos 135° = +√2/2. Then

$$ S = (−√2/2) + (−√2/2) + (−√2/2) − (+√2/2) = −2√2 ≈ −2.828 $$

So |S| = 2√2 ≈ 2.828, well beyond the local bound of 2. This is the maximum quantum mechanics allows for any state and settings, a result called the Tsirelson bound. It is worth seeing why the violation is possible at all: each correlation has magnitude √2/2 ≈ 0.707, so four terms of that size, aligned, sum to 2.828. A local model needs the average magnitude, with signs aligned, to stay at or below 0.5 per term. The singlet's cosine correlation is simply too strong at intermediate angles. At 45° a local answer-sheet model that is perfectly anticorrelated at 0° and uncorrelated at 90° typically gives a correlation falling linearly with angle, reaching only 0.5 at 45°; the cosine gives 0.707. The excess, accumulated over four setting pairs, is the violation.

Pure algebra allows |S| up to 4; hypothetical Popescu–Rohrlich boxes would reach 4 without signalling. Why nature stops at 2√2 is a genuine open question.

## Worked examples

**Example 1 — Correlation and probabilities at 60°.** For the singlet with θ = 60°, E = −cos 60° = −0.500. Then P(same) = (1 − 0.500)/2 = 0.250 and P(different) = (1 + 0.500)/2 = 0.750. In 4,000 pairs, expect about 1,000 same-label outcomes and 3,000 different-label outcomes, with statistical fluctuations of order √4000 ≈ 63 in each count.

**Example 2 — A non-optimal CHSH test.** Suppose instead the settings are a at 0°, a′ at 60°, b at 30°, b′ at −30°. The separations are 30°, 30°, 30°, and 90°, giving correlations −cos 30° = −0.866 three times and −cos 90° = 0. Then S = −0.866 − 0.866 − 0.866 − 0 = −2.598. Even these unoptimized angles violate |S| ≤ 2, though they fall short of 2√2 ≈ 2.828. The violation is not a knife-edge effect that exists only at one magic configuration; a broad range of angles violates the bound, which is why real experiments with imperfect alignment still succeed.

**Example 3 — How good must a local model be, and how good is the data?** Suppose an experiment measures E(a,b) = −0.68, E(a,b′) = −0.66, E(a′,b) = −0.67, and E(a′,b′) = +0.65, each with uncertainty ±0.02. Then S = −0.68 − 0.66 − 0.67 − 0.65 = −2.66. Combining the four uncertainties in quadrature gives an uncertainty on S of √(4 × 0.02²) = 0.04. So |S| = 2.66 ± 0.04, which exceeds 2 by 0.66/0.04 ≈ 16 standard deviations. Imperfect correlations, well below the ideal 0.707, still exclude local hidden-variable models decisively, provided the experimental loopholes of Topic 4 are closed.

## Exercises

1. For the singlet, compute E(a,b) at θ = 30° and at θ = 120°, and state which case gives more same-label outcomes.
2. At θ = 90°, compute P(same) and P(different). In 10,000 pairs, how many same-label outcomes do you expect, and what is the approximate standard deviation of that count?
3. An experiment reports E(a,b) = −0.60, E(a,b′) = −0.58, E(a′,b) = −0.61, E(a′,b′) = +0.59. Compute S and state whether it violates the CHSH bound.
4. Find the angle θ between 0° and 180° at which the singlet correlation equals E = −0.5, and the angle at which E = +0.5.
5. A local model assigns, for one pair, A = +1, A′ = −1, B = +1, B′ = −1. Compute S(λ) = AB + AB′ + A′B − A′B′ directly, and identify which bracket in A(B + B′) + A′(B − B′) vanishes.
6. Suppose all four correlations have magnitude 0.55 with signs aligned to maximize |S|. Compute |S|, compare it with the local bound 2 and the Tsirelson bound 2√2, and state the minimum aligned magnitude per correlation needed to violate CHSH.

### Solutions

1. E = −cos 30° = −0.866 at 30°, and E = −cos 120° = +0.500 at 120°. Same-label outcomes are more frequent at 120°, where P(same) = (1 + 0.500)/2 = 0.750, versus (1 − 0.866)/2 = 0.067 at 30°.
2. E = −cos 90° = 0, so P(same) = P(different) = 0.5. Expect 5,000 same-label outcomes in 10,000 pairs, with standard deviation √(10000 × 0.5 × 0.5) = 50.
3. S = −0.60 − 0.58 − 0.61 − 0.59 = −2.38. Since |S| = 2.38 > 2, it violates the CHSH bound, assuming the uncertainties are small compared with 0.38.
4. −cos θ = −0.5 gives cos θ = 0.5, so θ = 60°. −cos θ = +0.5 gives cos θ = −0.5, so θ = 120°.
5. AB = +1, AB′ = −1, A′B = −1, A′B′ = +1, so S(λ) = 1 − 1 − 1 − 1 = −2. In factored form, B + B′ = 0, so the first bracket vanishes, while B − B′ = 2 and A′(B − B′) = −2.
6. |S| = 4 × 0.55 = 2.20. This exceeds the local bound 2 but is below the Tsirelson bound 2√2 ≈ 2.828, so it is quantum-mechanically allowed. Violation requires 4 × m > 2, i.e. an aligned magnitude m > 0.5 per correlation.

## Essay prompts

1. The CHSH derivation assumes realism, locality, and measurement independence together. Explain, with a concrete model sketch for each case, how abandoning any one of the three could let a theory reproduce E(a,b) = −cos θ, and what price each abandonment exacts.
2. Quantum mechanics reaches |S| = 2√2, algebra allows 4, and local realism allows 2. Discuss what, if anything, the intermediate value suggests about the structure of nature, and what a theory reaching |S| = 4 without signalling would have to look like.
