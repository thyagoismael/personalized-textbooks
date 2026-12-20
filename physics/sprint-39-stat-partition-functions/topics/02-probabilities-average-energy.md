# Topic 2 — Probabilities and Average Energy from Z

A gas thermometer, a resistor's thermal noise, a chemical reaction rate: each depends not on one microscopic state but on the average over all states the system visits. A molecule in air at 300 K does not have energy (3/2)kT at every instant; it collides billions of times per second and its energy fluctuates wildly. What we measure is the average. This topic extracts probabilities and averages from Z, and shows that the average energy is not an extra assumption but a derivative of ln Z. That derivative trick — differentiate the sum to bring down the quantity you want averaged — recurs throughout the sprint.

## Probabilities: Boltzmann factor divided by Z

In the canonical ensemble, the probability of microstate s is

p_s = exp(−βE_s) / Z.

Z is exactly the normalisation that makes Σ_s p_s = 1. For an energy level i with degeneracy g_i, the total probability of that level is P_i = g_i exp(−βE_i)/Z. The ratio of probabilities of two microstates is exp(−β(E_s − E_r)): Z cancels, recovering the Boltzmann distribution of the previous sprint. Z earns its keep when absolute probabilities or averages are needed, not only ratios.

Read the formula physically. Temperature sets the price of energy: each extra kT of energy costs a factor e⁻¹ = 0.37 in probability, per microstate. Degeneracy fights back: g_i microstates at that energy multiply the probability by g_i. Equilibrium is the truce between these two. At 300 K, kT = 0.0259 eV, so a state 0.10 eV up is suppressed per microstate by exp(−3.87) = 0.021. That is why thermal excitation across a 1 eV semiconductor band gap is negligible (exp(−39) ≈ 10⁻¹⁷) while excitation across 0.025 eV rotational spacings in a gas is routine. Whenever someone claims a thermal process overcomes an energy barrier, compute ΔE/kT first; if it exceeds about 30, the process does not happen thermally on human timescales without help.

## Averages and the derivative trick

The average (mean) energy is ⟨E⟩ = Σ_s p_s E_s = (1/Z) Σ_s E_s exp(−βE_s). Note that differentiating Z with respect to β brings down a factor −E_s from each term: ∂Z/∂β = Σ_s (−E_s) exp(−βE_s). Therefore

⟨E⟩ = −(1/Z) ∂Z/∂β = −∂(ln Z)/∂β.

This ⟨E⟩ is the internal energy U of thermodynamics, for the canonical system. Topic 4 develops it; here note the method. The same trick gives other averages: if a quantity A appears in the energy as −hA for some external parameter h (a magnetic field coupling to magnetisation, for example), then ⟨A⟩ = (1/β) ∂(ln Z)/∂h. Derivatives of ln Z are averages. This is why Z is called a generating function: differentiate it in the right direction and the observable you want falls out.

Averages of functions work the same way: ⟨E²⟩ = Σ p_s E_s². The spread of energy around its mean is measured by the **variance**, Var(E) = ⟨E²⟩ − ⟨E⟩², and its square root is the standard deviation, the typical fluctuation. Differentiating twice gives Var(E) = ∂²(ln Z)/∂β². Topic 4 connects this variance to heat capacity: a system whose energy fluctuates a lot also soaks up a lot of heat per degree. For a macroscopic system the relative fluctuation √Var(E)/⟨E⟩ scales as 1/√N: for N = 100 it is about 10%, for N = 10⁴ about 1%, for a mole about 10⁻¹². That is why thermodynamics, which speaks of *the* energy of a gas, works at all: the average is overwhelmingly sharp, even though each molecule fluctuates.

## Most probable is not the same as average

For a single small system the distribution p_s is broad and skewed, and its peak (most probable state) can sit far from its mean. A two-level system at βε = 1 has ground probability 0.731 and excited probability 0.269; the most probable state is the ground state, energy 0, but the average energy is 0.269ε. Neither number is wrong; they answer different questions. For N independent copies, the total energy distribution sharpens around N⟨E⟩ and the distinction fades. Confusing mode with mean is a standard error in reading thermal data from small systems — nanoparticles, single molecules, nanoscale devices — where fluctuations are the signal, not noise.

Also distinguish average of a ratio from ratio of averages, and ⟨exp(−βE)⟩-type quantities from exp(−β⟨E⟩). Exponentials punish sloppiness: because exp is convex, ⟨e^X⟩ ≥ e^⟨X⟩ always. In practice: compute probabilities first, then average the quantity you actually want, with those probabilities. Do not average first and insert the average into a nonlinear formula unless N is large enough that fluctuations are negligible — and then say so.

> **Misconception:** "At temperature T every particle has energy of order kT, so states above a few kT are empty." The distribution has a tail. A state at 5kT has probability per microstate e⁻⁵ = 0.0067 relative to ground — small, not zero, and multiplied by a large degeneracy or a mole of particles it is a large absolute number. Evaporation, chemical reactions, and thermionic emission all live in that tail: only the fastest molecules escape a liquid, yet the liquid dries.

> **Misconception:** "The average energy is the energy of the most probable microstate." For small systems these differ, as the two-level example shows. They merge only when N is large and the distribution is sharp.

## Worked checks

**Check 1 — two-level probabilities and mean.** Levels 0, ε, βε = 1: Z = 1.368, p₀ = 0.731, p₁ = 0.269, ⟨E⟩ = 0.269ε. Derivative check: ln Z = ln(1 + e^(−βε)), −∂ln Z/∂β = ε e^(−βε)/(1 + e^(−βε)) = ε × 0.269. Matches. Limit βε → 0: p₁ → 0.5, ⟨E⟩ → ε/2, equal populations. Limit βε → ∞: p₁ → 0, ⟨E⟩ → 0. Both sensible.

