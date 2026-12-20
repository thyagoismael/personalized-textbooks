# Evaluation — PHYS-037 Microstates, Macrostates, and Entropy

Answer all questions. Show your working: setup, formula, substitution, result with units, and one check (units, magnitude, symmetry, or limiting case). A correct number with no working earns partial credit at most. Constants: k = 1.381 × 10⁻²³ J/K, R = 8.314 J/(mol·K), N_A = 6.022 × 10²³ /mol, ln 2 = 0.693, ln 3 = 1.099. You may use Stirling's approximation ln(N!) ≈ N ln N − N and ln W(n) ≈ N ln N − n ln n − (N−n) ln(N−n) for large N. This evaluation is the only part fed back into the system; it is a measurement, not a verdict. Partial mastery is normal data.

## Calculation questions

1. Six labelled coins are tossed. Tabulate W(n) for n = 0 to 6 heads, verify the sum, and find P(3 heads) and P(6 heads).
2. An Einstein solid has N = 5 oscillators and q = 5 energy units. Compute W from stars and bars. Repeat for q = 0 and q = 1, and state the physical meaning of W(q = 0).
3. Two spin systems, each N = 10, share a fixed total of 10 up spins. Compute total multiplicity for splits (5,5), (2,8), and (0,10), and the probability of the (5,5) split given that the sum over all splits is C(20,10) = 184,756.
4. For N = 10,000 coins, find the mean number of heads, the standard deviation σ, and the relative fluctuation. Estimate ln W for the balanced macrostate and the fraction of all microstates it contains.
5. A two-state system has N = 1000 spins with step ε = 2.0 × 10⁻²³ J, and n = 250 up. Compute its energy U, estimate ln W, and compute S in J/K. State whether its temperature is positive or negative, with reasoning.
6. One mole of ideal gas free-expands from V to 5V in an insulated rigid container. Compute ΔS by counting and by the thermodynamic formula. Write the probability ratio for spontaneous recompression as exp(x) and give x.
7. A system goes from multiplicity W₁ = 10⁸⁰ to W₂ = 10¹¹⁰. Compute ΔS in J/K. A second system has ΔS = 2.0 J/K; by what factor, in exp(x) form, does its multiplicity change? Give x for both.
8. An Einstein solid has ε = 1.0 × 10⁻²¹ J and q = N. Compute its temperature from 1/T = (k/ε) ln(1 + N/q). Repeat for q = 9N, and check the second result against the high-energy limit U = NkT.
9. A spin system has ε = 1.85 × 10⁻²³ J and n = 3N/4 up. Compute its temperature using 1/T = (k/ε) ln((N−n)/n). State the direction of heat flow when it contacts a body at 300 K, and why.
10. Heat 2000 J flows from a reservoir at 600 K to one at 300 K. Compute ΔS of each reservoir, total ΔS, and the forward-to-reverse probability ratio in exp(x) form.
11. One mole of gas A and one mole of gas B, each in volume V at 300 K, mix into 2V. Compute ΔS_mix and the minimum work to separate them at 300 K. Then state ΔS if both sides contain gas A at the same temperature and density, and justify in one sentence.
12. Compute the Landauer minimum heat to erase one bit at 300 K, and to erase 10¹⁵ bits at 300 K. Convert an entropy change of 5.76 J/K into bits using S = k ln 2 × H.

## Essay questions

1. Define microstate, macrostate, and multiplicity. State the fundamental assumption for an isolated system, derive P(macrostate) proportional to W from it, and explain equilibrium as a band of macrostates rather than a single macrostate, including how the band width scales with N.
2. Derive why entropy must be proportional to ln W from additivity, state what fixes the constant k, and verify S = k ln W against one thermodynamic result with numbers. Then dismantle "entropy is disorder" with one case where the slogan misleads.
3. Define temperature by 1/T = dS/dU. Derive, from maximising total entropy, why two systems in contact equalise T and why heat flows from hot to cold. Explain negative temperature, its hotness ordering, and one real system where it occurs.
4. "The second law is absolute, so entropy can never decrease." Refute and refine this using exp(ΔS/k), small-system fluctuations, and macroscopic suppression. Include where the arrow of time comes from, what is assumed, and what remains open. Then explain how Landauer's principle stops a Maxwell demon from exploiting fluctuations for free.

## Self-report

Answer briefly and honestly; this guides the next sprint and is not graded for correctness.

- Which topic (1–8) was hardest, and what exactly was hard: the concept, the combinatorics, the logarithms, or knowing which formula applies?
- Which calculation question took longest, and where did you get stuck, if anywhere?
- Rate your confidence from 1 (guessing) to 5 (could teach it) for: multiplicity counting; sharpness and fluctuations; S = k ln W; temperature as a slope; mixing and information.
- Did any misconception box describe an error you actually held at the start? Which one?
- How long did the sprint take you, roughly, and were the topic sizes right for one sitting each?
