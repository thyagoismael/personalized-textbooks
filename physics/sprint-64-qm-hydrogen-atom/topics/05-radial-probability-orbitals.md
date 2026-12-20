# Topic 5 — Radial Wavefunctions and Probability Clouds

Ask where the electron in ground-state hydrogen is, and the honest answer is a distribution, not a point. Measure many identically prepared atoms and the distances form a pattern: never exactly at the nucleus as a shell, most often near 0.053 nm, sometimes twice that, rarely ten times that. This topic reads that pattern from the radial wavefunction. It is where the word orbital earns its keep, and where density-versus-shell-probability confusion gets settled for good.

## The radial functions

Solving the radial equation gives R(r) for each (n, l). The first few, with a₀ the Bohr radius, are

$$ R_10(r) = 2 a₀^(-3/2) exp(−r/a₀) $$

$$ R_20(r) = (2 a₀)^(-3/2) (2 − r/a₀) exp(−r/(2 a₀)) $$

$$ R_21(r) = (2 a₀)^(-3/2) (r/(sqrt(3) a₀)) exp(−r/(2 a₀)) $$

Notation R_nl: first subscript n, second l. Read the structure. An exponential exp(−r/(n a₀)) sets the overall reach: higher n, slower decay, larger atom. A polynomial in r gives the radial nodes, zeros at finite r, count n − l − 1 as promised in Topic 3. R_20 vanishes at r = 2 a₀, its one radial node. R_21 has no finite zero except at the origin, where the factor r enforces the centrifugal suppression of Topic 2. R_10 is largest at r = 0 and decays monotonically. Every radial function is a compromise between polynomial growth, node structure, and exponential decay. None has a hard edge. The atom fades out. Any picture with a sharp boundary is a contour chosen for display, usually enclosing 90% of probability. Ask what percentage a textbook orbital picture encloses. If the caption does not say, the picture is decoration.

An **orbital** is a one-electron spatial wavefunction ψ_nlm, or loosely the probability cloud |ψ|^2 it defines. It is not a path, not a shell surface, not a container. The cloud language is useful if you remember it describes measurement statistics for one electron, not a smeared charge substance. One measurement finds one point. Many measurements build the cloud.

## Probability density versus radial probability

**Probability density** |ψ|^2 is probability per unit volume. For 1s, ψ = R_10 Y_00 with Y_00 = 1/sqrt(4π), giving

$$ ψ_100 = (1/sqrt(π a₀^3)) exp(−r/a₀) $$

Density is maximal at the nucleus: |ψ(0)|^2 = 1/(π a₀^3). With a₀ = 5.29 × 10^-11 m, that is about 2.15 × 10^30 per cubic metre. Huge number, tiny volume. It does not mean the electron sits in the nucleus.

**Radial probability density** P(r) = |R(r)|^2 r^2 is probability per unit radial distance: P(r) dr is the probability that distance from the nucleus lies between r and r + dr, any direction. For 1s,

$$ P(r) = (4 r^2/a₀^3) exp(−2 r/a₀) $$

The r^2 shell factor kills P at the origin, exponential kills it at large r, and the maximum sits between. Differentiate, or know the result: most probable radius is exactly a₀. Bohr's radius survives, not as an orbit radius, but as the peak of the radial distribution. The **expectation value** of r, the average over measurements, is larger: mean r = 1.5 a₀ for 1s. Peak and mean differ because the distribution has a long tail outward. Report which one you mean. Engineering specifications that confuse peak, mean, and maximum cause real failures in other fields too. Here the discipline is the same.

General results worth memorizing: mean radius grows roughly as n^2 a₀, with correction depending on l. For circular states l = n − 1, P(r) peaks near n^2 a₀ and is relatively narrow, the closest quantum analogue of a Bohr orbit, though still a cloud with angular nodes. For s states, inner peaks near the nucleus persist even at high n, one reason s electrons penetrate screening and bind tighter in many-electron atoms, Topic 8.

Compute probabilities by integrating P(r). The probability that 1s electron lies inside r = a₀ is about 32%. Inside 2 a₀, about 76%. Inside 3 a₀, about 94%. So a sphere of radius a₀, often drawn as the atom, contains less than a third of the probability. Size statements about atoms need a definition: most probable radius, mean radius, 90% radius, or covalent radius from bond lengths. They differ by factors of two or three. When a datasheet or textbook quotes atomic size without definition, treat the number as approximate.

## Nodes and penetration

Radial nodes divide the cloud into inner and outer regions with zero probability density on the nodal sphere. The 2s electron is sometimes inside r = 2 a₀, in a small inner peak, and mostly outside, in a larger outer peak peaking near 5 a₀, mean radius 6 a₀. The 2p electron has no radial node, P(r) peaks at 4 a₀, mean radius 5 a₀. Compare carefully. Same n, same hydrogen energy, different distributions. The 2s state penetrates closer to the nucleus, sampling stronger attraction, while also extending farther out. In hydrogen the energy balance ties exactly. In sodium or any screened atom, penetration wins and 2s-like s states bind tighter than p states. That single fact explains much of the periodic table's filling order.

Expectation values formalize averages. For any function of r, average is ∫_{0}^{∞} f(r) P(r) dr. Average of 1/r for hydrogen states is 1/(n^2 a₀), giving average potential energy −13.6/n^2 × 2... precisely, mean V = −27.2/n^2 eV, twice total energy, the virial result used since Topic 1. Average kinetic energy is +13.6/n^2 eV. You can trust those without integrating, and use them as checks on any numerical simulation, including the practical project.

