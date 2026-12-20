# Topic 4 — Ladder Operators: Algebra Instead of Calculus

A laser physicist asks: if an atom absorbs one photon from a cavity mode holding n photons, how much faster is absorption than from an empty cavity? The answer, a factor n + 1, falls out of three lines of algebra with ladder operators. No differential equations, no integrals. This topic builds that algebra. It is the working tool for oscillators everywhere: molecules, phonons, photons, and quantum computers all use it daily.

## Operators and the commutator

In quantum mechanics, position x and momentum p are **operators**: objects that act on wavefunctions. Position multiplies by x. Momentum differentiates: p ψ = −i (h/(2π)) dψ/dx, where i is the imaginary unit, i² = −1. Operators need not commute. The **commutator** of two operators A and B is [A, B] = A B − B A. For position and momentum:

$$ [x, p] = i (h/(2π)) $$

Verify it on a test function: x p ψ = −i (h/(2π)) x dψ/dx, while p (x ψ) = −i (h/(2π)) d(xψ)/dx = −i (h/(2π))(ψ + x dψ/dx). Subtract: [x, p] ψ = i (h/(2π)) ψ. The commutator is the uncertainty principle in algebraic form. If x and p commuted, both could be sharp at once. They do not, so they cannot.

The **Hamiltonian** H is the total-energy operator:

$$ H = p²/(2m) + (1/2) m ω² x² $$

States with definite energy obey H ψ = E ψ, the Schrödinger equation of Topic 2. Write the state with quantum number n as |n⟩, read "ket n". Then H |n⟩ = E_n |n⟩. The bracket notation is bookkeeping: ⟨n|m⟩ equals 1 if n = m and 0 otherwise, for normalised states.

## Defining the ladder operators

Factor the Hamiltonian the way one factors a² + b² using complex numbers, but respecting non-commutation. Define the **lowering operator** a and **raising operator** a† (read "a-dagger"):

$$ a = √(m ω/(2 (h/(2π)))) (x + i p/(m ω)) $$
$$ a† = √(m ω/(2 (h/(2π)))) (x − i p/(m ω)) $$

The dagger means **Hermitian conjugate**, roughly transpose plus complex conjugate; for these operators it flips the sign of i. Each of a and a† mixes x and p with coefficients chosen so the combination is dimensionless. Unit check: m ω x² has units kg × (1/s) × m² = J·s, same as h/(2π), so the prefactor times x is dimensionless. Good: a and a† carry no units, because they count quanta.

Direct algebra using [x, p] = i (h/(2π)) gives the central commutator:

$$ [a, a†] = a a† − a† a = 1 $$

and the Hamiltonian becomes:

$$ H = (h/(2π)) ω (a† a + 1/2) $$

The product N = a† a is the **number operator**. Its eigenvalues are the quantum numbers: N |n⟩ = n |n⟩. Then H |n⟩ = (h/(2π)) ω (n + 1/2) |n⟩, reproducing E_n = (n + 1/2) h f from Topic 2. The half-step is now visible as a commutator effect: it comes from a and a† failing to commute by exactly 1. Zero-point energy is non-commutation, priced in joules.

## Climbing and descending

Compute how a and a† act on |n⟩. Using [a, a†] = 1, one shows N (a† |n⟩) = (n + 1)(a† |n⟩): raising increases the eigenvalue by one. Similarly a lowers it by one. Normalisation fixes the prefactors:

$$ a† |n⟩ = √(n + 1) |n + 1⟩ $$
$$ a |n⟩ = √n |n − 1⟩ $$

These two lines are the most-used formulas in quantum optics and condensed matter. Note the asymmetry: raising from n carries √(n + 1), lowering carries √n. In particular a |0⟩ = 0. The lowering operator annihilates the ground state; there is nothing below. That single statement, a |0⟩ = 0, determines the ground wavefunction in Topic 5 and guarantees the ladder terminates downward. Upward it never terminates: a† applied repeatedly generates every state from |0⟩:

$$ |n⟩ = (a†)ⁿ/√(n!) |0⟩ $$

where n! is n factorial. The √ factors accumulate into √(n!), which the denominator cancels.

