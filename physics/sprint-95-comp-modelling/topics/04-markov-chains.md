# Topic 4 — Markov Chains and Stationary Distributions

Importance sampling needs a proposal resembling the target. In high dimensions no simple proposal does, yet the target density is usually known up to normalization — the Boltzmann weight of a configuration, for instance. Markov chain Monte Carlo resolves this tension: instead of independent samples from a proposal, one constructs a random walk whose long-run visiting frequencies equal the target distribution. This topic develops the underlying theory of Markov chains; the next turns it into an algorithm.

## The Markov property and transition probabilities

A **Markov chain** is a sequence of states X_{0}, X_{1}, X_{2}, … such that the distribution of the next state depends only on the current state, not on the history:

$$ P(X_{n+1} = j \mid X_{n} = i, X_{n-1}, \ldots) = P(X_{n+1} = j \mid X_{n} = i) = T_{ij} $$

The matrix T of transition probabilities has rows summing to 1. If π_{n} is the row vector of state probabilities at step n, then π_{n+1} = π_{n} T, and after n steps π_{n} = π_{0} T^{n}. The chain is memoryless by construction, which makes it both mathematically tractable and easy to simulate: given the current state, draw the next from one row of T.

A two-state example fixes ideas. A system is in state A or B, with T_{AA} = 0.9, T_{AB} = 0.1, T_{BA} = 0.3, T_{BB} = 0.7. Starting from A, the probability of being in A after one step is 0.9, after two steps 0.9 × 0.9 + 0.1 × 0.3 = 0.84, and it relaxes toward a limiting value. That limit, not the transient, is what Monte Carlo exploits.

## Stationary distributions

A distribution π is **stationary** (or invariant) for T if π T = π: starting from π, one step leaves the distribution unchanged. For the two-state chain, stationarity requires π_{A} = 0.9 π_{A} + 0.3 π_{B} with π_{A} + π_{B} = 1, giving π_{A} = 0.75 and π_{B} = 0.25. The intuition is flow balance: in equilibrium, probability flowing from A to B per step, π_{A} × 0.1 = 0.075, equals flow from B to A, π_{B} × 0.3 = 0.075.

Under mild conditions — the chain is **irreducible** (every state reachable from every other) and **aperiodic** (no forced cycling with a fixed period) — the stationary distribution is unique and π_{n} converges to it from any starting distribution. Moreover, the fraction of time the chain spends in each state converges to π, which is the ergodic theorem in its simplest form. This is the licence for Monte Carlo: run the chain long enough, and time averages estimate expectations under π.

Convergence speed is governed by the second-largest eigenvalue magnitude of T. For the two-state example the eigenvalues are 1 and 0.6, so deviations from stationarity decay like 0.6^{n}: after 10 steps the factor is 0.6^{10} ≈ 0.006. Chains whose second eigenvalue is close to 1 mix slowly, retain memory of their starting point for long, and produce strongly correlated samples. Mixing time, not raw step count, is the real currency of Markov chain Monte Carlo.

## Detailed balance

Constructing a chain with a prescribed stationary distribution π is made easy by imposing the stronger condition of **detailed balance** (reversibility):

$$ \pi_{i} T_{ij} = \pi_{j} T_{ji} \qquad \text{for all } i, j $$

Summing over i gives Σ_{i} π_{i} T_{ij} = π_{j} Σ_{i} T_{ji} = π_{j}, so detailed balance implies stationarity. Physically, it says every elementary transition is balanced by its reverse in equilibrium — the same condition that microscopic reversibility imposes on real thermal systems. Detailed balance is sufficient, not necessary: non-reversible chains can mix faster, and some modern algorithms exploit this, but reversible constructions are simple, provably correct, and adequate for most physics applications.

The decisive practical point is that detailed balance involves only ratios π_{j}/π_{i}. If π is a Boltzmann distribution, π_{i} ∝ exp(−βE_{i}), the unknown normalization — the partition function, the very quantity that makes direct sampling impossible — cancels in the ratio. A chain can therefore be built to sample a distribution whose normalization nobody can compute. This single fact is the foundation of computational statistical mechanics.

## Continuous state spaces

Nothing essential changes when states form a continuum. Transition probabilities become transition densities T(x → y), stationarity reads π(y) = ∫ π(x) T(x → y) dx with the integral over all x, and detailed balance reads π(x) T(x → y) = π(y) T(y → x). A random walk with Gaussian steps on the real line, suitably corrected by an acceptance test, is the continuous analogue of the two-state chain, and it is exactly the Metropolis algorithm of the next topic.

Ergodicity in continuous spaces requires that the chain can eventually reach any region of appreciable π, and does not get trapped in a subset. A proposal that only moves within half the space, or step sizes so small that crossing the space takes longer than the run, violates ergodicity in practice even if the mathematics is formally correct. Practical ergodicity — mixing within the available computer time — is what must be engineered and diagnosed.

## What a Markov chain average estimates

Given samples X_{1}, …, X_{N} from a chain with stationary distribution π, the average of an observable g,

$$ \bar{g} = \sum_{n=1}^{N} g(X_{n}) / N $$

estimates ⟨g⟩ = Σ_{i} π_{i} g(i), or the corresponding integral in continuous spaces. Two caveats distinguish this from independent sampling. First, the chain needs a **burn-in** period to forget its starting point; early samples, drawn before stationarity is reached, bias the average and are discarded. Second, successive samples are correlated, so the error is larger than σ_{g}/√N by a factor involving the autocorrelation time (Topic 6). Ignoring either caveat produces precise-looking wrong answers, the characteristic failure mode of the whole method.

