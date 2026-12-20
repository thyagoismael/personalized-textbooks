# Topic 2 — Exchange Symmetry: Symmetric and Antisymmetric States

Drop two identical coins into a box with two compartments, left and right. Classically there are four outcomes if the coins are labelled. Quantum mechanics asks a sharper question. If one particle is in state a and another in state b, what is the wavefunction? The answer is not a product. It is a sum or a difference of two products, and the sign between them has measurable consequences: it changes where the particles are likely to be found, even with no force between them.

## Building the two combinations

Take two identical particles and two different single-particle states, ψₐ and ψ_b, assumed normalised and orthogonal. The **symmetric combination** is:

$$ Ψ_S(x₁, x₂) = (1/√2)[ψₐ(x₁)ψ_b(x₂) + ψₐ(x₂)ψ_b(x₁)] $$

The **antisymmetric combination** is:

$$ Ψ_A(x₁, x₂) = (1/√2)[ψₐ(x₁)ψ_b(x₂) − ψₐ(x₂)ψ_b(x₁)] $$

Apply the exchange operator P₁₂, which swaps x₁ and x₂. Ψ_S returns to itself: P₁₂Ψ_S = +Ψ_S. Ψ_A flips sign: P₁₂Ψ_A = −Ψ_A. Both give the same probability density under exchange, as required. These are the only two options for a state with one particle in a and one in b. A general mixture with an arbitrary phase, ψₐ(x₁)ψ_b(x₂) + e^(iφ)ψₐ(x₂)ψ_b(x₁), is not an eigenstate of exchange unless φ = 0 or π, and nature uses only those two.

The factor 1/√2 normalises the state when a ≠ b. Check: the two products are orthogonal, each has norm 1, so the sum has norm squared (1/2)(1 + 1) = 1. Correct. If a = b, the symmetric combination becomes √2 ψₐ(x₁)ψₐ(x₂), so the correct normalised state is just the product ψₐ(x₁)ψₐ(x₂), with no 1/√2. The antisymmetric combination becomes exactly zero. That zero is the Pauli exclusion principle in embryo. Topic 4 develops it.

## What the sign does to probabilities

Compute the probability density for finding one particle at x₁ and the other at x₂. For distinguishable particles in states a and b, the density is |ψₐ(x₁)|^2|ψ_b(x₂)|^2, with no cross term. For the symmetric state:

$$ |Ψ_S|^2 = (1/2)[|ψₐ(x₁)|^2|ψ_b(x₂)|^2 + |ψₐ(x₂)|^2|ψ_b(x₁)|^2] + Re[ψₐ*(x₁)ψ_b*(x₂)ψₐ(x₂)ψ_b(x₁)] $$

The last term is the **exchange interference term**. It exists only because the two label assignments are indistinguishable amplitudes that add. For Ψ_A the same term appears with a minus sign. This is interference, like the double slit, but between label assignments rather than paths.

The cleanest case is x₁ = x₂ = x, both particles at the same point. Then Ψ_A(x, x) = (1/√2)[ψₐ(x)ψ_b(x) − ψₐ(x)ψ_b(x)] = 0. Antisymmetric particles are never found at exactly the same place in the same spin state. Ψ_S(x, x) = √2 ψₐ(x)ψ_b(x), so |Ψ_S|^2 = 2|ψₐ(x)|^2|ψ_b(x)|^2, twice the distinguishable-particle value. Symmetric particles bunch together. Antisymmetric particles avoid each other. No force causes this. It is pure bookkeeping of amplitudes, and it is measurable: identical-particle scattering and photon bunching experiments confirm both effects.

Averaged over all positions, the mean squared separation also splits. If ⟨x^2⟩ₐ and ⟨x^2⟩_b are the mean squared positions in each state and ⟨x⟩ₐ⟨x⟩_b type terms vanish for centred states, then:

$$ ⟨(x₁ − x₂)^2⟩ = ⟨x^2⟩ₐ + ⟨x^2⟩_b − 2|⟨x⟩_ab|^2   (symmetric) $$
$$ ⟨(x₁ − x₂)^2⟩ = ⟨x^2⟩ₐ + ⟨x^2⟩_b + 2|⟨x⟩_ab|^2   (antisymmetric) $$