> **Misconception:** "Probability density is highest at the nucleus, so the electron is usually inside the nucleus." Wrong. Density is per unit volume. The volume near the nucleus is tiny, shell probability P(r) goes to zero at r = 0, and the most probable distance is a₀, about 10^4 nuclear radii away. Proton radius is near 0.84 fm, a₀ is 52900 fm. The electron does have small probability inside the proton volume, which matters for hyperfine splitting, but usually is false by an enormous factor.

## Worked examples

**Example 1 — most probable radius for 2p.** P(r) for R_21 is proportional to r^4 exp(−r/a₀), since |R|^2 brings r^2 exp(−r/a₀) and shell factor adds r^2. Maximize: derivative of ln P is 4/r − 1/a₀ = 0, so r = 4 a₀ = 0.212 nm. Mean radius is 5 a₀, larger, tail again. Check against n^2 a₀ = 4 a₀. Peak matches the Bohr-style estimate for this l = n − 1 state.

**Example 2 — probability inside a₀ for 1s, estimate by integration result.** P(r) = (4 r^2/a₀^3) exp(−2r/a₀). Integrating 0 to a₀ gives 1 − 5 exp(−2) = 1 − 0.677 = 0.323. About 32%, as quoted. Sanity check: peak is at a₀, distribution skewed outward, so less than half inside the peak radius. Correct behaviour.

**Example 3 — density at nucleus versus shell probability.** |ψ_100(0)|^2 = 1/(π a₀^3). Probability inside a tiny sphere of radius 0.01 a₀ is roughly density times volume: (1/(π a₀^3)) × (4π/3)(0.01 a₀)^3 = (4/3) × 10^-6. About one in a million measurements finds the electron within 1% of a Bohr radius. Maximum density, negligible total probability. Both statements true, different quantities.

## Calculation exercises

1. For 1s, evaluate P(r) at r = a₀ in units of 1/a₀, using P(r) = (4 r^2/a₀^3) exp(−2r/a₀).
2. Show P(r) for 1s is maximal at r = a₀ by differentiating ln P or P itself.
3. Mean radius of 1s is 1.5 a₀, most probable is a₀, 90% radius is about 2.66 a₀. Convert all three to nanometres and state which you would quote as atomic size, with your definition.
4. R_20 has a node at r = 2 a₀. State radial node counts and node positions you can infer for 3s from n − l − 1, without solving. What extra information would you need for exact positions?
5. For 3d, l = 2 = n − 1, P(r) peaks near n^2 a₀. Compute that radius in nanometres and compare with 1s peak.
6. Probability that 1s electron lies beyond 3 a₀ is about 6%. Estimate probability beyond 5 a₀ using the formula 1 − probability inside, with inside probability 1 − exp(−2x)(1 + 2x + 2x^2) for x = r/a₀.
7. Compute average potential energy for n = 2 from mean V = −27.2/n^2 eV, and average kinetic energy from total E_2. Verify the virial ratio.
8. An orbital diagram shows a hard sphere labelled 1s with radius a₀. Criticize it quantitatively using probabilities from this topic, and propose a better caption.

## Essay prompts

1. Explain to a chemistry student why density maximum at the nucleus and most probable radius a₀ are compatible. Use shells, volumes, and one numerical comparison.
2. 2s and 2p have the same hydrogen energy but different radial distributions. Argue which binds tighter in a screened atom and identify the physical mechanism, penetration, in terms of P(r).
3. Atomic size has no unique value. Discuss three definitions, where each is used, and one engineering or chemistry error that follows from mixing them.

## Solutions

1. P(a₀) = (4/a₀) exp(−2) = 4 × 0.135/a₀ = 0.541/a₀. Units: probability per length. Correct.
2. ln P = constant + 2 ln r − 2r/a₀. Derivative: 2/r − 2/a₀ = 0 gives r = a₀. Second derivative negative. Maximum.
3. Most probable: 0.0529 nm. Mean: 0.0794 nm. 90% radius: 0.141 nm. Any is defensible with definition stated; for collision or bonding estimates the larger, probability-enclosing radius is usually more honest.
4. 3s radial nodes: 3 − 0 − 1 = 2. Exact positions need the explicit R_30 polynomial roots, not just the count. Count comes from quantum numbers, positions from solving.
5. Peak near 9 a₀ = 0.476 nm, nine times the 1s peak radius. Size scales as n^2.
6. x = 5: inside = 1 − exp(−10)(1 + 10 + 50) = 1 − 61 × 4.54 × 10^-5 = 1 − 0.00277 = 0.997. Beyond 5 a₀: about 0.28%. Tail dies fast.
7. Mean V = −27.2/4 = −6.8 eV. Total E_2 = −3.4 eV, so mean kinetic = +3.4 eV. Potential is twice total, kinetic is minus total. Virial holds.
8. Sphere radius a₀ contains only 32% of probability, and density does not stop at its surface. Better caption: contour or sphere enclosing stated percentage, for example 90% probability sphere radius 2.66 a₀, with cloud fading beyond.

## Summary

Radial functions combine polynomial nodes with exponential decay exp(−r/(n a₀)). Orbitals are probability clouds, not paths or containers with edges. Probability density |ψ|^2 is per volume and peaks at the nucleus for s states. Radial probability P(r) = |R|^2 r^2 is per distance, vanishes at the origin, and peaks at finite radius: a₀ for 1s, 4 a₀ for 2p, near n^2 a₀ generally. Mean radius exceeds most probable radius. Radial nodes number n − l − 1, and s-state penetration explains later energy ordering in screened atoms.

**What you can now do:** distinguish density from shell probability, find most probable radii, estimate enclosed probabilities, read node structure from quantum numbers, and criticize orbital pictures quantitatively.

Forward link: Topic 6 adds direction: s, p, and d angular shapes, nodal planes, and orientation.
