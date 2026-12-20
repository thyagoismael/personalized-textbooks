# 3. Mean, Variance, and Standard Deviation

Two suppliers sell 10 mm bolts. Supplier A's bolts measure 9.98, 10.02, 9.99, 10.01, 10.00 mm. Supplier B's measure 9.80, 10.20, 9.90, 10.10, 10.00 mm. Both average exactly 10.00 mm. They are not equally good. A's bolts fit; B's sometimes jam and sometimes rattle. The mean alone cannot see the difference. Variance and standard deviation can: they measure spread around the mean, and spread is what tolerances, safety factors, and measurement uncertainty are made of.

## Variance of a random variable

The **variance** of X, written Var(X) or σ², is the expected squared deviation from the mean:

Var(X) = E[(X − μ)²], where μ = E[X].

Squaring does two things: deviations of either sign count positively, and large deviations count disproportionately — a deviation of 2 contributes 4, not 2. That weighting matches engineering reality, where one bolt 0.2 mm oversize is worse than two bolts 0.1 mm oversize. The **standard deviation** σ = √Var(X) returns to the original units: if X is in millimetres, σ² is in mm² and σ is in mm. Always report σ, not σ², when describing physical spread; variance is the quantity that adds nicely (below), standard deviation is the quantity humans can picture.

A computing shortcut: Var(X) = E[X²] − μ². For a fair die, E[X²] = (1+4+9+16+25+36)/6 = 91/6 ≈ 15.167, μ² = 12.25, so Var = 2.917 and σ ≈ 1.708. Check by direct definition: deviations from 3.5 are ±2.5, ±1.5, ±0.5, squares 6.25, 2.25, 0.25, each twice, average (12.5+4.5+0.5)/6 = 17.5/6 ≈ 2.917. Matches. A typical die roll lands about 1.7 away from 3.5, which matches intuition: rolls of 2 and 5 are unremarkable, 1 and 6 are the extremes.

Rules: Var(aX + b) = a²Var(X). Adding a constant shifts the mean but not the spread; scaling by a scales σ by |a|. For independent X and Y, Var(X + Y) = Var(X) + Var(Y), and also Var(X − Y) = Var(X) + Var(Y): uncertainties add in quadrature for sums and differences alike, because independent fluctuations sometimes cancel and sometimes reinforce, and variance keeps the honest average. If X and Y are dependent, a covariance term appears: Var(X+Y) = Var(X) + Var(Y) + 2Cov(X,Y). Topic 6 uses the independent version for error propagation; Topic 7 meets covariance in fitting.

> **Misconception:** "Standard deviation is the average distance from the mean." It is not; it is the root-mean-square distance, which is always at least as large as the average absolute distance, and larger when outliers exist. The distinction matters when comparing σ with a tolerance: σ = 0.1 mm does not mean every bolt is within 0.1 mm; for a normal distribution (Topic 4) about 32% fall outside ±σ.

## Sample mean and sample variance

Data x₁, ..., xₙ give the **sample mean** x̄ = (x₁ + ... + xₙ)/n (read "x-bar"). This estimates μ. The **sample variance** is

s² = Σ(xᵢ − x̄)²/(n − 1), and s = √s² estimates σ.

Why divide by n − 1 instead of n? Because x̄ was fitted to this very data, so deviations from x̄ are systematically slightly smaller than deviations from the true μ. Dividing by n − 1 corrects that bias on average. With large n the difference is negligible; with n = 5 it is 25%, which is not negligible. If instead you know μ from theory and compute deviations from μ, divide by n. And if the data are the entire population of interest (all 20 bolts in the box, and you care only about those 20), dividing by n describes that population exactly. The n − 1 version is for estimating a larger population's σ from a sample — the usual experimental situation.

Worked example: lengths 10.2, 10.4, 10.1, 10.3, 10.5 mm. Mean x̄ = 51.5/5 = 10.3 mm. Deviations: −0.1, +0.1, −0.2, 0.0, +0.2. Squares: 0.01, 0.01, 0.04, 0, 0.04; sum 0.10 mm². Sample variance s² = 0.10/4 = 0.025 mm², s ≈ 0.158 mm. Check magnitude: deviations are around 0.1–0.2, so s ≈ 0.16 is right; s = 1.6 or 0.016 would signal an arithmetic slip. Report: length = 10.30 ± 0.16 mm (sample standard deviation, n = 5) — though the uncertainty of the mean itself is smaller, as shown next.

Worked example: data 2, 4, 4, 4, 5, 5, 7, 9. Mean = 40/8 = 5. Deviations −3,−1,−1,−1,0,0,2,4; squares 9,1,1,1,0,0,4,16; sum 32. Population variance 32/8 = 4, σ = 2 exactly. Sample variance 32/7 ≈ 4.57, s ≈ 2.14. Same data, two questions: "how spread is this set?" (σ = 2) versus "how spread is the process that produced it?" (s ≈ 2.14).

## The standard error of the mean