where ⟨x⟩_ab = ∫ ψₐ*(x) x ψ_b(x) dx over all x. The antisymmetric pair sits farther apart on average. If the particles repel each other electrically, as electrons do, the antisymmetric spatial state has lower repulsion energy simply because the electrons avoid each other. This energy difference, with no new force, is the **exchange interaction**, and it drives ferromagnetism and chemical bonding. Topic 5 computes it for helium.

## Spin is part of the coordinate

Exchange swaps everything: position and spin. The total wavefunction is, in the non-relativistic approximation, a product of a spatial part and a spin part. The total symmetry is the product of the two symmetries. A symmetric spatial part times an antisymmetric spin part gives an antisymmetric total. This factorisation is what allows two electrons to share a spatial orbital in helium: their spin part is antisymmetric, so the total is antisymmetric even though the spatial part is symmetric. Without spin, helium's ground state would be impossible to describe. Topic 5 uses this directly.

For more than two particles, the rule generalises. The total wavefunction of N identical bosons is symmetric under exchange of any pair. For N identical fermions it is antisymmetric under exchange of any pair. There is no mixed option in three spatial dimensions for ordinary particles. (In two dimensions, exotic anyons exist in fractional quantum Hall systems. They are real physics and good engineering in topological quantum computing research, but they do not change anything in this sprint.)

## A check on intuition

Symmetrisation is sometimes described as particles "knowing" about each other instantly. That is a misreading. Nothing travels between the particles. The state space itself is restricted. An analogy: a chess bishop moves only on squares of one colour. No signal enforces this during play. The rules define the allowed configurations. Exchange symmetry is a rule of that kind, except it is a rule of nature, verified every time a laser works or a solid refuses to collapse.

> **Misconception:** "The minus sign in the antisymmetric state is just a convention, since probabilities use |Ψ|^2." Wrong. An overall sign is a convention. A relative sign between two terms is physics. It decides whether amplitudes add or cancel at x₁ = x₂, whether particles bunch or avoid, and whether double occupancy is allowed or forbidden. Changing the relative sign changes measurable energies.

## Worked examples

**Example 1 — normalisation when a = b.** Both bosons occupy state a. The symmetric formula gives (1/√2)[ψₐ(x₁)ψₐ(x₂) + ψₐ(x₁)ψₐ(x₂)] = √2 ψₐ(x₁)ψₐ(x₂). Its norm squared is 2, so divide by √2: the normalised state is ψₐ(x₁)ψₐ(x₂). Lesson: the 1/√2 factor applies only when a ≠ b. For fermions with a = b, the antisymmetric combination is zero, and no normalisation can rescue it. The state does not exist.

**Example 2 — bunching factor.** At a point where |ψₐ(x)|^2 = |ψ_b(x)|^2 = 0.10 nm^-1, compare the probability density for both particles at x. Distinguishable: 0.10 × 0.10 = 0.010 nm^-2. Symmetric: twice that, 0.020 nm^-2. Antisymmetric: 0. Units check: density per particle is 1/length, joint density is 1/length^2. Correct. The factor of two is the same bunching seen with photons in the Hanbury Brown–Twiss effect, used in astronomy to measure star sizes.

**Example 3 — separation split.** Two states have ⟨x^2⟩ₐ = 1.0 nm^2, ⟨x^2⟩_b = 4.0 nm^2, and |⟨x⟩_ab|^2 = 0.50 nm^2. Symmetric mean squared separation: 1.0 + 4.0 − 2(0.50) = 4.0 nm^2, root-mean-square separation 2.0 nm. Antisymmetric: 1.0 + 4.0 + 1.0 = 6.0 nm^2, RMS separation 2.45 nm. Distinguishable particles would give 5.0 nm^2. The antisymmetric pair is about 22 percent farther apart, with no force applied. If a repulsive potential roughly proportional to 1/separation acted, the antisymmetric state would win on energy. That is exchange physics in one line.

## Calculation exercises

