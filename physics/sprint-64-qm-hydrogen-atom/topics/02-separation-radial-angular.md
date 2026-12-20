# Topic 2 — Separation of Variables: Radial and Angular Equations

A drumhead vibrates in patterns: some depend only on distance from the centre, some on angle around it, most on both. Hydrogen is similar. Its wavefunction factors into a part depending only on r and a part depending only on direction. That factorization is not an assumption. It is forced by the structure of the equation from Topic 1, and it is the machine that produces the quantum numbers n, l, and m. Understand the separation once and the rest of the sprint is bookkeeping.

## The product ansatz

**Separation of variables** means seeking solutions of product form

$$ ψ(r, θ, φ) = R(r) Y(θ, φ) $$

R is the **radial function**. It says how amplitude varies with distance from the proton. Y is the **angular function**, also called a spherical harmonic when normalized. It says how amplitude varies with direction. Substitute this product into the Schrödinger equation, divide through by R Y, and multiply by r^2. Terms depending only on r collect on one side. Terms depending only on θ and φ collect on the other. A function of r alone can equal a function of angles alone for all r, θ, φ only if both equal the same constant. That constant is written l(l+1), where l = 0, 1, 2, ... . The strange form l(l+1) is chosen because the angular equation then has clean solutions. It is not inserted physics. It is a label for the separation constant, and Topic 7 shows it measures angular momentum.

Two equations result. The **angular equation** is

$$ (1/sin θ) ∂/∂θ (sin θ ∂Y/∂θ) + (1/sin^2 θ) ∂^2Y/∂φ^2 + l(l+1) Y = 0 $$

The **radial equation** is

$$ (1/r^2) d/dr (r^2 dR/dr) + [ (2 m_e/(h/(2π))^2) (E + e^2/(4π ε₀ r)) − l(l+1)/r^2 ] R = 0 $$

Read them separately. The angular equation contains no E, no mass, no charge, no Coulomb constant. It is pure geometry: which angular patterns can live on a sphere. Its solutions exist, finite and single-valued, only for integer l ≥ 0 and a second integer m with −l ≤ m ≤ l. The radial equation contains E and the potential, plus the term l(l+1)/r^2 inherited from the angular part. Energy quantization comes from the radial equation. Directional structure comes from the angular equation. That division of labour is the key idea of this topic.

## Separating the angular part again

The angular function separates once more: Y(θ, φ) = Θ(θ) Φ(φ). The φ part obeys d^2Φ/dφ^2 = −m^2 Φ, with solutions proportional to exp(i m φ), where i is the square root of −1. Single-valuedness now bites. φ and φ + 2π are the same physical point, so exp(i m (φ + 2π)) must equal exp(i m φ). That requires exp(i m 2π) = 1, so m must be an integer: ..., −2, −1, 0, 1, 2, ... . A non-integer m would give the wavefunction two values at one point. Nature does not forbid it by decree. The mathematics of a function on a circle forbids it.

The θ part then admits finite solutions at the poles θ = 0 and θ = π only when |m| ≤ l. So each l allows exactly 2l + 1 values of m. For l = 0: m = 0 only. For l = 1: m = −1, 0, +1. For l = 2: five values. Count them. That count, 2l + 1, will become the number of orbitals in a subshell and, doubled by spin, the capacity pattern behind the periodic table.

The normalized angular functions are the **spherical harmonics**, written Y_l^m(θ, φ). The simplest are worth seeing. For l = 0, m = 0: Y is constant, 1/sqrt(4π). No direction is preferred. The state is spherically symmetric. For l = 1, m = 0: Y is proportional to cos θ. It is positive above the xy-plane, negative below, zero in the plane. For l = 1, m = ±1: Y is proportional to sin θ exp(±i φ), concentrated near the xy-plane, zero along the z axis. Chemists take real combinations of the m = ±1 pair to get orbitals pointing along x and y. Same physics, rotated description. Topic 6 draws these.

## The radial equation and the effective potential

Rewrite the radial equation using u(r) = r R(r). The substitution removes the first-derivative term and gives an equation that looks like the one-dimensional Schrödinger equation from earlier sprints:

$$ − ((h/(2π))^2/(2 m_e)) d^2u/dr^2 + V_eff(r) u = E u $$

with the **effective potential**

$$ V_eff(r) = − e^2/(4π ε₀ r) + ((h/(2π))^2/(2 m_e)) l(l+1)/r^2 $$

The second term is the **centrifugal barrier**. It is repulsive, grows as 1/r^2, and exists whenever l > 0. An electron with angular momentum cannot sit at the nucleus. Its radial function is pushed outward, and near r = 0, R behaves as r^l. For l = 0 there is no barrier, and R is finite at the origin. Only s states, l = 0, have nonzero probability density at the nucleus. That fact has measurable consequences: the hyperfine splitting of hydrogen, the 21 cm line used by radio astronomers, comes from electron density at the proton in the ground state. It also controls which nuclear decays and captures can happen.

$$ E_n = − 13.6 eV / n^2, n = 1, 2, 3, ... $$

Topic 4 derives the constant and uses the formula. Note what is absent: E depends on n alone, not on l or m. That degeneracy is special to the pure 1/r potential. In other atoms, electron-electron repulsion breaks it, and l starts to matter for energy. Remember that. It is the hinge between hydrogen and the periodic table.

$$ ∫_{0}^{∞} |R(r)|^2 r^2 dr = 1 $$

then ψ is normalized overall. The quantity |R|^2 r^2 dr is the probability that the electron's distance lies between r and r + dr, regardless of direction. Topic 5 plots it.

