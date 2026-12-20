# Topic 3 — Operators and Observables

Measure the momentum of many identically prepared electrons with a magnetic spectrometer. You do not get one value repeated. You get a distribution. Measure energy of hydrogen atoms and you get only discrete values, −13.6 eV, −3.4 eV, −1.51 eV, never −10 eV. Quantum mechanics must say which values can occur and with what probabilities. It does this with operators: mathematical instructions acting on ψ, one for each measurable quantity.

## Observables and operators

An **observable** is a measurable physical quantity: position, momentum, energy, angular momentum. Each observable A corresponds to a **linear operator** A_op acting on wavefunctions. Linear means A_op(c₁ψ₁ + c₂ψ₂) = c₁A_op ψ₁ + c₂A_op ψ₂. The main operators in one dimension:

$$ x_op ψ = x ψ $$

$$ p_op ψ = −i (h/(2π)) ∂ψ/∂x $$

$$ H_op ψ = −((h/(2π))²/(2m)) ∂²ψ/∂x² + V(x) ψ $$

Position multiplies by x. Momentum differentiates. Energy is the Hamiltonian of Topic 2. In three dimensions p_op becomes −i(h/(2π))∇, with ∇ the gradient operator (∂/∂x, ∂/∂y, ∂/∂z). Kinetic energy is p_op²/(2m), where p_op² means apply p_op twice: (−i(h/(2π))∂/∂x)² = −(h/(2π))²∂²/∂x². That reproduces the kinetic term. The construction rule is: take the classical expression, replace x by x_op and p by p_op. It works for most quantities, with care when x and p are multiplied together, because order then matters.

Why momentum is a derivative: apply p_op to a plane wave e^(ikx): −i(h/(2π))(ik)e^(ikx) = (h/(2π))k e^(ikx). The result is the same function times p = (h/(2π))k, the de Broglie momentum. The operator is built to return correct momentum for waves of definite wavelength.

## Eigenfunctions and eigenvalues

An **eigenfunction** of A_op is a wavefunction ψ such that:

$$ A_op ψ = a ψ $$

The number a is the **eigenvalue**. Applying the operator returns the same function, scaled. The measurement postulate: **measuring observable A can only yield an eigenvalue a of A_op**. If the system is in eigenfunction ψ with eigenvalue a, measurement yields a with certainty. If ψ is a superposition of eigenfunctions with different eigenvalues, measurement yields one of them, with probability given by the squared magnitude of its coefficient, for normalized eigenfunctions.

Hydrogen energies are eigenvalues of its Hamiltonian. That is why only discrete energies appear. Position eigenvalues are all real x, eigenfunctions are sharply peaked at one point, an idealization. Momentum eigenvalues are all real p, eigenfunctions are plane waves e^(ipx/(h/(2π))). Continuous spectra and discrete spectra both fit the same framework.

Operators for observables are **Hermitian**: their eigenvalues are real, and eigenfunctions with different eigenvalues are **orthogonal**, ∫ ψ₁* ψ₂ dx = 0. Real eigenvalues are required because measurement results are real numbers. Orthogonality lets superpositions be decomposed cleanly, like resolving a vector into perpendicular components. You do not need the full proof machinery here. You need the consequences: real outcomes, orthogonal basis states, probabilities from squared coefficients.

## Commutators: order matters

Operators generally do not commute. The **commutator** of A_op and B_op is [A_op, B_op] = A_op B_op − B_op A_op, where A_op B_op means apply B_op first, then A_op. For position and momentum, apply to a test function ψ:

x_op p_op ψ = −i(h/(2π)) x dψ/dx. p_op x_op ψ = −i(h/(2π)) d(xψ)/dx = −i(h/(2π))(ψ + x dψ/dx). Subtract:

$$ [x_op, p_op] ψ = i (h/(2π)) ψ $$

so [x_op, p_op] = i(h/(2π)). Non-zero commutator means x and p have no common eigenfunctions: no state has both exact position and exact momentum. This is the algebraic root of the uncertainty principle, Topic 4. It is not about clumsy instruments disturbing particles. It is about which states exist.

