# Topic 3 — The Ising Model (Introduction)

Strip a magnet to the bare minimum that still orders. Keep atoms on a regular lattice — a line, a square grid, a cubic grid. Replace each atomic moment by a single number, s = +1 (up) or s = −1 (down). Let neighbours prefer to agree: every neighbouring pair that agrees lowers the energy, every pair that disagrees raises it. Add temperature, which randomises. That is the Ising model, proposed by Wilhelm Lenz in 1920 and solved in one dimension by his student Ernst Ising in 1925. It looks too crude to describe iron, and in detail it is. Its value is different: it is the simplest system in which a continuous phase transition can be studied exactly or numerically with no uncontrolled approximations, and — Topic 7's surprise — its critical behaviour is quantitatively the same as that of real magnets and fluids.

The energy of a configuration of spins s_i (i labels lattice sites) is

$$E = −J Σ_<ij> s_i s_j − h Σ_i s_i$$

The first sum runs over neighbouring pairs, each pair counted once. J is the **coupling constant**, an energy: if J is positive, aligned neighbours (s_i s_j = +1) contribute −J, anti-aligned contribute +J, so alignment is favoured — a **ferromagnet**. If J is negative, anti-alignment is favoured, an antiferromagnet, which we mostly set aside. The second term is the coupling to an external field: h is an energy per spin (magnetic moment times field, bundled into one symbol), and h positive favours s_i = +1. Temperature enters through the Boltzmann weight of Topic 38: a configuration of energy E occurs with probability proportional to exp(−E/(k_B T)). Low temperature: low-energy, aligned configurations dominate. High temperature: the exponential is near 1 for all configurations, entropy wins, spins point randomly, m ≈ 0. The competition between J, which orders, and k_B T, which disorders, sets a transition temperature of order J/k_B. That dimensional estimate is the first thing to internalise: T_c is J/k_B times a pure number that depends on the lattice.

Each spin has z neighbours: z = 2 for a chain, 4 for a square lattice, 6 for a simple cubic lattice. The fully aligned ground state (all up, h = 0) has energy per spin −zJ/2. The factor 1/2 is bookkeeping: each bond is shared by two spins, so counting z bonds per spin double-counts. For a square lattice, energy per spin is −2J; for a chain, −J. Flipping one spin in an aligned background breaks z bonds, each going from −J to +J, costing ΔE = 2zJ: 4J in a chain, 8J on a square lattice, 12J in a cubic lattice. At temperature T such a flip is suppressed by the Boltzmann factor exp(−2zJ/(k_B T)). Ordering survives while k_B T is small compared with these flip costs — but collective flips of whole regions, not single spins, are what finally destroy order, which is why T_c is lower than naive single-flip estimates suggest.

## Dimension decides whether order exists

The Ising model's sharpest lesson is that dimension matters qualitatively. In one dimension (a chain), there is no transition at any nonzero temperature: m = 0 for all T above 0. Ising's original solution showed this, and the reason is visible without solving anything. Flip a long segment of a chain: you create only two domain walls, costing 4J total however long the segment is, while the number of places to put such a segment grows with system size, giving an entropy gain that wins at any T above zero. Disorder is cheap in 1D because walls are points. In two dimensions, a domain wall is a line whose cost grows with its length, and order survives up to a finite T_c. Lars Onsager solved the 2D model exactly in 1944, one of the landmark calculations of physics: k_B T_c/J = 2.269 for the square lattice. In three dimensions there is no exact solution, but numerical simulation gives k_B T_c/J ≈ 4.51 for the cubic lattice. Mean-field theory (Topic 4) will predict k_B T_c = zJ, that is 2J, 4J, 6J in one, two, three dimensions — wrong in 1D entirely (it predicts a transition that does not exist), and too high in 2D and 3D, because it ignores the fluctuations that help destroy order. Remember those three numbers; they grade every approximation in this sprint.