Bound radial solutions, finite at the origin and decaying at infinity, exist only for E_n = −13.6 eV/n^2 with integer n ≥ l + 1. Topic 4 uses that result. Energy depends on n alone, not l or m, a special Coulomb degeneracy broken by screening in other atoms.

> **Misconception:** "Separation of variables is a mathematical trick that approximates the true wavefunction." Wrong. For a spherically symmetric potential it is exact. Every solution can be built from products R(r) Y(θ, φ), and superpositions of such products describe general states, including ones that are not stationary. Approximation enters elsewhere: fixed proton, no relativity, no spin. Do not blame the factorization.

## Worked examples

**Example 1 — allowed m values.** For l = 3, list m and count states. m = −3, −2, −1, 0, +1, +2, +3. Count: 2l + 1 = 7. These seven angular patterns share the same l and, in hydrogen at fixed n, the same energy.

**Example 2 — centrifugal barrier size.** At r = 0.053 nm, compute the barrier term for l = 1. Use (h/(2π))^2/(2 m_e) = 3.81 eV Å^2, where 1 Å = 0.1 nm. r = 0.53 Å, so r^2 = 0.281 Å^2. Barrier = 3.81 × 2 / 0.281 = 27.1 eV. Compare Coulomb term there, −27.2 eV. They nearly cancel at that radius for l = 1, so V_eff is near zero and the electron is pushed to larger r where the barrier, falling as 1/r^2, loses to attraction. Check units: eV Å^2 divided by Å^2 gives eV. Correct.

**Example 3 — why m must be an integer.** Suppose m = 1/2. Then Φ(φ) = exp(i φ/2). At φ = 0, Φ = 1. At φ = 2π, the same point, Φ = exp(i π) = −1. The wavefunction would be both 1 and −1 at one point, and probability density arguments cannot rescue a function that is not a function. Rejected. Integer m gives exp(i m 2π) = 1. Accepted.

## Calculation exercises

1. For l = 0, 1, 2, 4, list allowed m values and the count 2l + 1 in each case.
2. A state has l = 2. What is the smallest allowed n? List all (n, l) pairs with n = 3.
3. Compute the centrifugal barrier term at r = 1.0 Å for l = 1 and l = 2, using (h/(2π))^2/(2 m_e) = 3.81 eV Å^2.
4. Compute V_eff at r = 1.0 Å for l = 1, combining Coulomb term −14.4 eV at that radius with your barrier from Exercise 3.
5. Show that Φ(φ) = exp(i m φ) with m = −2 is single-valued, by evaluating Φ(0) and Φ(2π).
6. Near r = 0, R behaves as r^l. For l = 0, 1, 2, state whether probability density |ψ|^2 at the nucleus is zero or nonzero, ignoring angular factors.
7. The radial probability weight is |R|^2 r^2. If R is constant near the origin for l = 0, how does shell probability scale with r for small r? What does that imply for probability exactly at r = 0?
8. Hydrogen energies are E_n = −13.6/n^2 eV. Compute E_1, E_2, E_3, and the gaps E_2 − E_1 and E_3 − E_2. State the pattern in words.

## Essay prompts

1. The angular equation contains no physics constants. Explain why that is expected, and what it tells you about which features of atoms are geometry and which are dynamics.
2. A student wants l = 1, m = 2 because "more angular momentum should fit in more ways." Show precisely which boundary condition fails and where.
3. Degeneracy of hydrogen energies in l is special to the 1/r potential. Predict, with reasoning, what happens to that degeneracy in helium, and what observable would reveal it.

## Solutions

1. l = 0: m = 0, count 1. l = 1: m = −1, 0, 1, count 3. l = 2: m = −2 to 2, count 5. l = 4: m = −4 to 4, count 9.
2. Smallest n is l + 1 = 3. For n = 3: (3, 0), (3, 1), (3, 2). l = 3 is forbidden at n = 3.
3. l = 1: 3.81 × 2 / 1.0 = 7.62 eV. l = 2: 3.81 × 6 / 1.0 = 22.9 eV.
4. V_eff = −14.4 + 7.62 = −6.78 eV at r = 1.0 Å for l = 1.
5. Φ(0) = 1. Φ(2π) = exp(−i 4π) = 1. Same value at the same point. Single-valued.
6. l = 0: R finite, density nonzero at nucleus. l = 1: R proportional to r, density zero. l = 2: R proportional to r^2, density zero, more strongly suppressed.
7. Shell probability scales as r^2 dr for small r. Probability of being exactly at a point r = 0 is zero, as for any single point, even though density there is maximal.
8. E_1 = −13.6 eV, E_2 = −3.40 eV, E_3 = −1.51 eV. Gaps: 10.2 eV and 1.89 eV. Levels crowd together as n grows, approaching zero, the ionization limit.

## Summary

Spherical symmetry lets ψ factor exactly as R(r) Y(θ, φ). The angular equation is pure geometry and yields integers l ≥ 0 and m with |m| ≤ l, 2l + 1 patterns per l. The radial equation is a one-dimensional problem in an effective potential: Coulomb attraction plus a centrifugal barrier proportional to l(l+1)/r^2. Its bound solutions exist only at E_n = −13.6 eV/n^2 with n ≥ l + 1. Energy depends on n alone in hydrogen. Only l = 0 states touch the nucleus.

**What you can now do:** explain where each quantum number comes from, list allowed (n, l, m) combinations, compute centrifugal barrier energies, and state which boundary condition forbids a proposed state.

Forward link: Topic 3 names and counts the quantum numbers systematically, including spin, and defines shells, subshells, and degeneracy.