**Check 2 — the impurity from Topic 1.** ΔE = 0.10 eV at 300 K: βΔE = 0.10/0.0259 = 3.87, excited probability = e^(−3.87)/(1 + e^(−3.87)) = 0.0209/1.0209 ≈ 0.020. Two percent of such impurities are excited at any moment. At 600 K, kT doubles, βΔE = 1.93, probability rises to 0.127. A factor six from doubling T: exponentials are sensitive, which is why semiconductor device behaviour drifts strongly with temperature.

**Check 3 — fluctuation size.** Two-level system, βε = 1: ⟨E²⟩ = 0.269ε², ⟨E⟩² = 0.0724ε², Var = 0.197ε², standard deviation 0.44ε, larger than the mean 0.27ε. One two-level system is all fluctuation. For 10⁴ independent copies, total mean 2690ε, total standard deviation √10⁴ × 0.44ε = 44ε, relative fluctuation 44/2690 = 1.6%. Sharpness emerges from numbers, exactly as 1/√N scaling promises.

## Calculation exercises

1. Levels 0, ε, 2ε, βε = 1 (Z = 1.503). Compute p₀, p₁, p₂ and ⟨E⟩/ε.
2. A state lies 0.20 eV above ground. Compute its probability relative to ground per microstate at 300 K and at 1000 K (kT = 0.0862 eV at 1000 K).
3. Two-level system, βε = 0.5. Compute p₁ and ⟨E⟩/ε. Repeat for βε = 2 and compare.
4. Ground degeneracy 1 at 0, excited degeneracy 5 at ε, βε = 2. Compute the total excited probability.
5. Using ⟨E⟩ = −∂ln Z/∂β, derive ⟨E⟩ for Z = 1 + 2e^(−βε) and evaluate ⟨E⟩/ε at βε = 1.
6. A system has p = 0.9 at E = 0 and p = 0.1 at E = 10kT. Compute ⟨E⟩ and the standard deviation, in units of kT. Comment on mode versus mean.
7. Estimate the relative energy fluctuation of a system of N = 10⁶ independent particles, and of N = 25. Use 1/√N scaling.
8. A reaction barrier is 1.0 eV. Compute exp(−ΔE/kT) at 300 K and state, in one sentence, what this implies for the thermal reaction rate without a catalyst or heating.

## Essay prompts

1. Explain to a shopkeeper why a puddle evaporates even though the average molecule lacks the energy to escape. Where does the energy of the escaping molecules come from, and what happens to the puddle's temperature?
2. "Averages are enough; fluctuations are just measurement noise." Attack this using a small system of your choice. When do fluctuations become the phenomenon itself?
3. Why does differentiating ln Z give an average? Explain the mechanism in words, then say what second derivative gives and why that pairing is physically reasonable.

## Solutions

1. p₀ = 1/1.503 = 0.665, p₁ = 0.368/1.503 = 0.245, p₂ = 0.135/1.503 = 0.090. ⟨E⟩/ε = 0.245 + 2(0.090) = 0.425. Probabilities sum to 1.000, check passes.
2. At 300 K: exp(−0.20/0.0259) = exp(−7.72) = 4.4 × 10⁻⁴. At 1000 K: exp(−0.20/0.0862) = exp(−2.32) = 0.098. Heating by 3.3× raised the relative population by over 200×.
3. βε = 0.5: p₁ = e^(−0.5)/(1 + e^(−0.5)) = 0.607/1.607 = 0.378, ⟨E⟩ = 0.378ε. βε = 2: p₁ = 0.135/1.135 = 0.119, ⟨E⟩ = 0.119ε. Cooling (larger βε) empties the excited state.
4. Z = 1 + 5e⁻² = 1 + 0.677 = 1.677. Excited probability 0.677/1.677 = 0.404. Degeneracy nearly cancels a 2kT penalty.
5. ln Z = ln(1 + 2e^(−βε)); −∂ln Z/∂β = 2εe^(−βε)/(1 + 2e^(−βε)). At βε = 1: 2(0.368)/(1.736) = 0.424ε. Direct averaging: P₁ = 0.736/1.736 = 0.424, same.
6. ⟨E⟩ = 0.1 × 10kT = 1.0kT. ⟨E²⟩ = 0.1 × 100 = 10 (kT)². Var = 10 − 1 = 9, standard deviation 3kT. Mode is 0, mean is 1kT, spread is 3kT: the mean describes no typical instant; it is a long-run average over rare big events.
7. N = 10⁶: 1/√N = 0.001, i.e. 0.1%. N = 25: 20%. Small systems fluctuate at the tens-of-percent level; macroscopic ones do not.
8. exp(−1.0/0.0259) = exp(−38.6) ≈ 1.7 × 10⁻¹⁷. Essentially no molecule crosses thermally at 300 K; the reaction needs heating, a catalyst lowering the barrier, or a non-thermal energy source.

## Summary

Probabilities are p_s = exp(−βE_s)/Z, with degeneracy multiplying level probabilities; each kT of extra energy costs a factor e⁻¹ per microstate, but the tail is never zero. Averages come from derivatives: ⟨E⟩ = −∂ln Z/∂β, and the variance from the second derivative, with relative fluctuations shrinking as 1/√N. You can now compute populations, mean energies, and fluctuation sizes for small level schemes and judge thermal accessibility by ΔE/kT. Forward: Topic 3 identifies −kT ln Z as the Helmholtz free energy, connecting Z to work, pressure, and entropy.