1. Apply P₁₂ to Ψ_S and Ψ_A explicitly and confirm the eigenvalues +1 and −1.
2. Show that Ψ_A(x, x) = 0 for any ψₐ and ψ_b, and compute Ψ_S(x, x) in terms of ψₐ(x) and ψ_b(x).
3. Two bosons occupy states a and b with a ≠ b. Write the normalised symmetric state. Repeat for a = b and explain the different prefactor.
4. At a point where |ψₐ|^2 = 0.20 nm^-1 and |ψ_b|^2 = 0.05 nm^-1, compute the joint density at coincidence for distinguishable, symmetric, and antisymmetric cases.
5. States have ⟨x^2⟩ₐ = 2.0 nm^2, ⟨x^2⟩_b = 2.0 nm^2, |⟨x⟩_ab|^2 = 1.0 nm^2. Compute RMS separation for symmetric, antisymmetric, and distinguishable cases.
6. A total wavefunction is spatial-symmetric times spin-antisymmetric. What is the total symmetry? Which particle type does it describe if the particles are electrons?
7. Three identical fermions occupy states a, b, c. State the symmetry requirement under exchange of particles 1 and 3, and whether all three can occupy state a.
8. The exchange interference term vanishes if ψₐ and ψ_b have non-overlapping support. Explain in two sentences what that means physically for distant particles.

## Essay prompts

1. "Exchange symmetry is interference between label assignments." Defend this statement using the probability density formulas, and compare it with double-slit interference. Where does the analogy hold and where does it stop?
2. Antisymmetric particles avoid each other with no force. Explain how this produces an effective interaction energy, and why calling it a force is misleading yet useful in engineering models of magnetism.
3. Suppose nature allowed an arbitrary exchange phase φ, not just 0 or π, in three dimensions. What would break: state counting, double occupancy, or the bunching factor? Argue concretely.

## Solutions

1. Swapping x₁ and x₂ in Ψ_S exchanges the two terms; the sum is unchanged, eigenvalue +1. In Ψ_A the terms exchange and the difference changes sign, eigenvalue −1.
2. Ψ_A(x, x) = (1/√2)[ψₐ(x)ψ_b(x) − ψₐ(x)ψ_b(x)] = 0. Ψ_S(x, x) = √2 ψₐ(x)ψ_b(x).
3. a ≠ b: (1/√2)[ψₐ(x₁)ψ_b(x₂) + ψₐ(x₂)ψ_b(x₁)]. a = b: ψₐ(x₁)ψₐ(x₂), because the two terms become identical and the 1/√2 would over-normalise by √2.
4. Distinguishable: 0.20 × 0.05 = 0.010 nm^-2. Symmetric: 0.020 nm^-2. Antisymmetric: 0.
5. Symmetric: 2 + 2 − 2 = 2 nm^2, RMS 1.41 nm. Antisymmetric: 2 + 2 + 2 = 6 nm^2, RMS 2.45 nm. Distinguishable: 4 nm^2, RMS 2.0 nm.
6. Total symmetry = (+1)(−1) = −1, antisymmetric, as required for electrons. This is the helium ground-state structure.
7. The total state must change sign under any pair exchange, including 1 and 3. All three in state a is forbidden: any pair exchange would leave the spatial state unchanged while demanding a sign flip, forcing the state to zero.
8. If the wavefunctions never overlap, the cross term ψₐ*(x₁)ψ_b*(x₂)ψₐ(x₂)ψ_b(x₁) is zero wherever either particle is found. Probabilities then match the distinguishable case, so distant identical particles behave as if labelled.

## Summary

For one particle in state a and another in state b, identical particles allow exactly two states: the symmetric sum and the antisymmetric difference of the two label assignments, each normalised by 1/√2 when a ≠ b. The relative sign is physical. Symmetric states bunch, with twice the coincidence density of distinguishable particles. Antisymmetric states vanish at coincidence and sit farther apart on average. Exchange swaps spin as well as position, so total symmetry is the product of spatial and spin symmetries. The resulting energy differences, with no new force, are the exchange interaction.

**What you can now do:** construct symmetric and antisymmetric two-particle states, normalise them correctly including the a = b case, and predict bunching, avoidance, and separation differences from the sign alone.

Forward link: Topic 3 answers which sign nature assigns to which particle. The answer is fixed by spin, and it splits all particles into bosons and fermions.
