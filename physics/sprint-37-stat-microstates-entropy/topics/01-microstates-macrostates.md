# Topic 1 — Microstates and Macrostates: What Counting Means

Shake a box with four coins in it and look only at how many show heads. You might get two heads. That answer, "two heads", is not the full physical state. It could be coins 1 and 2 up, or 1 and 3, or 2 and 4, and so on. Your eyes, a thermometer, and a pressure gauge all do the same kind of coarse reporting: they give a few summary numbers and hide an enormous number of detailed arrangements underneath. Statistical mechanics is the disciplined accounting of that hiding. This sprint rebuilds entropy, temperature, and irreversibility from counting those arrangements. Nothing here replaces the thermodynamics of the previous sprints; it explains why those rules work.

A **microstate** is one complete microscopic specification of a system, at whatever level of detail the model uses. For four labelled coins, H T T H is one microstate and T H H T is another. For a gas, a classical microstate would list the position and velocity of every molecule; a quantum microstate would list the quantum state of every particle. A **macrostate** is the coarse description fixed by macroscopic variables: for the coins, the number of heads; for a gas, quantities such as internal energy U, volume V, and particle number N, from which pressure and temperature follow. Many microstates usually correspond to one macrostate. The number of microstates compatible with a given macrostate is its **multiplicity**, written W in this sprint. Some books write Omega for the same count. The letter does not matter; the count does.

The central working assumption is the **fundamental assumption of statistical mechanics**: for an isolated system in equilibrium, every accessible microstate is equally likely. "Accessible" means compatible with the fixed macroscopic constraints, for example fixed total energy, volume, and particle number. "Isolated" matters. A system exchanging energy with a hot reservoir is not choosing among its own microstates with equal weights, because giving energy to the reservoir changes the reservoir's count too; Topic 6 and the next sprint handle that. For an isolated system, equal probability is not proved from pure logic. It is a postulate, justified because its consequences match experiment extremely well, and because chaotic dynamics makes a system wander through its accessible microstates without favouring particular ones over long times.

If every accessible microstate is equally likely, probability becomes counting. The probability of a macrostate is proportional to its multiplicity:

$$P(\text{macrostate}) = W(\text{macrostate}) / W(\text{total accessible})$$

That one line is the engine of the whole sprint. A macrostate is not probable because nature prefers it, aims at it, or finds it tidy. It is probable because there are more microscopic ways to realise it. Equilibrium, in this language, is simply the macrostate, or narrow band of macrostates, with overwhelmingly the largest multiplicity under the constraints. When a system is released from a constraint — a partition removed, two blocks put in thermal contact — it moves toward macrostates of larger W because almost all the accessible microstates lie there.

Make the coin example exact. Four labelled coins have 2⁴ = 16 microstates in total, from HHHH to TTTT. Group them by number of heads n. There is 1 microstate with n = 4, 4 with n = 3, 6 with n = 2, 4 with n = 1, and 1 with n = 0. The multiplicities are 1, 4, 6, 4, 1, summing to 16. If the coins are fair and independent, P(n = 2) = 6/16 = 0.375, while P(n = 4) = 1/16 = 0.0625. Two heads is six times as likely as four heads, for no deeper reason than that six arrangements produce it and only one produces the other. Already the pattern is visible: balanced macrostates have larger multiplicity than lopsided ones. Topic 4 shows how brutally this pattern sharpens as N grows from 4 to 10²³.

A gas example shows why the counting must be handled with logarithms later. Take N molecules in a box, and crudely divide the box into left and right halves. A microstate, at this crude level, says which side each molecule is on. There are 2^N such assignments. The macrostate "all molecules on the left" has W = 1. The macrostate "half on each side" has W equal to the number of ways to choose which N/2 molecules go left, which for N = 100 is already about 1.0 × 10²⁹. Nobody put a force in the box pushing molecules to spread out. Spreading wins by counting. Remove a partition that held gas in the left half and the gas fills the box, not because a molecule wants room, but because the filled-box macrostate owns almost every accessible microstate.

Two cautions keep the model honest. First, microstate counting depends on the model and on the resolution of the description. Coins have 16 microstates; a real coin also has position, rotation, and thermal vibration, so its full microstate count is vastly larger. Statistical mechanics counts the degrees of freedom that matter for the question, with quantum mechanics eventually fixing the correct counting for real matter. Second, identical particles need care: swapping two identical gas molecules does not create a new physical microstate, a correction that matters for absolute entropy and returns in later sprints. For coins, spins on fixed lattice sites, and molecules distinguished by position in a crude left/right model, labelled counting is the right starting point.

> **Misconception:** "The most probable macrostate is the one nature prefers, so a system in a less probable macrostate is being pushed by a force toward equilibrium." There is usually no such directed force on each particle. Molecules bounce according to ordinary mechanics. The drift toward equilibrium is a counting effect: random microscopic motion lands in high-multiplicity macrostates far more often than low-multiplicity ones, simply because there are more of them. Calling it a preference adds a purpose that the physics does not contain.

> **Misconception:** "A macrostate and a microstate are just two words for the state, one vague and one precise, so probability is only about our ignorance." Ignorance is part of it — the macrostate is what we measure and control — but the multiplicity ratio predicts measurable things: fluctuations, equilibrium densities, heat capacities, and the direction of spontaneous change. A purely verbal distinction would predict none of those numbers.

## Worked checks

**Check 1 — four coins.** Multiplicities by heads: W(4) = 1, W(3) = 4, W(2) = 6, W(1) = 4, W(0) = 1. Sum = 16 = 2⁴, as required. P(2 heads) = 6/16 = 37.5%. Check: the distribution is symmetric under swapping heads and tails, and 1, 4, 6, 4, 1 is symmetric. Good.