If two operators commute, [A_op, B_op] = 0, they can share eigenfunctions and both be exact at once. Energy and momentum commute for a free particle, V constant. Energy and position do not. In engineering terms: some pairs of specifications can be simultaneously sharp, others cannot, and the commutator tells you which.

## Building operators for real quantities

Angular momentum about z: Lz_op = x_op py_op − y_op px_op = −i(h/(2π))(x ∂/∂y − y ∂/∂x). Its eigenvalues are m(h/(2π)) for integer m, which is why atomic orbitals carry integer magnetic quantum numbers. Potential energy operator is V(x_op), multiplication by V(x). Total energy H_op = p_op²/(2m) + V(x_op). For a particle in electric and magnetic fields the Hamiltonian is more involved; that is later material, and it underlies everything from motors to MRI.

A warning on ordering: classical xp equals px. Quantum x_op p_op differs from p_op x_op by i(h/(2π)). The Hermitian combination (x_op p_op + p_op x_op)/2 is the correct operator for the classical product xp. When a formula mixes x and p, symmetrize. Ignoring ordering gives non-Hermitian operators and complex, unphysical expectation values.

> **Misconception:** "Operators are just notation, and eigenvalues are values the particle secretly had before measurement." Wrong as a general claim. If x and p both had pre-existing exact values, a state with both exact would exist, contradicting [x_op, p_op] = i(h/(2π)). Experiments on entangled pairs, Bell tests, further rule out broad classes of secret-value theories. The safe statement: eigenvalues are possible outcomes; the state determines their probabilities.

## Discrete and continuous spectra in practice

Discrete eigenvalues label bound states and device levels: dot energies, atomic lines, qubit transitions. Continuous eigenvalues label scattering: free electron energy, photon frequency in open space, momentum in a beam. Many real systems mix both, hydrogen bound below 0 eV and continuum above. Measurement apparatus also discretises: a spectrometer with finite resolution bins continuum outcomes, and a detector pixel bins position. Do not confuse apparatus binning with intrinsic discreteness. Box energies stay discrete with perfect instruments. Free-particle energies stay continuous, however fine the bins.

Degeneracy means one eigenvalue, several independent eigenfunctions. Hydrogen n = 2 has four states counting spin, same energy in simple model. Degenerate subspaces are where small perturbations, electric fields, strain, magnetic fields, split levels and create device tuning knobs. When a problem gives degenerate states, expect the next question to ask what lifts degeneracy. In design, degeneracy is sensitivity: useful for sensors, dangerous for stability. Name it, count it, and state what breaks it.

## Worked examples

**Example 1 — momentum eigenfunction.** Show ψ = A e^(i k x) is a p_op eigenfunction and find p for k = 5.0 × 10⁹ m⁻¹. p_op ψ = −i(h/(2π))(ik)ψ = (h/(2π))k ψ. So p = 1.055 × 10⁻³⁴ × 5.0 × 10⁹ = 5.3 × 10⁻²⁵ kg·m/s. For an electron, v = p/m ≈ 5.8 × 10⁵ m/s. Check non-relativistic: v/c ≈ 0.002. Fine.

**Example 2 — not an eigenfunction.** ψ = A cos(kx). p_op ψ = −i(h/(2π))(−Ak sin(kx)) = i(h/(2π))k A sin(kx), not a multiple of cos(kx). So cos(kx) has no definite momentum. Write cos(kx) = (e^(ikx) + e^(−ikx))/2: superposition of p = +(h/(2π))k and p = −(h/(2π))k, equal weights. Measurement gives each with probability 1/2. Standing wave, two momenta. This is exactly the particle-in-a-box situation of Topic 7.

**Example 3 — commutator consequence.** Suppose a state had exact x₀ and exact p₀. Then x_op ψ = x₀ψ and p_op ψ = p₀ψ. Compute [x_op, p_op]ψ = x₀p₀ψ − p₀x₀ψ = 0. But the commutator equals i(h/(2π))ψ ≠ 0. Contradiction. No such state exists. The proof is three lines and final.