Transition rates are proportional to squared matrix elements, the numbers ⟨m| operator |n⟩. Absorption of a photon by an oscillator, driven through x, involves a†, with strength |⟨n + 1| a† |n⟩|² = n + 1. Emission involves a, strength n. So a mode with n photons stimulates emission n times faster than empty-space spontaneous emission, plus the spontaneous part: total factor n + 1. That is **stimulated emission**, the principle of the laser, derived from a square root. Einstein postulated it in 1917; ladder algebra explains it.

## Position and momentum in ladder form

Invert the definitions:

$$ x = √((h/(2π))/(2 m ω)) (a + a†) $$
$$ p = i √(m ω (h/(2π))/2) (a† − a) $$

The prefactor in x is exactly σ_x of the ground state from Topic 3. Call it x_zp. Then x = x_zp (a + a†). Every position measurement couples neighbouring levels, because a and a† each change n by one. Expectation values follow immediately. In state |n⟩, ⟨x⟩ = 0, since a and a† lead to orthogonal states. And ⟨x²⟩ = x_zp² (2n + 1), using a a† = N + 1 and a† a = N. So σ_x = x_zp √(2n + 1): higher states spread wider, matching their larger classical turning points. Mean potential energy (1/2) m ω² ⟨x²⟩ = (1/2)(h/(2π)) ω (n + 1/2), exactly half the total. Kinetic energy takes the other half. This equal split, the **virial theorem** for the oscillator, holds in every state, not only the ground state.

## Why algebra wins

Solving the Schrödinger equation directly gives wavefunctions with Hermite polynomials, Topic 5. Ladder algebra gives energies, transitions, expectation values, and selection rules without them. It also generalises: replace the oscillator with a field mode and a, a† become photon annihilation and creation operators; replace with a crystal vibration and they create phonons. The algebra [a, a†] = 1 is the definition of a bosonic quantum. Learning it here, on one oscillator, is learning the grammar of quantum field theory at its simplest.

A warning on notation: a is not a number and a† is not its reciprocal. a a† and a† a differ by 1, and that 1 is physically the zero-point half-step and spontaneous emission. Treating them as ordinary numbers deletes exactly the quantum effects.

> **Misconception:** "Ladder operators are a mathematical trick with no physical content." Wrong. a† adds one quantum of energy h f to a real system: one photon to a cavity, one phonon to a crystal, one vibrational step to a molecule. The √(n + 1) factor predicts stimulated emission rates measured in every laser. Tricks do not usually power technology.

## Worked examples

**Example 1 — matrix element.** Find ⟨3| x |2⟩ for an oscillator with x_zp = 7.7 × 10⁻¹² m (HCl). x = x_zp (a + a†). a |2⟩ = √2 |1⟩; a† |2⟩ = √3 |3⟩. Only the second overlaps ⟨3|. So ⟨3| x |2⟩ = x_zp √3 ≈ 1.33 × 10⁻¹¹ m. Meanwhile ⟨4| x |2⟩ = 0: position cannot jump two rungs. That zero is the selection rule of Topic 6.

**Example 2 — spread in n = 4.** σ_x = x_zp √(2n + 1) = x_zp √9 = 3 x_zp. For HCl, 2.3 × 10⁻¹¹ m. Classical turning point for E₄ = (9/2) h f: (1/2) k A² = E₄ gives A = √(2E₄/k). With E₄ = 4.5 × 5.73 × 10⁻²⁰ ≈ 2.58 × 10⁻¹⁹ J and k = 480 N/m, A ≈ 3.28 × 10⁻¹¹ m. Quantum spread σ_x is smaller than A, as it must be, since probability concentrates inside the turning points with tails beyond, Topic 5.

**Example 3 — stimulated versus spontaneous.** A cavity mode holds n = 99 photons. Emission into that mode is proportional to n + 1 = 100, of which 99 parts are stimulated and 1 part spontaneous. Absorption is proportional to n = 99. Net gain requires more emitters than absorbers, population inversion, because absorption nearly cancels stimulated emission. Laser engineering is largely the art of maintaining that imbalance.

## Calculation exercises