**Check 2 — ten coins.** Total microstates 2¹⁰ = 1024. W(5 heads) = 252 (Topic 2 derives this), so P(5) = 252/1024 = 24.6%. W(10) = 1, so P(all heads) = 0.098%. The balanced macrostate is 252 times as probable as the extreme one. Note P(5) itself is not near 100%; with only ten coins, fluctuations are large. That changes with N, which is Topic 4.

**Check 3 — gas in two halves, N = 20.** Total assignments 2²⁰ = 1,048,576. W(10 left, 10 right) = 184,756, probability 17.6%. W(all 20 left) = 1, probability about 9.5 × 10⁻⁷. Even with only twenty molecules, the all-left macrostate is already a one-in-a-million accident. With N = 100, P(all left) = 2⁻¹⁰⁰, about 7.9 × 10⁻³¹. Irreversibility is this number wearing a macroscopic costume; Topic 7 makes that precise.

**Check 4 — what is fixed, what varies.** A sealed, insulated, rigid box of gas has fixed U, V, N. Its macrostate is fixed by those three numbers, yet its microstate changes constantly as molecules move and collide. Temperature and pressure are properties of the macrostate, stable precisely because they average over the wandering microstates. If T and p jumped every time a molecule moved, thermometers would be useless. They are stable because the overwhelming majority of accessible microstates share nearly the same macroscopic properties.

## Calculation exercises

1. Three labelled coins are tossed. List the multiplicities W(n) for n = 0, 1, 2, 3 heads, check the sum, and find P(2 heads).
2. Five labelled coins: total microstates, W(5), W(3), and P(3 heads). You may count by hand or guess the pattern from Topic 2's formula if you peek.
3. A box holds N = 6 molecules, each equally likely to be in the left or right half, independently. Find W(3 left) and P(3 left), and P(all 6 left).
4. For N = 10 molecules in two halves, W(5 left) = 252 and W(9 left) = 10. Find both probabilities and their ratio. State in one sentence what the ratio means physically.
5. A macrostate A has W = 3.0 × 10²⁰ microstates and macrostate B has W = 6.0 × 10²³, and these are the only two accessible macrostates. Find P(A) and P(B). Which one will you essentially always observe?
6. An isolated system can be in macrostate X with W = 10⁵⁰ or macrostate Y with W = 10⁵⁰ + 10⁴⁰. Estimate P(Y) − P(X). Is the difference observable? What does this tell you about macrostates that differ only slightly in W?
7. Four coins are tossed 1600 times. About how many times do you expect exactly 2 heads, and about how many times 4 heads? Use Check 1.
8. A gas of N = 30 molecules starts in the left half. After the partition is removed, estimate the probability that a later snapshot finds all 30 back on the left. Compare with N = 100 from Check 3.

## Essay prompts

1. Explain microstate, macrostate, and multiplicity to a shopkeeper using the four coins, then say what changes when the "coins" are 10²³ molecules. Where does the analogy break?
2. "Equilibrium is where the system wants to be." Rewrite this sentence so it is physically correct, and explain what your version predicts that the original does not.
3. The fundamental assumption says accessible microstates of an isolated system are equally likely. What would go wrong with the coin and gas predictions if some microstates were secretly favoured? How could experiment detect that?

## Solutions

1. W(0) = 1, W(1) = 3, W(2) = 3, W(3) = 1. Sum = 8 = 2³. P(2) = 3/8 = 37.5%.
2. Total 2⁵ = 32. W(5) = 1. W(3) = 10 (choose which 3 of 5 are heads). P(3) = 10/32 = 31.25%.
3. Total 2⁶ = 64. W(3 left) = 20, P = 20/64 = 31.25%. P(all left) = 1/64 = 1.56%.
4. Total 1024. P(5) = 252/1024 = 24.6%. P(9) = 10/1024 = 0.98%. Ratio = 25.2. The balanced split is about 25 times as likely as the 9–1 split, purely by counting.
5. Total W = 6.003 × 10²³ approx. P(B) = 6.0 × 10²³ / 6.003 × 10²³ = 0.9995, P(A) = 0.0005. You will essentially always observe B; A appears about once in 2000 independent samples.
6. P(Y) − P(X) is about 10⁴⁰/(2 × 10⁵⁰) = 5 × 10⁻¹¹, utterly unobservable. Macrostates whose multiplicities differ by a tiny relative amount are, for practical purposes, equally probable; only large ratios of W matter. This is why logarithms of W, not W itself, become the useful quantity in Topic 5.
7. Expected 2-heads count: 1600 × 6/16 = 600. Expected 4-heads count: 1600 × 1/16 = 100. Actual counts fluctuate around these by roughly the square root of the count.
8. P = 2⁻³⁰ = 9.3 × 10⁻¹⁰, about one in a billion snapshots. For N = 100 it is 7.9 × 10⁻³¹. Each added molecule halves the return probability; macroscopic N makes return not merely unlikely but unobservable on any human timescale.

## Summary

A microstate is one complete microscopic arrangement; a macrostate is the coarse description fixed by variables such as U, V, N; multiplicity W counts the microstates realising a macrostate. For an isolated system, accessible microstates are taken as equally likely, so macrostate probability is proportional to W. Balanced macrostates dominate because they have the most realisations, not because of any purpose or directed force. You can now compute small multiplicities, convert them to probabilities, and say precisely what equilibrium means in counting language. Forward: Topic 2 gives the combinatorics to compute W for large systems without listing microstates.