Finite systems need care. A finite Ising model at h = 0 has average magnetisation exactly zero at every temperature, because for every configuration with magnetisation m there is a flipped twin with −m of equal energy and equal probability. Spontaneous symmetry breaking is a statement about the infinite-system limit, or in practice about a large system observed for times short compared with the (astronomically long) time to flip the whole sample. Simulations therefore measure |m|, or apply a tiny field, or watch one symmetry-broken state. This is not a technicality: it is why "the magnetisation below T_c" always implicitly means the magnitude in one chosen state, in a system large enough that flipping wholesale does not happen on experimental timescales.

> **Misconception:** "The Ising model is a toy, so its results do not apply to real materials." Its details (spins restricted to up/down, only neighbour coupling) are crude, and T_c for a real material cannot be read off from it. But near a continuous transition, where fluctuations span enormous numbers of atoms, microscopic details stop mattering and the Ising model's critical exponents match real uniaxial magnets and fluids to high precision (Topic 7). Toy in construction, exact in the universal quantities.

> **Misconception:** "Below T_c all spins point the same way." At any nonzero temperature some spins point against the majority; m = 0.6 means 80% up, 20% down. Order is a statistical majority, not unanimity. Only at T = 0 is the ground state fully aligned, and even then the all-down state is equally good.

## Worked checks

**Check 1 — ground-state energy.** Square lattice, N = 10,000 spins, J = 1.0 × 10⁻²¹ J. Energy per spin −2J, total E = −2.0 × 10⁻¹⁷ J. Estimate T_c from Onsager: T_c = 2.269 J/k_B = 2.269 × 10⁻²¹/(1.381 × 10⁻²³) = 164 K. Units check: J/k_B is joules divided by joules per kelvin, giving kelvin. A coupling of 10⁻²¹ J is realistic for a modest ferromagnet; iron's larger T_c means larger effective J.

**Check 2 — two-spin system exactly.** Two spins, one bond, h = 0. Configurations: up-up and down-down have E = −J; up-down and down-up have E = +J. With K = J/(k_B T), the partition function is Z = 2 exp(K) + 2 exp(−K) = 4 cosh K. Probability the pair is aligned: 2 exp(K)/Z = exp(K)/(2 cosh K). At K = 1 (T = J/k_B): probability = 2.718/(2 × 1.543) = 0.881. At high temperature K → 0, probability → 1/2, random. At low temperature K large, probability → 1. No sharp transition — two spins cannot have one; sharpness emerges only as N → infinity, another reason finite-size care matters.

**Check 3 — single flip cost versus T_c.** Square lattice: flipping one spin in an aligned sea costs 8J. At T_c, k_B T_c = 2.269J, so the Boltzmann factor is exp(−8/2.269) = exp(−3.53) = 0.029. Single flips are already uncommon at T_c, yet order still disappears there — proof that disordering is collective, through growing clusters and domain walls, not isolated flips. Any theory counting only single flips will overestimate T_c, as mean-field does.

How the model is used in practice: Monte Carlo simulation. Propose flipping a random spin, accept it always if it lowers energy, accept with probability exp(−ΔE/(k_B T)) if it raises energy (the Metropolis rule). Repeat millions of times; averages over the visited configurations give m(T), heat capacity, susceptibility. This is a buildable thing: a few dozen lines of code simulate a 100 × 100 lattice and show domains forming below T_c. If you program one thing from this sprint, program that; watching order emerge from two rules teaches more than rereading this topic.

## Calculation exercises

1. A cubic lattice (z = 6) has J = 2.0 × 10⁻²¹ J. Find ground-state energy per spin, and estimate T_c using k_B T_c = 4.51 J.
2. Compute the single-spin flip cost ΔE in units of J for chain, square, and cubic lattices. At k_B T = J, compute the Boltzmann factor exp(−ΔE/(k_B T)) for each.
3. For the two-spin system of Check 2, find the probability of alignment at K = 0.5 and K = 2.
4. A chain of 1000 spins is all up except one contiguous block of 200 down spins in the middle. How many domain walls are there, what is the energy cost relative to all-up, and what is m? Compare with 200 isolated down spins, no two adjacent: energy cost and m.
5. Iron has T_c = 1043 K. If iron were a cubic Ising model, what J would that imply? Compare with k_B T at room temperature, 300 K.
6. A square-lattice sample at h = 0 below T_c has measured |m| = 0.75. What fraction of spins point against the majority?
7. With field h = 0.1 J applied, compare energies of all-up and all-down states for N = 1000 spins on a square lattice. Which is favoured and by how much, in units of J? Why does any nonzero h remove the exact symmetry?
8. Mean-field predicts k_B T_c = zJ. Compute its percentage overestimate for square (exact 2.269 J/k_B) and cubic (4.51 J/k_B) lattices, and state its qualitative failure for the chain.

