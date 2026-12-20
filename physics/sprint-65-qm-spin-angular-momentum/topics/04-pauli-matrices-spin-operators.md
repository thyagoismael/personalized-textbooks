# Topic 4 — Pauli Matrices and Spin Operators

A workshop press, a lathe, and a drill each transform a workpiece differently, and order matters: drill then cut is not cut then drill. Quantum operators are transformations with the same warning. For spin-1/2, three 2×2 matrices, the Pauli matrices, do all the work. They look small. They encode measurement, incompatibility, rotation, and magnetic energy.

## Operators, eigenvalues, eigenvectors

An **operator** is a rule that transforms a state into another state. A state unchanged in direction by an operator, only scaled by a number, is an **eigenstate** of that operator, and the scale factor is the **eigenvalue**. For measurement, eigenvalues are the possible results, and eigenstates are states giving that result with certainty.

Spin operators are S_x, S_y, S_z. They are built from **Pauli matrices** σ_x, σ_y, σ_z:

$$ S_x = (h/(4π)) σ_x, S_y = (h/(4π)) σ_y, S_z = (h/(4π)) σ_z $$

Written as arrays, rows separated by semicolons:

$$ σ_x = (0, 1; 1, 0), σ_y = (0, −i; i, 0), σ_z = (1, 0; 0, −1) $$

Check σ_z on |↑⟩ = (1, 0): result (1, 0), eigenvalue +1 for σ_z, so S_z eigenvalue +h/(4π). On |↓⟩ = (0, 1): result (0, −1), eigenvalue −1, S_z = −h/(4π). Correct.

Check σ_x on |↑x⟩ = (1, 1)/√2: σ_x swaps components, giving (1, 1)/√2 again, eigenvalue +1. On |↓x⟩ = (1, −1)/√2: swap gives (−1, 1)/√2 = −(1, −1)/√2, eigenvalue −1. Correct. σ_y similarly has eigenstates |↑y⟩ and |↓y⟩ from Topic 3. Verify one: σ_y acting on (1, i)/√2 gives (−i×i, i×1)/√2 = (1, i)/√2. Eigenvalue +1. The i entries are doing real work.

## Matrix multiplication rules

Pauli matrices obey compact algebra. Each squares to the identity matrix I = (1, 0; 0, 1):

$$ σ_x² = σ_y² = σ_z² = I $$

Different ones anticommute, meaning order flips sign:

$$ σ_x σ_y = i σ_z, σ_y σ_x = −i σ_z $$

and cyclic permutations: σ_y σ_z = i σ_x, σ_z σ_x = i σ_y, with reversed order giving minus. Memorise the cycle x → y → z → x. Product in cyclic order gives +i times the third; reverse order gives −i.

Consequence: S² = S_x² + S_y² + S_z² = 3 × (h/(4π))² I = (3/4)(h/(2π))² I. Every spin state has S² eigenvalue (3/4)(h/(2π))², matching s(s+1) = 3/4 from Topic 2. Magnitude is fixed; direction components are not.

## Commutators and incompatibility

The **commutator** of A and B is [A, B] = AB − BA. It measures order-dependence. For spin:

$$ [S_x, S_y] = i (h/(2π)) S_z $$

and cyclic permutations. Derive quickly: S_x S_y = (h/(4π))² i σ_z, S_y S_x = −(h/(4π))² i σ_z, subtract: 2i(h/(4π))²σ_z = i(h/(2π))S_z. Non-zero commutator means no state is eigenstate of both S_x and S_y. That is the algebra behind sequential Stern-Gerlach randomness.

It also gives an uncertainty relation: ΔS_x ΔS_y ≥ (1/2)|⟨[S_x, S_y]⟩| = (h/(4π))|⟨S_z⟩|. For z-up state, ⟨S_z⟩ = h/(4π), so ΔS_x ΔS_y ≥ (1/2)(h/(4π))². In fact S_x measurement on z-up gives ±h/(4π) equally, so ΔS_x = h/(4π), same for S_y, product = (h/(4π))², twice the bound. Check passed; bound respected, not saturated.

Orbital angular momentum obeys the same commutator pattern: [L_x, L_y] = i(h/(2π))L_z. That shared algebra is why l and s follow parallel rules, and why addition in Topic 6 works. Any angular momentum, orbital, spin, or total, satisfies these relations. The algebra is the definition, deeper than any picture of rotating objects.

