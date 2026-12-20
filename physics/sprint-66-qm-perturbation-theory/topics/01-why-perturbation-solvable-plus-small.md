# Topic 1 — Why Perturbation Theory: A Solvable Problem Plus a Small Correction

A hydrogen atom in empty space has exact energy levels, E_n = −13.6 eV / n². Put the same atom between charged plates. The electric field adds a term to the energy. No exact solution of comparable simplicity exists. Yet if the field is weak, the levels move only slightly. **Perturbation theory** is the systematic method for computing that slight movement, order by order, from the solution you already have. Most real quantum problems are handled this way. Exact solutions are rare. Small corrections to exact solutions are everywhere.

## The split: unperturbed problem plus perturbation

Write the full **Hamiltonian**, the total-energy operator, as a sum of two parts:

$$ H = H_0 + λ H' $$

**H_0**, the **unperturbed Hamiltonian**, is a problem you can solve exactly: hydrogen, a particle in a box, a harmonic oscillator. Its **eigenvalues** E_n⁰ and **eigenstates** |n⁰⟩ satisfy H_0 |n⁰⟩ = E_n⁰ |n⁰⟩. The superscript (0) means "zeroth order", the starting approximation. **H'**, the **perturbation**, is the extra physics: an applied field, a relativistic correction, a bump in a potential well. The number **λ** (lambda) is a bookkeeping parameter. It is not physical. It counts powers. Terms with λ¹ are first order, λ² second order. At the end you set λ = 1.

This split is a choice, and the choice is engineering. Put as much as you can solve into H_0. Leave only a genuinely small remainder in H'. If you split badly, the corrections come out large and the method fails, even though the algebra is identical. A good split is most of the skill.

## What "small" means

Small does not mean H' looks small on paper. It means the corrections it produces are small compared with the spacing between unperturbed levels. The working criterion, made precise in Topic 2, is:

$$ |⟨m⁰|H'|n⁰⟩| is much smaller than |E_n⁰ − E_m⁰|, for m ≠ n $$

The quantity ⟨m⁰|H'|n⁰⟩ is a **matrix element** of H': roughly, how strongly H' mixes state n with state m. If that mixing strength rivals the energy gap, the states mix strongly, labels like "the n = 2 level" stop meaning much, and low-order perturbation theory is the wrong tool. Two immediate consequences follow. First, the same H' can be a fine perturbation for a widely spaced spectrum and a disaster for a tightly spaced one. Second, **degenerate** levels, two states with exactly the same E⁰, have zero gap. They need special treatment, Topic 4. That is not a technicality. Hydrogen n = 2 is degenerate, and both the Stark and fine-structure calculations turn on handling it correctly.

Check the scale with numbers. A laboratory field of 10⁵ V/m acting on hydrogen gives e E a_0 ≈ 5.3 × 10⁻⁶ eV, where a_0 = 5.29 × 10⁻¹¹ m is the Bohr radius. The n = 1 to n = 2 gap is 10.2 eV. Ratio: about 5 × 10⁻⁷. Perturbation theory is not merely justified; it is overwhelmingly accurate. The atomic field inside hydrogen, e/(4π ε_0 a_0²) ≈ 5.1 × 10¹¹ V/m, would be a different story entirely.

## Expanding energies and states in powers of λ

Assume the exact energy and state of the perturbed problem can be written as power series in λ:

$$ E_n = E_n⁰ + λ E_n¹ + λ² E_n² + … $$
$$ |n⟩ = |n⁰⟩ + λ |n¹⟩ + λ² |n²⟩ + … $$

E_n¹ is the **first-order correction** to the energy. E_n² is the **second-order correction**. |n¹⟩ is the first-order correction to the state: a small admixture of other unperturbed states. Insert both series into H |n⟩ = E_n |n⟩, collect equal powers of λ, and solve one order at a time. Each order uses only results from lower orders. That is the whole machine. Topic 2 runs it.