## Calculation exercises

1. Apply p_op to ψ = A e^(−i k x) and state the momentum eigenvalue.
2. Apply H_op with V = 0 to ψ = A cos(kx). Is it an energy eigenfunction? Give E.
3. ψ = A sin(kx) in a region with V = 0. Find H_op ψ and E. Is ψ a momentum eigenfunction?
4. Compute [p_op, x_op] from [x_op, p_op] = i(h/(2π)).
5. Show x_op p_op is not Hermitian by computing its effect versus p_op x_op, and verify (x_op p_op + p_op x_op)/2 differs from each by a constant term.
6. An observable has eigenfunctions ψ₁, ψ₂ with eigenvalues 1 eV and 3 eV. State ψ = (ψ₁ + ψ₂)/√2, normalized orthogonal parts. List outcomes and probabilities.
7. Same, with ψ = (3ψ₁ + 4ψ₂)/5. Outcomes and probabilities?
8. Find Lz_op eigenvalue for ψ proportional to e^(i 2 φ) in angle φ, using Lz_op = −i(h/(2π)) ∂/∂φ.

## Essay prompts

1. Explain eigenvalues using hydrogen energies and a spectrometer. Why is "the atom had that energy all along, we just measured it" sometimes acceptable and sometimes not?
2. Derive [x_op, p_op] in words for a colleague, and explain why it forbids a state of exact position and momentum without mentioning measurement disturbance.
3. When do two observables admit simultaneously exact values? Give one commuting and one non-commuting pair with physical meaning.

## Solutions

1. p_op ψ = −i(h/(2π))(−ik)ψ = −(h/(2π))k ψ. Momentum −(h/(2π))k.
2. ∂²ψ/∂x² = −k²ψ, so H_op ψ = ((h/(2π))²k²/(2m)) ψ. Yes, E = (h/(2π))²k²/(2m).
3. Same second derivative, E = (h/(2π))²k²/(2m). Not momentum eigenfunction: p_op sin(kx) is proportional to cos(kx). Superposition of ±(h/(2π))k.
4. [p_op, x_op] = −[x_op, p_op] = −i(h/(2π)).
5. x_op p_op − p_op x_op = i(h/(2π)), a constant operator. Symmetrized form equals x_op p_op − i(h/(2π))/2 and p_op x_op + i(h/(2π))/2.
6. Outcomes 1 eV and 3 eV, each probability |1/√2|² = 1/2.
7. Probabilities 9/25 = 0.36 for 1 eV and 16/25 = 0.64 for 3 eV. Sum 1. Check normalization: (9 + 16)/25 = 1.
8. Lz_op ψ = −i(h/(2π))(2i)ψ = 2(h/(2π)) ψ. Eigenvalue 2(h/(2π)).

Operator action order in products: A_op B_op ψ means B_op first. Reading left to right as execution order reverses commutators and signs. Write intermediate function after each operator in early work. Example p_op x_op ψ: first xψ, then differentiate product, extra ψ term appears and creates commutator. Skipping intermediate step hides that term and produces false commutation. Similarly H_op² means apply H_op twice, not square its formula symbolically without care. Notation is compact because rules are strict. Follow rules literally and algebra stays trustworthy.

## Summary

Each observable has a Hermitian linear operator. Measurement outcomes are its eigenvalues, real numbers; eigenfunctions with different eigenvalues are orthogonal; superposition coefficients squared give outcome probabilities. Position multiplies, momentum differentiates, energy is the Hamiltonian. Non-commuting operators, [x_op, p_op] = i(h/(2π)), cannot both be exact in one state. Ordering matters when building operators from classical formulas.

**What you can now do:** apply x_op, p_op, H_op, test eigenfunctions, read outcomes and probabilities from superpositions, and use commutators to judge simultaneous sharpness.

Forward link: Topic 4 turns operators into numbers you can compare with data — expectation values, variances, and the uncertainty principle.