> **Misconception:** A Markov chain must be a model of the physical dynamics of the system. It need not be. The chain is a sampling device whose only obligation is to have the correct stationary distribution and to mix quickly. Single-spin flips in an Ising simulation, for example, do not claim that real magnets flip spins one at a time by that rule; they are a means of generating Boltzmann-distributed configurations. Confusing sampling dynamics with physical dynamics leads to rejecting valid algorithms and to misreading simulation time as physical time.

## Worked examples

**Example 1 — Relaxation of the two-state chain.** With T as above and start π_{0} = (1, 0), the probability of A evolves as π_{n}(A) = 0.75 + 0.25 × 0.6^{n}. Check: n = 0 gives 1.00, n = 1 gives 0.75 + 0.15 = 0.90, n = 2 gives 0.75 + 0.09 = 0.84, matching direct calculation. After n = 20 steps the deviation is 0.25 × 0.6^{20} ≈ 0.25 × 3.7 × 10^{−5} ≈ 9 × 10^{−6}: the starting point is forgotten to five decimal places. Burn-in for this chain is a handful of steps.

**Example 2 — Detailed balance by construction.** A target distribution over three states has unnormalized weights w = (1, 2, 3), so π = (1/6, 2/6, 3/6). A chain proposes moving to either of the other two states with probability 1/2 each, then accepts with probability min(1, w_{j}/w_{i}). From state 1 (w = 1), proposals to states 2 and 3 are always accepted, so T_{12} = T_{13} = 1/2. From state 3 (w = 3), a proposal to state 1 is accepted with probability 1/3, so T_{31} = (1/2)(1/3) = 1/6, and similarly T_{32} = (1/2)(2/3) = 1/3, with T_{33} = 1 − 1/6 − 1/3 = 1/2. Check detailed balance for the pair (1, 3): π_{1} T_{13} = (1/6)(1/2) = 1/12 and π_{3} T_{31} = (3/6)(1/6) = 1/12. They match, using only weight ratios.

**Example 3 — Flow balance as a check.** In the two-state chain at stationarity, consider 100000 steps. Expected visits: 75000 to A and 25000 to B. Expected A→B transitions: 75000 × 0.1 = 7500. Expected B→A transitions: 25000 × 0.3 = 7500. Equality is not a coincidence but the definition of equilibrium for this chain, and counting transitions in a simulation is a quick sanity check on both the code and the equilibration.

## Exercises

1. A two-state chain has T_{AB} = 0.2 and T_{BA} = 0.5 (with T_{AA} = 0.8, T_{BB} = 0.5). Find the stationary distribution.
2. For the chain of Exercise 1, starting from A, compute the probability of being in A after 2 steps directly, and state the second eigenvalue.
3. Show from detailed balance that π is stationary, writing the sum explicitly for a three-state chain.
4. A chain on states 1, 2, 3 only ever moves 1 → 2 → 3 → 1 deterministically. What is its stationary distribution? Why does the time average still converge, and which condition from the text is violated?
5. Target weights are w = (4, 1, 1). A symmetric proposal chooses either other state with probability 1/2, accepted with probability min(1, w_{j}/w_{i}). Compute T_{12} and T_{21} and verify detailed balance with π = (4/6, 1/6, 1/6).
6. A chain's deviation from stationarity decays as 0.99^{n}. How many steps reduce an initial deviation to 1 percent of its size? Compare with a decay factor of 0.9.

### Solutions

1. Flow balance: π_{A} × 0.2 = π_{B} × 0.5 with π_{A} + π_{B} = 1 gives π_{A} = 0.5/0.7 ≈ 0.714 and π_{B} ≈ 0.286.
2. P(A after 2) = 0.8 × 0.8 + 0.2 × 0.5 = 0.64 + 0.10 = 0.74. The second eigenvalue is 1 − 0.2 − 0.5 = 0.3, and indeed π_{2}(A) = 0.714 + 0.286 × 0.3^{2} ≈ 0.714 + 0.026 = 0.740.
3. (π T)_{j} = Σ_{i} π_{i} T_{ij} = Σ_{i} π_{j} T_{ji} by detailed balance applied term by term. Then Σ_{i} T_{ji} = 1 because row j of T sums to 1, so (π T)_{j} = π_{j} for each j: π is stationary.
4. The stationary distribution is uniform, π = (1/3, 1/3, 1/3), and time averages converge to it because the chain cycles through all states equally. But π_{n} itself never converges — it rotates forever — because the chain is periodic with period 3, violating aperiodicity. Time averages can still be valid, but convergence diagnostics based on π_{n} fail.
5. T_{12} = (1/2) min(1, 1/4) = 1/8 = 0.125. T_{21} = (1/2) min(1, 4/1) = 1/2. Check: π_{1} T_{12} = (4/6)(1/8) = 1/12 and π_{2} T_{21} = (1/6)(1/2) = 1/12. Detailed balance holds.
6. Solve 0.99^{n} = 0.01: n = ln(0.01)/ln(0.99) ≈ (−4.605)/(−0.01005) ≈ 458 steps. With factor 0.9, n = ln(0.01)/ln(0.9) ≈ 43.7, about 44 steps. A second eigenvalue near 1 is expensive: burn-in and correlation times both scale like 1/(1 − λ).

## Essay prompts

1. Detailed balance uses only ratios of probabilities, so the partition function cancels. Explain why this cancellation is the enabling fact of computational statistical mechanics, and what would be required to sample the Boltzmann distribution without it.
2. A Markov chain used for sampling is not a model of physical dynamics. Discuss the distinction, give an example where sampling dynamics and physical dynamics differ radically, and explain when the distinction would matter for interpreting results.