## Essay prompts

1. Explain why a 1D Ising chain cannot order at any nonzero temperature, using domain walls and entropy. Why does the same argument fail in 2D?
2. "A finite magnet at zero field has average m = 0 even below T_c, so symmetry breaking is an illusion." Resolve this: what limit, what timescale, and what measurement make the ordered state real?
3. The Ising spin can only point up or down; real atomic moments point any way. Argue when this crude restriction is harmless and when it would mislead, referring to what the order parameter's symmetry is.

## Solutions

1. Energy per spin = −zJ/2 = −3J = −6.0 × 10⁻²¹ J. T_c = 4.51 × 2.0 × 10⁻²¹/1.381 × 10⁻²³ = 653 K.
2. ΔE = 2zJ: chain 4J, square 8J, cubic 12J. Boltzmann factors at k_B T = J: exp(−4) = 0.018, exp(−8) = 3.4 × 10⁻⁴, exp(−12) = 6.1 × 10⁻⁶. Higher dimension protects order against single flips.
3. P = exp(K)/(2 cosh K). K = 0.5: 1.649/(2 × 1.128) = 0.731. K = 2: 7.389/(2 × 3.762) = 0.982. Alignment probability rises smoothly; no jump, as expected for two spins.
4. One block: two domain walls, each costing 2J, total 4J. m = (800 − 200)/1000 = 0.60. Isolated down spins: each has two disagreeing bonds, cost 4J per spin, total 800J, same m = 0.60. Same magnetisation, wildly different energy: clustering is cheap, which is why domains form and why 1D order fails.
5. J = k_B T_c/4.51 = 1.381 × 10⁻²³ × 1043/4.51 = 3.19 × 10⁻²¹ J. At 300 K, k_B T = 4.14 × 10⁻²¹ J, larger than J itself, yet iron is firmly ordered at room temperature because each spin has z = 6 neighbours and collective effects, not single-bond energy, set stability. Order-of-magnitude only; iron is not literally an Ising model.
6. Fraction down f satisfies m = 1 − 2f = 0.75, so f = 0.125. One spin in eight opposes the majority.
7. All-up: bond energy −2JN, field energy −hN, total −2000J − 100J = −2100J. All-down: −2000J + 100J = −1900J. All-up favoured by 200J = 2hN. With h nonzero, flipping all spins changes the field energy, so the two states are no longer equivalent: the symmetry the transition would break is already broken by hand.
8. Square: mean-field 4 versus exact 2.269, overestimate (4 − 2.269)/2.269 = 76%. Cubic: 6 versus 4.51, overestimate 33%. Chain: mean-field predicts k_B T_c = 2J, a transition where none exists at any T above 0 — a qualitative, not merely numerical, failure. Fluctuations matter most in low dimension.

## Summary

The Ising model puts spins s_i = ±1 on a lattice with energy E = −J Σ s_i s_j − h Σ s_i over neighbour pairs; J favours alignment, temperature disorders through Boltzmann weights, and T_c is of order J/k_B. Ground-state energy per spin is −zJ/2 and a single flip costs 2zJ. Dimension is decisive: no order in 1D at T above 0, exact k_B T_c/J = 2.269 in 2D (Onsager), about 4.51 in 3D. Finite systems at zero field average to m = 0; symmetry breaking is a large-system, long-timescale statement. You can now compute Ising energies, flip costs, small-system probabilities, and T_c estimates. Forward: Topic 4 builds mean-field theory, the first approximation that predicts a transition — and shows exactly where it overestimates and why.