Two conventions keep the machine clean. The perturbed state is kept normalized, and its component along |n⁰⟩ is fixed so that ⟨n⁰|n¹⟩ = 0. In words: the correction |n¹⟩ contains no piece of the original state. All of it is admixture of other states. Without such a convention the expansion has a useless freedom, rescaling the state order by order, and formulas pick up spurious terms.

## Why this method dominates practice

Count the exactly solvable quantum systems: free particle, box, oscillator, hydrogen, a handful more. Count the systems anyone cares about: atoms in fields, molecules, solids with defects, nuclei, relativistic corrections, spin couplings. Almost none are exactly solvable. Almost all are a solvable core plus corrections. Perturbation theory is therefore not an approximation of last resort. It is the standard way quantum mechanics meets reality, and its accuracy is often spectacular: the fine structure of hydrogen, Topic 5, is a perturbation calculation good to parts in 10⁵, and higher-order versions underpin the most precise predictions in physics.

The same pattern appears across engineering. A bridge model solved for ideal loads, then corrected for temperature. A circuit solved for nominal component values, then corrected for tolerances. Perturbation theory is sensitivity analysis made exact order by order: how does the answer move when the problem changes slightly? Learn it here, in quantum form, and you own the pattern everywhere.

> **Misconception:** "Perturbation theory is just guessing that the answer changes a little." Wrong. Nothing is guessed. Given the split H = H_0 + λ H', each correction is forced by the Schrödinger equation at that power of λ. The only judgement is the split itself and the decision to stop at some order. The error from stopping can be estimated from the size of the next term, which is more than most engineering approximations offer.

## Worked examples

**Example 1 — is it small?** A particle in a 1 nm box has levels E_n⁰ = n² × 0.376 eV. A perturbation has typical matrix elements 0.010 eV. For n = 1, the nearest gap is E_2 − E_1 = 3 × 0.376 = 1.13 eV. Ratio 0.010/1.13 ≈ 0.009. First order should be accurate to roughly a percent of the correction, second order far better. Check: if matrix elements were 0.5 eV, ratio 0.44, the series would crawl and truncation at second order would mislead.

**Example 2 — choosing the split.** An oscillator has spring constant k = 100 N/m, then a real spring stiffens it to 103 N/m. Option A: H_0 with k = 100, H' = (1/2)(3 N/m) x². Option B: H_0 with k = 0, a free particle, H' = (1/2)(103) x². Option A has a 3 percent perturbation. Option B has no bound states in H_0 at all, so there is no discrete spectrum to correct. Same physics, one usable split. The split is the method.

**Example 3 — reading an expansion.** Suppose E_1 = −13.6 eV + λ(2.0 × 10⁻⁵ eV) + λ²(−1.0 × 10⁻⁹ eV) + …, with λ = 1. First order moves the level by 20 μeV. Second order moves it by 1 neV, a factor 20,000 smaller. Stopping at first order leaves an error near 10⁻⁹ eV, relative error near 10⁻¹⁰. The shrinking terms are the accuracy certificate. If instead the terms grew, −13.6, +2, +5, the series would be signalling a bad split, whatever the algebra said.

## Calculation exercises

1. Hydrogen in a field E = 10⁶ V/m. Estimate e E a_0 in eV and compare with the 10.2 eV n = 1 to n = 2 gap. Is perturbation theory justified?
2. A box of width 0.50 nm has E_1⁰ = 1.50 eV. List E_1, E_2, E_3 and the two gaps. A perturbation has matrix elements 0.05 eV. For which n is it most dangerous, and why?
3. An expansion gives E = 5.00 + 0.20 − 0.008 + 0.0003 eV. Estimate the value and the error if you stop after the second term, then after the third.
4. Two levels sit at 0 and 0.001 eV. A perturbation couples them with matrix element 0.01 eV. Apply the smallness criterion. What goes wrong?
5. An oscillator frequency shifts from ω_0 to 1.02 ω_0. Write a sensible H_0 and H' split, in terms of m, ω_0, x.
6. Compute the atomic field e/(4π ε_0 a_0²) using e = 1.602 × 10⁻¹⁹ C, 4π ε_0 = 1.113 × 10⁻¹⁰ C²/(N m²), a_0 = 5.29 × 10⁻¹¹ m. Compare with a strong laboratory field, 10⁷ V/m.
7. A perturbation shifts a level by E¹ = 3.0 meV and E² = −0.03 meV. What is the fractional size of second order relative to first? What would you guess for E³?
8. State H_0 and a plausible H' for: (a) hydrogen in a weak magnetic field; (b) a particle in a well with a small central bump; (c) hydrogen including relativity.

