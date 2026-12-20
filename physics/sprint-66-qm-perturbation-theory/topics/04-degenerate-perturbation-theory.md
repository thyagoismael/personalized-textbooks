# Topic 4 — Degenerate Perturbation Theory: Choosing the Right States First

Hydrogen n = 2 contains four states with the same unperturbed energy: 2s and three 2p states, ignoring spin. Apply a weak electric field. Topic 2's formula divides by E_n⁰ − E_m⁰ = 0 and explodes. The physics does not explode. The field splits the four states by amounts proportional to the field. **Degenerate perturbation theory** is the repair: within a degenerate set, diagonalize the perturbation first, then perturb. Order of operations is everything.

## Why degeneracy breaks the naive formulas

If two states share E⁰, any combination of them is also an eigenstate of H_0 with the same energy. H_0 alone does not prefer one combination over another. An arbitrarily weak H' does prefer: it selects the combinations that diagonalize H' inside the degenerate set, and splits their energies at first order. The mixing is not small. It is total, order one, however weak H' is, because there is no gap resisting it. Topic 1's criterion said exactly this: coupling over gap, gap zero, mixing uncontrolled. The cure is to find the preferred combinations, called **good states**, before applying any formula with denominators.

Analogy: two identical pendulums coupled by a weak spring. The normal modes are in-phase and out-of-phase combinations, split in frequency, however weak the spring. Describing the motion as "pendulum A slightly perturbed" fails at any coupling strength. Degenerate perturbation theory is normal-mode analysis for quantum states.

## The method: secular matrix and its eigenvalues

Let the degenerate set be states |a⟩, |b⟩, … all with energy E⁰. Form the **secular matrix**, the matrix of H' restricted to this set: W_ij = ⟨i|H'|j⟩. Diagonalize W. Its eigenvalues are the first-order energy corrections E¹. Its eigenvectors are the good states, the correct zeroth-order combinations. Then, and only then, corrections involving states outside the set can be computed with Topic 2 and 3 formulas, using good states and nonzero denominators.

For two degenerate states the algebra is short. With W = [[W_aa, W_ab], [W_ba, W_bb]]:

$$ E¹ = (W_aa + W_bb)/2 ± √[ ((W_aa − W_bb)/2)² + |W_ab|² ] $$

If W_ab = 0 and W_aa ≠ W_bb, the original states were already good, and shifts are W_aa and W_bb. If W_aa = W_bb = 0 but W_ab ≠ 0, shifts are ±|W_ab| and good states are (|a⟩ ± |b⟩)/√2, maximal mixtures. The splitting is 2|W_ab|, first order in the perturbation, however small. This is the Stark splitting of hydrogen n = 2, Topic 7, in miniature.

Symmetry often diagonalizes W for free. If a symmetry of the full problem, parity, angular momentum about an axis, distinguishes the degenerate states, and H' respects that symmetry, then W is already diagonal in the symmetry-labelled basis. Choosing basis states with good quantum numbers for every symmetry H' respects is the professional habit. It converts a matrix diagonalization into reading off diagonal elements.

## Near-degeneracy: the practical middle ground

Exact degeneracy is an idealization. Real spectra have near-degenerate levels: split by a little, coupled by a comparable amount. The rule: if the unperturbed splitting is much larger than the coupling, use nondegenerate theory. If much smaller, treat as degenerate. If comparable, put both states in the secular matrix together with their unperturbed splitting on the diagonal, and diagonalize the small matrix exactly. This **quasi-degenerate** approach, a small exact diagonalization inside a perturbative treatment of everything else, is how much of real spectroscopy is actually computed. The Practical Project makes you watch the crossover numerically.

Hydrogen fine structure is the cautionary example. The n = 2 states are degenerate in H_0, but the fine-structure perturbation respects total angular momentum j. In the |n l j m_j⟩ basis, W is diagonal. In the |n l m_l m_s⟩ basis, it is not. Same physics, one basis trivial, one basis a matrix problem. Basis choice is not bookkeeping. It is the calculation.

## What degeneracy lifting tells you

When a perturbation lifts a degeneracy, it reveals what symmetry caused it. Hydrogen's n = 2 degeneracy between 2s and 2p is an accident of the pure 1/r potential, not a general rotational symmetry. An electric field splits it linearly, Topic 7. A magnetic field splits m states, Topic 8. Fine structure splits j states, Topic 5. Each splitting pattern is a fingerprint of the perturbation. Spectroscopists read unknown fields and couplings from splitting patterns exactly this way. Conversely, a degeneracy that survives a perturbation tells you a symmetry survives: m_j = ±1/2 states stay degenerate in an electric field because time-reversal symmetry protects them.

> **Misconception:** "Degenerate perturbation theory is a rare special case for textbook hydrogen." Wrong. Degeneracy is the norm: rotational symmetry guarantees m-degeneracy, identical atoms guarantee exchange degeneracy, crystals guarantee band degeneracies. Any symmetric system has degenerate levels, and every perturbation that breaks the symmetry must be handled this way. The nondegenerate formulas are the special case.

## Worked examples

**Example 1 — two-state splitting.** Degenerate states |a⟩, |b⟩, H' matrix elements W_aa = W_bb = 0, W_ab = 0.050 eV. Shifts: ±0.050 eV. Splitting 0.100 eV. Good states (|a⟩ ± |b⟩)/√2. Check the limit: halve the coupling and the splitting halves, but the good states do not change at all. Maximal mixing at any nonzero coupling. That is degeneracy in one line.

