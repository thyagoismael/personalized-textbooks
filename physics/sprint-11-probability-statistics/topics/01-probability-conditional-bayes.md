# 1. Probability Basics, Conditional Probability, and Bayes

A shop receives a box of 100 fuses. Experience says about 2 in 100 are defective. A cheap tester flags a defective fuse 95% of the time, but it also flags a good fuse 5% of the time. The tester flags one fuse. Is it probably defective? Most people say yes, about 95% sure. That answer is wrong, and the error is not small: the correct probability is about 28%. This topic exists to make that kind of calculation routine. Probability is not a feeling of confidence. It is bookkeeping for uncertainty, and Bayes' rule is the ledger update when new evidence arrives.

## Events and the basic rules

An **experiment** is any process with an uncertain outcome: tossing a coin, measuring a voltage, waiting for a customer. The **sample space** is the set of all possible outcomes. An **event** is a set of outcomes we care about, written with capital letters such as A or B. The **probability** P(A) is a number between 0 and 1 assigned to event A. P(A) = 0 means A does not happen (in the model), P(A) = 1 means A certainly happens, and P(A) = 0.3 means that in many repetitions under the same conditions, A happens about 30% of the time. That frequency interpretation is the working one in engineering: a failure probability of 0.01 per year means roughly one failure per hundred machine-years.

Three rules generate almost everything else.

First, probabilities of all mutually exclusive outcomes add to 1. **Mutually exclusive** means they cannot both happen on the same trial: a die shows 3 or it shows 5, never both. For such events, P(A or B) = P(A) + P(B).

Second, the **complement** rule: P(not A) = 1 − P(A). This is often the fastest route. "At least one success" is usually easier as 1 minus "no successes".

Third, for events that can overlap, P(A or B) = P(A) + P(B) − P(A and B). The subtraction removes the double counting of the overlap. If 40% of customers pay cash, 30% use Pix, and 10% do both in a month (different purchases), then 40 + 30 − 10 = 60% use at least one of the two.

When outcomes are equally likely, probability is counting: favourable outcomes divided by total outcomes. Two fair dice have 36 equally likely pairs. The pairs summing to 7 are (1,6), (2,5), (3,4), (4,3), (5,2), (6,1): six of them, so P(sum = 7) = 6/36 = 1/6 ≈ 0.167. Check: 7 is the most likely sum, and 1/6 is plausible; sums 2 and 12 have probability 1/36 each. The probabilities of all eleven sums add to 1, as they must.

> **Misconception:** "A 30% chance of rain today, and it did not rain, so the forecast was wrong." No. A single outcome cannot refute a probability strictly between 0 and 1. The forecast is tested over many days: of all days forecast at 30%, about 30% should rain. Judging a probability by one trial is like judging a die by one roll. The same error appears when one machine survives ten years and someone concludes its failure probability was zero.

## Independence and conditional probability

Two events are **independent** if learning that one happened does not change the probability of the other. Successive tosses of a fair coin are independent. Drawing cards without replacement is not: removing an ace changes the deck.

**Conditional probability** P(A|B), read "probability of A given B", is the probability of A after restricting attention to trials where B happened:

P(A|B) = P(A and B) / P(B), provided P(B) > 0.

Picture 1,000 fuses from the opening example. About 20 are defective and 980 are good. The tester flags 95% of the 20 defective: 19 fuses. It flags 5% of the 980 good: 49 fuses. Total flagged: 68. Among flagged fuses, only 19 are defective. So P(defective | flagged) = 19/68 ≈ 0.28. That counting picture, with a round number of trials, is the most reliable way to avoid Bayes errors. Use it whenever a formula feels slippery.

Rearranging the definition gives the **multiplication rule**: P(A and B) = P(B) × P(A|B). For independent events P(A|B) = P(A), so P(A and B) = P(A) × P(B). Two independent components each fail with probability 0.1 in a year; both fail with probability 0.01. But check the independence assumption before multiplying. Two pumps on the same power supply are not independent: one outage kills both, and the true joint probability is far above the product. Most real-world probability disasters are independence assumptions that were never true.

Worked example: a bag holds 4 red and 6 blue bolts. Draw two without replacement. P(both red) = (4/10) × (3/9) = 12/90 ≈ 0.133. The second factor changed because the bag changed. P(one red, one blue, any order) = (4/10)(6/9) + (6/10)(4/9) = 48/90 ≈ 0.533. Check: the three possibilities RR, RB, BB have probabilities 12/90, 48/90, 30/90, summing to 90/90 = 1. Good.

Worked example: P(at least one six in two dice) = 1 − P(no six) = 1 − (5/6)² = 1 − 25/36 = 11/36 ≈ 0.306. Check by counting: 6 pairs with first die six, 6 with second, minus the double-counted (6,6): 11 pairs. Matches.

## Bayes' rule: updating with evidence

Bayes' rule is the conditional definition applied twice. Since P(A and B) = P(A|B)P(B) = P(B|A)P(A),

P(A|B) = P(B|A) × P(A) / P(B).

Read it as: posterior = likelihood × prior / evidence. The **prior** P(A) is what you believed before the new data. The **likelihood** P(B|A) is how probable the observed evidence would be if A were true. The **posterior** P(A|B) is the updated belief. The denominator P(B) is the total probability of the evidence under all possibilities: P(B) = P(B|A)P(A) + P(B|not A)P(not A).

For the fuse: A = defective, B = flagged. Prior P(A) = 0.02. Likelihood P(B|A) = 0.95. False-alarm rate P(B|not A) = 0.05. Then P(B) = 0.95 × 0.02 + 0.05 × 0.98 = 0.019 + 0.049 = 0.068, and P(A|B) = 0.019/0.068 ≈ 0.28. Exactly the counting result, as it must be.