1. Using a |n⟩ = √n |n − 1⟩, compute a² |4⟩ and (a†)² |0⟩, including prefactors.
2. Show that ⟨n| N |n⟩ = n and ⟨n| H |n⟩ = (n + 1/2) h f, stating each step.
3. An oscillator has x_zp = 1.0 × 10⁻¹¹ m. Find ⟨2| x |1⟩ and ⟨0| x |1⟩.
4. Compute σ_x for n = 0, 1, 8 in units of x_zp. Compare σ_x growth with √(E_n) growth.
5. A mode has n = 0, 1, 10, 1000 photons. For each, give relative emission rate into the mode, normalised to spontaneous emission alone.
6. Using x = x_zp (a + a†), show ⟨n| x |n⟩ = 0 and ⟨n| x² |n⟩ = x_zp² (2n + 1). Hint: expand and keep only terms returning to |n⟩.
7. Verify [x, p] = i (h/(2π)) from the ladder forms of x and p and [a, a†] = 1. Track the prefactors.
8. A molecule in n = 3 absorbs a photon. By what factor is absorption stronger than from n = 0? It then emits back: compare emission strength from n = 4 with spontaneous emission from n = 1.

## Essay prompts

1. The half-step in E_n comes from [a, a†] = 1. Explain this chain to a colleague who accepts the Schrödinger equation but sees ladder operators as decoration. Where exactly would E₀ = 0 come from if a and a† commuted?
2. Stimulated emission was postulated by Einstein before quantum mechanics existed. Show how √(n + 1) versus √n encodes it, and why a laser needs population inversion rather than merely many photons.
3. The same algebra describes photons, phonons, and molecular vibration. What is physically different between these systems, and what does the shared algebra claim is the same? Give one prediction that transfers between them.

## Solutions

1. a |4⟩ = 2 |3⟩; a² |4⟩ = 2√3 |2⟩. a† |0⟩ = |1⟩; (a†)² |0⟩ = √2 |2⟩. Check formula |2⟩ = (a†)²/√2 |0⟩. Consistent.
2. N |n⟩ = n |n⟩ by definition of n as eigenvalue; ⟨n|N|n⟩ = n ⟨n|n⟩ = n. H = (h/(2π)) ω (N + 1/2), so ⟨H⟩ = (h/(2π)) ω (n + 1/2) = h f (n + 1/2).
3. x |1⟩ = x_zp (a + a†) |1⟩ = x_zp (|0⟩ + √2 |2⟩). So ⟨2| x |1⟩ = √2 x_zp ≈ 1.41 × 10⁻¹¹ m; ⟨0| x |1⟩ = x_zp = 1.0 × 10⁻¹¹ m.
4. σ_x/x_zp = √(2n + 1): n = 0 gives 1; n = 1 gives √3 ≈ 1.73; n = 8 gives √17 ≈ 4.12. E_n proportional to n + 1/2, so √E_n proportional to √(2n + 1). Same growth: spread tracks classical amplitude.
5. Emission proportional to n + 1: 1, 2, 11, 1001. Even one photon doubles emission into its mode.
6. x |n⟩ = x_zp (√n |n − 1⟩ + √(n + 1) |n + 1⟩), orthogonal to |n⟩, so ⟨x⟩ = 0. x² = x_zp² (a² + a a† + a† a + (a†)²). Only a a† = N + 1 and a† a = N return to |n⟩, giving x_zp² ((n + 1) + n) = x_zp² (2n + 1).
7. [x, p] = i x_zp p_zp [a + a†, a† − a] where p_zp = √(m ω (h/(2π))/2). The commutator bracket equals [a, a†] − [a†, a] = 2. And x_zp p_zp = (h/(2π))/2. Product: i × ((h/(2π))/2) × 2 = i (h/(2π)). Correct.
8. Absorption strength proportional to n + 1: from n = 3, factor 4 versus n = 0 factor 1. Emission from n = 4 proportional to 4; from n = 1 proportional to 1. Factor 4. Note emission from n + 1 matches absorption from n, as detailed balance requires.

## Summary

Ladder operators a and a†, built from x and p, obey [a, a†] = 1 and give H = (h/(2π)) ω (a† a + 1/2). They step between levels with factors √n and √(n + 1), annihilate the ground state downward, and generate all states from |0⟩. Position couples only neighbouring levels. The √(n + 1) factor is stimulated emission. This algebra, not the differential equation, is the daily tool for photons, phonons, and molecular vibration.

**What you can now do:** apply a and a† to any |n⟩, compute matrix elements and spreads algebraically, and explain zero-point energy and stimulated emission from the commutator.

Forward link: Topic 5 turns algebra back into pictures: the wavefunctions ψ_n(x), their nodes, and where the particle is actually likely to be found.