## Expectation values with matrices

Expectation value ⟨S_z⟩ for state (a, b) is computed by applying operator then overlapping with original state, conjugating first components. In practice it reproduces Topic 3: ⟨S_z⟩ = (h/(4π))(|a|² − |b|²), ⟨S_x⟩ = (h/(4π))(a* b + b* a), ⟨S_y⟩ = (h/(4π))(−i a* b + i b* a), where a* is complex conjugate of a, flipping sign of its imaginary part.

Test on |↑y⟩: a = 1/√2, b = i/√2. a* b = i/2, b* a = −i/2. ⟨S_x⟩ proportional to i/2 − i/2 = 0. ⟨S_y⟩ proportional to −i(i/2) + i(−i/2) = 1/2 + 1/2 = 1, so ⟨S_y⟩ = h/(4π). Correct, certainty along y.

Engineering use: in magnetic resonance and qubit control, Hamiltonians are written as combinations of Pauli matrices. A field along z gives energy operator H = −μ·B proportional to σ_z. A radio-frequency field along x adds σ_x term, rotating the Bloch vector. Designing a pulse sequence is choosing coefficients of σ_x, σ_y, σ_z over time. The same three matrices run MRI scanners and quantum computers; only frequencies and hardware differ.

Rotation note: rotating a spin by angle θ around z multiplies a by e^{−iθ/2} and b by e^{+iθ/2}. A full 360° rotation multiplies the whole spinor by −1. Probabilities unchanged, since overall sign is unobservable alone, but interference between rotated and unrotated paths detects it; neutron interferometry has confirmed the sign change, requiring 720° to return the spinor exactly. The half-angle in Topic 3 and this double-turn behaviour are the same mathematics.

## A compact algebra table

Products worth memorising as one block: σ_xσ_y = iσ_z, σ_yσ_z = iσ_x, σ_zσ_x = iσ_y. Reverse each product and sign flips. Squares give identity. Trace, sum of diagonal entries, of each Pauli matrix is zero; determinant is −1. Eigenvalues are +1 and −1 for all three. These facts let you simplify long operator strings quickly. Example: σ_xσ_yσ_z = (iσ_z)σ_z = iI. Example: σ_zσ_xσ_z = (−σ_xσ_z)σ_z = −σ_x, because σ_z anticommutes with σ_x and squares to identity. This sandwich operation, conjugation, is how rotations and echo pulses in magnetic resonance cancel unwanted terms: a π pulse about x flips sign of σ_y and σ_z terms while leaving σ_x unchanged, refocusing dephasing. Spin echo sequences in NMR and dynamical decoupling in qubits are Pauli algebra applied in time. Check any simplification by acting on |↑⟩ and |↓⟩ if unsure; two test states settle 2×2 matrix identities completely, because they span the space. That verification habit is cheaper than trusting memory under exam or laboratory pressure.

> **Misconception:** "Matrices are just accounting; the real spin arrow is hidden underneath." The commutator forbids a state with all components sharp, and experiments match the matrix predictions, including 720° spinor behaviour. An underlying classical arrow with definite x, y, z would give different sequential statistics. The algebra is not bookkeeping for a classical object; it replaces it.

## Worked examples

**Example 1 — apply σ_x and σ_z in both orders.** Start |↑⟩ = (1, 0). σ_z then σ_x: σ_z|↑⟩ = |↑⟩, then σ_x gives |↓⟩. Reverse: σ_x|↑⟩ = |↓⟩, then σ_z|↓⟩ = −|↓⟩. Results differ by sign: σ_xσ_z = −σ_zσ_x. Order matters, anticommutation verified on a concrete state.

**Example 2 — expectation values.** State (a, b) = (0.6, 0.8), both real. ⟨S_z⟩ = (h/(4π))(0.36 − 0.64) = −0.28 h/(4π). ⟨S_x⟩ = (h/(4π))(0.48 + 0.48) = 0.96 h/(4π). ⟨S_y⟩ = 0. Check Bloch length: 0.28² + 0.96² = 0.0784 + 0.9216 = 1.00. Pure state, unit Bloch vector in x-z plane, mostly +x, slightly −z. Matches Example 2 of Topic 3.