The lesson is the **base rate**: when A is rare, even a good test produces mostly false alarms. Make the defect rate 0.1% and the test 99% sensitive with a 1% false-alarm rate, and a positive result still means only about 9% chance of a real defect: 0.001 × 0.99 / (0.001 × 0.99 + 0.999 × 0.01) = 0.00099/0.01098 ≈ 0.090. This is why screening for rare faults, rare diseases, or rare fraud generates mountains of false positives, and why a second, independent test is so valuable: feed the posterior in as the new prior and update again. Two independent flags on the original fuse: prior now 0.28, posterior = 0.95 × 0.28/(0.95 × 0.28 + 0.05 × 0.72) = 0.266/0.302 ≈ 0.88. Evidence compounds fast when it is genuinely independent.

Bayes also disciplines everyday reasoning. A supplier claims a part "almost never fails". You observe 3 failures in 10. The likelihood of that under a 1% failure rate is tiny; under a 30% rate it is ordinary. Bayes forces you to compare how well each hypothesis predicts what you saw, instead of arguing from impressions. Topic 8 returns to this when we discuss significance tests, which answer a narrower question and are routinely misread as posteriors.

One more tool: **odds**. Odds of A are P(A)/(1 − P(A)). Probability 0.28 is odds 0.28/0.72 ≈ 0.39, about 2-to-5 against. Bayes in odds form is clean: posterior odds = prior odds × likelihood ratio, where the likelihood ratio is P(B|A)/P(B|not A). For the fuse tester that ratio is 0.95/0.05 = 19: a flag multiplies your odds by 19. Prior odds 0.02/0.98 ≈ 0.0204 become 0.388, which is probability 0.388/1.388 ≈ 0.28. Same answer, less arithmetic. Engineers use this form in fault diagnosis and sensor fusion.

## Exercises

1. A fair die is rolled twice. Find P(sum = 8) and P(sum ≥ 10).
2. A machine fails on a given day with probability 0.05, independently each day. Find P(no failure in 20 days) and P(at least one failure).
3. In a class, 60% study mathematics, 40% study physics, 25% study both. Find P(mathematics or physics) and P(neither).
4. A bag has 3 white and 7 black screws. Two are drawn without replacement. Find P(both black) and P(second black given first black).
5. Rain tomorrow has probability 0.3. If it rains, the market is crowded with probability 0.2; if not, with probability 0.7. Find P(crowded) and P(rained | crowded).
6. A disease affects 1% of a population. A test detects it with probability 0.90 and false-alarms with probability 0.02. Find P(disease | positive).
7. Two independent safety switches each work with probability 0.98. The system is safe if at least one works. Find P(safe) and P(both fail).
8. Convert probability 0.75 to odds, and odds 1-to-4 (0.25) back to probability. A test with likelihood ratio 10 is applied; what are the new odds and probability starting from 0.25 odds?

## Solutions

1. Sum 8 pairs: (2,6),(3,5),(4,4),(5,3),(6,2): 5/36 ≈ 0.139. Sum ≥ 10: sums 10, 11, 12 have 3, 2, 1 pairs: 6/36 = 1/6 ≈ 0.167.
2. P(no failure) = 0.95²⁰ ≈ 0.358. P(at least one) = 1 − 0.358 = 0.642. Note: expected failures = 20 × 0.05 = 1, yet "at least one" is only 64%, because sometimes there are two or three.
3. P(either) = 0.60 + 0.40 − 0.25 = 0.75. P(neither) = 0.25.
4. P(both black) = (7/10)(6/9) = 42/90 ≈ 0.467. P(second black | first black) = 6/9 ≈ 0.667.
5. P(crowded) = 0.3 × 0.2 + 0.7 × 0.7 = 0.06 + 0.49 = 0.55. P(rained | crowded) = 0.06/0.55 ≈ 0.109. Crowding is evidence against rain.
6. P = 0.01 × 0.90/(0.01 × 0.90 + 0.99 × 0.02) = 0.009/0.0288 = 0.3125. Even a decent test: only 31%.
7. P(both fail) = 0.02² = 0.0004. P(safe) = 1 − 0.0004 = 0.9996. Redundancy works if independence is real.
8. Odds = 0.75/0.25 = 3 (3-to-1 for). Odds 0.25 → probability 0.25/1.25 = 0.20. After likelihood ratio 10: odds 2.5, probability 2.5/3.5 ≈ 0.714.

## Essay prompts

1. Why does ignoring the base rate make a good test look far more conclusive than it is? Answer with the fuse numbers, in your own words.
2. What would break if two "independent" safety systems shared a power supply, a sensor, or a maintenance crew? Where exactly does the multiplication rule fail?
3. Explain to a shopkeeper why a flagged fuse from a box with very few defects is still probably good, without using the word "Bayes".

## Summary

Probability is long-run frequency bookkeeping between 0 and 1. Complements and the overlap correction handle "or" and "at least one". Conditional probability restricts to the trials where the given event happened; independence is the special case where restriction changes nothing, and it must be argued, not assumed. Bayes' rule updates a prior with evidence, and the base rate dominates when the event is rare.

What you can now do: compute joint, conditional, and posterior probabilities; use the 1,000-trials counting picture to check any Bayes calculation; state what independence claims and when it is false.

Forward link: random variables (Topic 2) turn events into numbers, which is what measurement and physics need; Bayes returns in estimation and fault diagnosis throughout engineering.