## Essay prompts

1. "Exact solutions are rare; small corrections to exact solutions are everywhere." Defend or attack this as a description of applied physics, with one quantum and one engineering example.
2. Explain why "small" must be judged against level spacing, not against the energy itself. Construct a case where H' is tiny in absolute terms and perturbation theory still fails.
3. The split H = H_0 + λ H' is a human choice. What makes one split better than another, and how would you detect a bad split from the output alone?

## Solutions

1. e E a_0 = (1.602 × 10⁻¹⁹)(10⁶)(5.29 × 10⁻¹¹) J = 8.47 × 10⁻²⁴ J = 5.29 × 10⁻⁵ eV. Ratio to 10.2 eV is 5.2 × 10⁻⁶. Fully justified.
2. E_n = n² × 1.50 eV: 1.50, 6.00, 13.5 eV. Gaps: 4.50 and 7.50 eV. Most dangerous at n = 1, where the gap to the nearest level is smallest, though 0.05/4.50 ≈ 0.011 is still small.
3. Full sum ≈ 5.1923 eV. Stopping after 0.20: 5.20 eV, error about 0.008 eV, the size of the first omitted term. After −0.008: 5.192 eV, error about 0.0003 eV. Rule: error ≈ first omitted term, when terms shrink steadily.
4. Matrix element 0.01 eV against gap 0.001 eV: ratio 10. The states mix almost completely. Neither perturbed state resembles its unperturbed parent. Nondegenerate formulas, with the gap in the denominator, blow up. This is the degenerate case in disguise, Topic 4.
5. H_0 = p²/(2m) + (1/2) m ω_0² x². Full spring term: (1/2) m (1.02 ω_0)² x² = (1/2) m ω_0² (1.0404) x². So H' = (1/2) m ω_0² (0.0404) x², a 4 percent correction to the potential term. Alternatively absorb 1.01 ω_0 into H_0 and halve the remainder. Either is defensible; state your choice.
6. Denominator: (1.113 × 10⁻¹⁰)(5.29 × 10⁻¹¹)² = (1.113 × 10⁻¹⁰)(2.80 × 10⁻²¹) = 3.11 × 10⁻³¹. Field = 1.602 × 10⁻¹⁹ / 3.11 × 10⁻³¹ ≈ 5.1 × 10¹¹ V/m. A 10⁷ V/m laboratory field is 50,000 times weaker. That is why laboratory fields perturb atoms instead of destroying them.
7. |E²/E¹| = 0.01. If the ratio persists, E³ ≈ 0.0003 meV, negligible for most purposes. This geometric shrinking is the signature of a healthy expansion.
8. (a) H_0: hydrogen atom. H': magnetic interaction, of order μ_B B. (b) H_0: plain infinite well. H': the bump potential. (c) H_0: nonrelativistic hydrogen. H': relativistic kinetic correction and spin-orbit coupling, Topic 5.

## Summary

Perturbation theory computes corrections to an exactly solved problem. Split H = H_0 + λ H', expand energies and states in powers of λ, solve order by order, set λ = 1. "Small" means matrix elements of H' much smaller than level spacings. Degenerate levels break the naive method and need Topic 4. The split is a choice; a good split puts everything solvable into H_0. Shrinking terms certify accuracy, and the first omitted term estimates the error.

**What you can now do:** judge whether a perturbation is small using matrix elements against gaps, choose a sensible split, and read an order-by-order expansion for its accuracy.

Forward link: Topic 2 runs the machine for nondegenerate levels and derives the first-order energy and state corrections you will use all sprint.
