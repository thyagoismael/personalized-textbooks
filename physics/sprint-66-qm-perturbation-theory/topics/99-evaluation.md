# Evaluation — PHYS-066 Perturbation Theory

Sprint UUID: 60e019e6-50f7-4f04-99ac-c66bc7b49dc4

This evaluation is the only part of the sprint fed back for grading and adaptation. The topics, practical project, and appendix are not graded. Answer all questions. Show working, units, and sign conventions where relevant. State assumptions, such as weak field against fine structure, when a formula needs them. A wrong answer with visible working is more useful than a blank: it shows exactly where the gap is. There are no solutions in this PDF. Submit your answers with the sprint UUID above, or scan the QR code on the cover, which encodes the same UUID, and attach it to your submission so the answers are matched to this sprint. Constants you may use: α = 1/137.036, a_0 = 5.29 × 10⁻¹¹ m, μ_B = 5.788 × 10⁻⁵ eV/T, μ_B/h = 13.996 GHz/T, h = 4.136 × 10⁻¹⁵ eV s, h c = 1240 eV nm, m c² = 511 keV, hydrogen E_n = −13.6 eV/n².

Work in order if you can; later questions assume earlier methods but not earlier numerical answers, so a mistake does not cascade unless you let it. Budget roughly two to three hours in one or two sittings, and record the actual time for the self-report. Use a calculator for arithmetic, not for symbolic steps: the graded skill is choosing the split, the basis, and the order, then executing cleanly. If a result looks absurd, a shift larger than the level spacing, a splitting with the wrong sign, a field stronger than the atomic field, say so in the answer and state which check caught it. Detecting your own error is evidence of the judgement this sprint teaches, and it is credited as such. Where a question asks for a regime decision, the ratio you computed is part of the answer, not decoration.

## Calculation questions

1. A particle in a 1 nm box has E_1⁰ = 0.376 eV. A perturbation H' = V_0 for x > a/2, zero otherwise, with V_0 = 0.030 eV, is applied. Compute E_1 and E_2 to first order, the gap E_2 − E_1 before and after, and the ratio of shift to gap. State whether first order is trustworthy and what you would expect second order to add, in sign and rough size.
2. Infinite well width a, perturbation H' = α δ(x − a/3). Compute E_1¹, E_2¹, and E_3¹ in terms of α and a. One of them is zero; explain by nodes, not by arithmetic.
3. Harmonic oscillator, frequency ω_0, perturbation H' = b x⁴. Given ⟨x⁴⟩_0 = 3[(h/(2π))/(2 m ω_0)]², write the ground-state first-order shift and the units of b. Then H' is replaced by c x. Show the first-order shift vanishes and compute the second-order shift from the sum over states, stating which intermediate states contribute.
4. Two levels at 0 and Δ = 0.80 eV are coupled by V = 0.16 eV. Compute both levels to second order in perturbation theory and exactly by diagonalizing the 2 × 2 matrix. Give the percentage error of the perturbative lower level and the coupling-to-gap ratio. At what V would you refuse perturbation theory for a 1 percent design tolerance?
5. A ground state couples to excited states at gaps 4.0, 6.0, and 9.0 eV with matrix elements 0.20, 0.10, and 0.10 eV. Compute E_0² term by term. What fraction comes from the nearest level? State the sign and the physical name of the effect.
6. Degenerate states |a⟩, |b⟩ have secular matrix W = [[0.040, 0.030], [0.030, −0.020]] eV. Find both first-order shifts, the splitting, and the good states up to normalization. Compare with the naive shifts 0.040 and −0.020 eV and explain the difference in one sentence.
7. Two levels are split by Δ = 0.002 eV in H_0 and coupled by V = 0.020 eV. Decide the correct treatment, compute the true splitting by diagonalization, and state the mixing character of the eigenstates. Repeat the decision, not the full algebra, for Δ = 0.20 eV, V = 0.020 eV.
8. Hydrogen n = 2 fine structure: use E_fs¹ = (E_n α²/n)[1/(j + 1/2) − 3/(4n)] to compute shifts for j = 1/2 and j = 3/2, the splitting in eV and GHz, and name the states at each level, including how many m_j states each holds.
9. Audit question 8 for 2P_1/2 term by term: compute the relativistic correction and the spin-orbit correction from the Topic 5 formulas, state the Darwin term, and show the sum matches. Explain why 2S_1/2, with different ingredients, lands at the same total, and name the measured effect that breaks the degeneracy, with its size in MHz and eV.
10. Hydrogen in an electric field E = 3.0 × 10⁵ V/m. Compute the n = 2 linear Stark shifts in eV, the total spread in GHz, and the ground-state quadratic shift in eV. Compare the Stark spread with fine splitting and state which diagonalization order applies. At what field would the linear shift equal the Lamb shift?
11. Hydrogen 2P_3/2 in a magnetic field B = 0.10 T, weak-field regime. Compute g_J from the Landé formula, list m_J values and shifts in eV, and give the adjacent-component spacing in GHz. State the crossover field to Paschen-Back for n = 2 and justify the weak-field assumption numerically.
12. A spectral line at 656.3 nm shows Zeeman components separated by 0.010 nm. Assuming normal triplet splitting μ_B B, find B in tesla. Then a level is found to split into 6 components with spacing 11.2 GHz at B = 1.0 T. Find j and g_J, and suggest l, j values consistent with them.

## Essay questions

1. "Small means small against the gap." Develop this into a complete criterion for trusting perturbation theory, covering nondegenerate, degenerate, and near-degenerate cases, with one numerical example of each from this sprint. End with the diagnostic you would run before any perturbation calculation in engineering practice.
2. Explain the linear Stark effect of hydrogen n = 2 from degeneracy, parity, and good states, and why the ground state and most other atoms respond only quadratically. Include the role of fine structure and the Lamb shift at low fields, with crossover numbers.
3. Fine structure, Lamb shift, hyperfine structure: describe the hierarchy of atomic corrections, the small parameter at each layer, and what each layer's discovery or measurement forced physics to add. Why does precise disagreement at a small scale matter more than rough agreement at a large one?
4. Compare weak-field Zeeman, Paschen-Back, and the Stark regimes as instances of one pattern: two competing perturbations. State the general rule for diagonalization order, one case where neither order works cleanly, and what you do then.

## Self-report

Answer briefly and honestly. This section is not graded for correctness. It is used to adapt the next sprint.

1. Which topic was hardest, and at what exact step did you get stuck, if anywhere?
2. Which formulas can you now write from memory without looking: first-order energy, first-order state mixing, second-order energy, secular matrix eigenvalues, combined fine-structure formula, Stark shifts ±3 e a_0 E, Zeeman shift μ_B g_J m_J B, Landé g_J? Mark each as solid, shaky, or absent.
3. Did sign conventions or basis choice cause errors? If so, in which topic, and what check would have prevented it?
4. How long did the sprint take, in how many sittings, and was the topic size right?
5. What is one thing in this sprint you still do not believe or do not understand, stated as sharply as you can?