**Example 3 — energy operator.** Electron spin in B = 1.0 T along z. H = −μ_z B with μ_z operator = −μ_B σ_z, so H = μ_B B σ_z. Eigenvalues: spin up +μ_B B = +9.27 × 10⁻²⁴ J, spin down −9.27 × 10⁻²⁴ J. Splitting ΔE = 2μ_B B = 1.85 × 10⁻²³ J. Frequency ΔE/h = 2.80 × 10¹⁰ Hz = 28 GHz. That is electron spin resonance at 1 T. Remember 28 GHz per tesla; Topic 5 uses it.

## Calculation exercises

1. Apply σ_z, σ_x, σ_y separately to |↓⟩ = (0, 1). Give resulting states.
2. Verify σ_y² = I by matrix multiplication, showing entries.
3. Compute σ_z σ_x and σ_x σ_z using cyclic rules. State the commutator [σ_z, σ_x].
4. For state (|↑⟩ + i|↓⟩)/√2, compute ⟨S_x⟩, ⟨S_y⟩, ⟨S_z⟩ in units of h/(4π).
5. For state (0.8, 0.6), compute all three expectation values and check Bloch length.
6. Show S² eigenvalue from σ_i² = I, in units of (h/(2π))².
7. Electron in B = 0.35 T along z: find splitting ΔE in J and resonance frequency in GHz.
8. A spin is rotated 360° about z, then interfered with an unrotated copy. What relative sign appears, and what rotation restores the original spinor?

## Essay prompts

1. Commutators encode incompatibility. Explain, with sequential Stern-Gerlach, why [S_x, S_z] ≠ 0 forbids simultaneous definite values.
2. The same algebra governs L, S, and total J. Why is that unification powerful for Topic 6 addition rules?
3. Pauli matrices run both MRI and qubit control. Explain what σ_z and σ_x terms do physically in each setting.

## Solutions

1. σ_z|↓⟩ = −|↓⟩. σ_x|↓⟩ = |↑⟩. σ_y|↓⟩ = (−i, 0) = −i|↑⟩.
2. σ_y = (0, −i; i, 0). Square: top-left (0)(0)+(−i)(i) = 1. Top-right (0)(−i)+(−i)(0) = 0. Bottom-left (i)(0)+(0)(i) = 0. Bottom-right (i)(−i)+(0)(0) = 1. Identity. 
3. Cyclic order z → x gives σ_zσ_x = iσ_y. Reverse σ_xσ_z = −iσ_y. Commutator [σ_z, σ_x] = 2iσ_y.
4. This is |↑y⟩. ⟨S_x⟩ = 0, ⟨S_y⟩ = +1 unit, ⟨S_z⟩ = 0.
5. ⟨S_z⟩ = 0.64 − 0.36 = 0.28. ⟨S_x⟩ = 2ab = 2 × 0.48 = 0.96. ⟨S_y⟩ = 0. Length check 0.28² + 0.96² = 1.
6. S² = (h/(4π))²(σ_x²+σ_y²+σ_z²) = 3(h/(4π))² = (3/4)(h/(2π))².
7. ΔE = 2μ_B B = 2 × 9.27 × 10⁻²⁴ × 0.35 = 6.49 × 10⁻²⁴ J. f = ΔE/h = 9.8 × 10⁹ Hz = 9.8 GHz. Check with 28 GHz/T × 0.35 = 9.8 GHz.
8. Relative sign −1. A 720° rotation restores original spinor. Probabilities from either path alone unchanged; interference reveals sign.

## Summary

Spin operators are S_i = (h/(4π))σ_i with Pauli matrices σ_x = (0,1;1,0), σ_y = (0,−i;i,0), σ_z = (1,0;0,−1). Each squares to identity, different ones anticommute cyclically, giving [S_x, S_y] = i(h/(2π))S_z and S² = (3/4)(h/(2π))². Eigenvalues ±h/(4π) are measurement outcomes. Expectation formulas and Bloch length provide checks. Rotation by 360° flips spinor sign.

**What you can now do:** apply Pauli matrices, use cyclic product rules, compute commutators and expectation values, and build spin energy operators for a magnetic field.

Forward link: Topic 5 puts spin in a magnetic field over time: Zeeman splitting, Larmor precession, and resonance, the basis of MRI and spin qubits.