Averaging reduces uncertainty. If each measurement has standard deviation σ and measurements are independent, the mean of n has variance σ²/n, so its standard deviation — the **standard error of the mean**, SEM — is σ/√n, estimated by s/√n. This is one of the most important formulas in experimental science. It says precision improves only with the square root of effort: to halve the error, measure four times as much; to gain a factor of ten, measure a hundred times as much. Diminishing returns are built into nature here, not into your technique.

Example: σ = 2 mm, n = 25: SEM = 2/5 = 0.4 mm. With n = 100: 0.2 mm. With n = 10,000: 0.02 mm. For the bolt data above, SEM = 0.158/√5 ≈ 0.071 mm, so the mean length is 10.30 ± 0.07 mm in the standard-error sense. Two different ± numbers, two different meanings: s describes single bolts, SEM describes knowledge of the average. Mixing them up is a classic error in reports and in news articles.

The √n law assumes independent errors with no systematic component. A miscalibrated caliper adds the same bias to every reading; averaging a thousand biased readings gives a very precise wrong answer. Random error shrinks with √n; systematic error does not shrink at all. Topic 6 separates the two properly.

> **Misconception:** "More decimal places means more accuracy." A display showing 10.300 mm from an instrument with s = 0.16 mm is theatre. Report digits consistent with uncertainty: 10.30 ± 0.07 mm. Extra digits are not information; they are noise wearing a uniform.

## Median, quartiles, and skewed data

The **median** is the middle value: half the data below, half above. **Quartiles** split data into quarters; the interquartile range (IQR) is the middle 50% spread. For symmetric data, mean ≈ median. For skewed data — incomes, failure times, file sizes — they diverge, and the mean is dragged by the tail. One customer spending R$ 10,000 among ninety-nine spending R$ 10 gives mean ≈ R$ 110, median R$ 10. Which number you want depends on the question: total revenue needs the mean; typical customer needs the median. A report that gives only one, without saying which, is incomplete. Standard deviation likewise assumes spread is roughly symmetric; for heavily skewed data, quartiles describe better.

## Exercises

1. X takes 0 and 10 with probability 0.5 each. Find μ, Var(X), σ.
2. Data: 4, 6, 6, 8. Find x̄, s² (sample), s.
3. A process has σ = 6 units. How large must n be for SEM = 1? For SEM = 0.5?
4. X and Y independent, σ_X = 3, σ_Y = 4. Find σ of X+Y and of X−Y. Find σ of 2X.
5. Bernoulli variable: X = 1 with probability p, 0 otherwise. Show Var(X) = p(1−p) and evaluate at p = 0.5 and p = 0.02.
6. Measurements: 20.1, 19.9, 20.0, 20.2, 19.8 (volts). Find x̄, s, and SEM.
7. Incomes (thousands): 2, 2, 3, 3, 4, 40. Find mean and median. Which describes a typical person? Which times 6 gives the total?
8. Var(X) = 9. Find Var(3X + 5) and the standard deviation of 3X + 5.

## Solutions

1. μ = 5. Deviations ±5, squares 25, Var = 25, σ = 5.
2. x̄ = 6. Deviations −2,0,0,2; squares sum 8; s² = 8/3 ≈ 2.67; s ≈ 1.63.
3. SEM = 6/√n = 1 gives n = 36. SEM = 0.5 gives √n = 12, n = 144. Halving error costs four times the data.
4. σ_(X+Y) = √(9+16) = 5. Same for X−Y: 5. σ_(2X) = 6. Note 3-4-5 triangle: quadrature, not addition (which would give 7).
5. E[X] = p, E[X²] = p, Var = p − p² = p(1−p). At p=0.5: 0.25, σ=0.5 (maximum uncertainty). At p=0.02: 0.0196, σ=0.14.
6. x̄ = 100.0/5 = 20.0 V. Deviations 0.1,−0.1,0,0.2,−0.2; squares sum 0.10; s² = 0.025; s ≈ 0.158 V. SEM = 0.158/√5 ≈ 0.071 V.
7. Mean = 54/6 = 9. Median = (3+3)/2 = 3. Typical person: median 3. Total: mean × 6 = 54.
8. Var = 9 × 9 = 81; σ = 9. The +5 does nothing to spread.

## Essay prompts

1. Why does variance, rather than average absolute deviation, become the central spread measure? What mathematical convenience does squaring buy?
2. What would break if systematic error were treated like random error and "averaged away" with more measurements?
3. Explain to a shopkeeper the difference between "bolts vary by about 0.16 mm" and "the average bolt length is known to about 0.07 mm".

## Summary

Variance is expected squared deviation; standard deviation is its square root, in original units. Sample variance divides by n − 1 when estimating a population from a sample. Independent variances add; the mean of n measurements has standard error σ/√n, so precision is bought at square-root prices and systematic error is not bought off at all. Median and quartiles guard against skew.

What you can now do: compute μ, σ, x̄, s, and SEM; choose between mean and median; state what a ± number means and which kind it is.

Forward link: Topic 4 gives the normal distribution, where σ acquires exact probability meanings (68–95–99.7); σ/√n returns in Topic 8 as the denominator of every significance test.