**Example 2 — diagonal plus coupling.** W_aa = 0.030 eV, W_bb = −0.010 eV, W_ab = 0.020 eV. Mean: 0.010 eV. Half-difference: 0.020 eV. Root: √(0.020² + 0.020²) = 0.0283 eV. Shifts: 0.0383 and −0.0183 eV. Compare naive nondegenerate reading, shifts 0.030 and −0.010: coupling widened the gap from 0.040 to 0.0566 eV. Level repulsion again, now inside the degenerate set.

**Example 3 — square well degeneracy.** Particle in a 2D square box, side a. Energies proportional to n_x² + n_y². States (1,2) and (2,1) are degenerate. Perturbation H' = V_0, constant over the half x > a/2. Diagonal elements: each state has half its probability there, so W_aa = W_bb = V_0/2. Off-diagonal: ⟨1,2|H'|2,1⟩ factorizes into an x integral times a y integral. The y integral ⟨2|1⟩ over the full width is zero. So W_ab = 0. Shifts both V_0/2, degeneracy unlifted at first order. Check by symmetry: H' depends only on x, so n_y remains a good quantum number, and the two states differ in n_y. No mixing. Symmetry predicted it before integration.

## Calculation exercises

1. Degenerate pair, W_aa = W_bb = 0.020 eV, W_ab = 0.030 eV. Find both shifts and the splitting.
2. Degenerate pair, W_aa = 0.10 eV, W_bb = 0, W_ab = 0. Find shifts. Were the original states good? What changes if W_ab = 0.01 eV?
3. Three degenerate states, W diagonal with entries −0.02, 0, +0.05 eV, no off-diagonal elements. State shifts and good states. What symmetry might produce this?
4. Two levels split by Δ = 0.001 eV in H_0, coupled by V = 0.010 eV. Which treatment applies? Estimate the true splitting by diagonalizing the 2 × 2 matrix with diagonal entries 0 and Δ.
5. Repeat Exercise 4 with Δ = 0.10 eV, V = 0.010 eV. Which treatment now, and what is the second-order shift of the lower level?
6. Hydrogen n = 2, electric field along z. Which states can H' = e E z couple? Use parity: z is odd, so it couples states of opposite parity. Which of 2s, 2p_z, 2p_x, 2p_y mix, and which stay pure?
7. A secular matrix is W = [[0, i v], [−i v, 0]] with v real. Find eigenvalues and good states. Does the imaginary coupling change the splitting?
8. Explain, using coupling over gap, why an arbitrarily weak perturbation completely remixes degenerate states but barely touches well-separated ones.

## Essay prompts

1. "Basis choice is the calculation." Defend this with the hydrogen fine-structure example and one example of your own construction.
2. A degeneracy that survives a perturbation is information. Explain what it tells you, with the m_j = ±1/2 example or another.
3. Compare degenerate perturbation theory with normal modes of coupled pendulums. Map each element: degeneracy, coupling, good states, splitting. Where does the analogy fail?

## Solutions

1. Mean 0.020, half-difference 0, root 0.030. Shifts: 0.050 and −0.010 eV. Splitting 0.060 eV = 2|W_ab|.
2. Shifts 0.10 and 0 eV; original states already good because W_ab = 0. With W_ab = 0.01 eV: mean 0.05, half-difference 0.05, root √(0.0025 + 0.0001) = 0.0510. Shifts 0.101 and −0.001 eV. Small coupling, small change, because diagonal splitting 0.10 eV already separated the states. Diagonal splitting acts like a gap.
3. Shifts are the diagonal entries themselves: −0.02, 0, +0.05 eV. Original states are good. A symmetry distinguishing all three, with H' respecting it, produces exactly this: for example m = −1, 0, +1 states in a magnetic field along z.
4. Coupling ten times the splitting: treat as degenerate, diagonalize exactly. Matrix [[0, 0.010], [0.010, 0.001]]. Eigenvalues: 0.0005 ± √(0.0005² + 0.010²) ≈ 0.0005 ± 0.01001. Splitting ≈ 0.0200 eV, essentially 2V. The H_0 splitting is a rounding error.
5. Gap ten times coupling: nondegenerate theory. Lower shift E² = −V²/Δ = −0.0001/0.10 = −0.0010 eV. Admixture amplitude V/Δ = 0.1. Healthy perturbation.
6. 2s is even parity, 2p states odd. z couples 2s to 2p_z only: same m = 0 about the z axis, opposite parity. 2p_x and 2p_y have m = ±1 combinations and do not couple to 2s or each other through z. So one mixed pair splits, two states stay pure at first order. Topic 7 computes the splitting: ±3 e a_0 E.
7. Eigenvalues ±v. Good states (|a⟩ ± i|b⟩)/√2, up to phase conventions. Splitting 2|v|, unchanged. Only |W_ab| sets the splitting; its phase sets the relative phase in the good states.
8. Mixing amplitude is coupling divided by gap. Degenerate: gap zero, amplitude formula diverges, signalling order-one mixing resolved by diagonalization. Well-separated: amplitude small, states keep their identity. Same formula, two regimes, separated by whether a gap exists to resist mixing.

## Summary

Degenerate levels must be handled by diagonalizing H' inside the degenerate set first. Eigenvalues of the secular matrix W are the first-order shifts; eigenvectors are the good states. Symmetry-respecting bases often make W diagonal for free. Near-degenerate levels get a small exact diagonalization including their H_0 splitting. Splitting patterns fingerprint the perturbation and the symmetry it breaks.

**What you can now do:** set up and diagonalize a secular matrix, choose symmetry-labelled bases, and decide between nondegenerate, degenerate, and quasi-degenerate treatments from coupling versus gap.

Forward link: Topic 5 applies all of this to hydrogen itself, where relativity and spin split the levels by parts in 10⁵: fine structure.
