# Topic 3 — The Finite Square Well: Leakage and Bound States

A semiconductor quantum well is a thin layer of one material, say gallium arsenide 10 nm thick, sandwiched between layers of a wider-bandgap alloy. Electrons in the thin layer face walls not infinitely high but about 0.3 eV high. That finiteness changes everything quantitatively: the electron's wavefunction spills into the barrier layers, its energy drops below the infinite-well prediction, and only a handful of bound states exist. Above the wall height, states are not bound at all; the electron is free to leave. Every real well, atom, and nucleus behaves this way. The infinite well was scaffolding. This topic is the building.

## Setting up the finite well

Take V = 0 for |x| < L/2 (inside), V = V₀ for |x| > L/2 (outside). Centring the well at zero exploits symmetry. A **bound state** has E < V₀: classically the particle cannot escape, since outside it would need negative kinetic energy. Quantum mechanically it is mostly inside but not entirely.

Inside, the Schrödinger equation is the same as before, oscillatory solutions sin(kx) and cos(kx) with k = √(2mE)/(h/(2π)). Outside, V − E is positive, and the equation becomes d²ψ/dx² = +κ²ψ with:

$$ κ = √(2m(V₀ − E))/(h/(2π)) $$

Solutions are exponentials e^(κx) and e^(−κx). The growing exponential must be discarded on each side, or probability explodes at infinity. What remains is a decaying tail:

$$ ψ outside ∝ e^(−κ|x|) $$

This is an **evanescent wave**: it does not oscillate or transport probability current in a bound state; it simply dies away over the **penetration depth** 1/κ. For an electron with V₀ − E = 1 eV, κ = 5.12 nm⁻¹ and 1/κ = 0.20 nm. Memorise the electron scaling:

$$ κ(electron) ≈ 5.12 nm⁻¹ × √((V₀ − E)/1 eV), penetration depth ≈ 0.20 nm/√((V₀ − E)/1 eV) $$

Shallow binding, small V₀ − E, means long tails. A state bound by only 0.01 eV leaks 2 nm into the barrier. Deeply bound states barely leak at all.

## Matching conditions and quantisation

At each wall, ψ and its derivative dψ/dx must both be continuous. (A kink in ψ would mean infinite kinetic energy; a jump would be worse.) Matching an inside cosine (even states) or sine (odd states) to outside exponentials gives transcendental equations, solvable graphically or numerically. Their consequences matter more than their algebra:

First, energies are lower than infinite-well values, because leakage effectively widens the box: the wavefunction's arches spread over L + 2/κ rather than L. Second, there are only finitely many bound states. Roughly, the count is set by how many half-wavelengths fit before E reaches V₀; a useful estimate is N ≈ (L/π)√(2mV₀)/(h/(2π)), rounded up. Third, in one dimension there is always at least one bound state, however shallow the well. A 0.01 eV deep, 1 nm wide well still binds an electron, weakly, with a huge tail. In three dimensions this fails: a shallow spherical well may bind nothing, which is why some nuclei and molecules barely exist or do not.

Worked estimate: electron, L = 1 nm, V₀ = 5 eV. Infinite well would give E₁ = 0.376 eV, E₂ = 1.50 eV, E₃ = 3.38 eV, E₄ = 6.0 eV above the rim. Finite-well states sit lower, roughly E₁ ≈ 0.25 eV, E₂ ≈ 1.0 eV, E₃ ≈ 2.2 eV, and a fourth state may cling near the rim around 4 eV with a long tail, since lowering pulls E₄ below 5 eV. Count estimate: N ≈ (1/π) × 5.12 × √5 ≈ 3.6, so 4 states. The exact values need numerical solution, which the practical project does. The engineering lesson: infinite-well energies are upper bounds, and the error grows for states near the rim, exactly the states that leak, tunnel, and conduct.

## Above the rim: continuum states

For E > V₀ the outside solutions oscillate again. The particle is unbound, part of a **continuum** of states with any energy above V₀, like free particles slightly perturbed by the well. Bound states are discrete; continuum states are continuous. Atoms show the same structure: discrete lines below ionisation, continuous absorption above it. The boundary E = V₀ is where spectroscopy changes character, and where a bound electron becomes a free carrier in a device.

## Real wells: atoms, dots, heterostructures

An atom is a finite well with soft, sloped walls, the Coulomb potential. Its finite number of bound states, leaking tails, and ionisation continuum all follow the pattern here. Chemical bonding is tail overlap: two neighbouring wells share leaked wavefunction, and the shared state drops in energy. That sentence, made precise, is chemistry.

Semiconductor heterostructures are the engineered version. GaAs/AlGaAs wells with V₀ ≈ 0.3 eV and L = 10 nm, electron effective mass about 0.067 of free mass, have E₁ around 0.04 eV, below the infinite-well estimate 0.056 eV. Laser diodes use these wells: confine electrons and holes in the same thin layer, force them to recombine, tune wavelength by L. Quantum cascade lasers stack dozens of wells and barriers so electrons cascade down a staircase, emitting a photon at each step, tunnelling between wells (Topic 5) as part of normal operation.

Doping and defects create accidental finite wells in crystals, trapping carriers. A trap 0.5 eV deep holds an electron with tail 0.28 nm; thermal energy 0.026 eV rarely frees it, so traps degrade devices for years. Depth versus kT is the design comparison, every time.

> **Misconception:** "The electron inside a finite well sometimes climbs over the wall, using energy it does not have." No climbing occurs. The stationary state simply has amplitude outside; position measurement sometimes finds it there, with probability set by the tail integral. No energy is borrowed, no law is suspended. Tunnelling language, used carefully in Topic 5, describes transmission through a barrier, not a particle sneaking over it.

## Parity

Symmetric wells have states of definite **parity**: even ψ(−x) = ψ(x), or odd ψ(−x) = −ψ(x), alternating with n. Ground state even, first excited odd, and so on. Parity controls optical transitions: electric-dipole radiation flips parity, so transitions between same-parity states are forbidden, weak. Selection rules in spectroscopy are parity bookkeeping. When you see a missing spectral line, check parity before doubting the apparatus.

## Worked examples

**Example 1 — penetration depth.** Electron bound by V₀ − E = 0.25 eV. κ = 5.12 × √0.25 = 2.56 nm⁻¹. Depth 1/κ = 0.39 nm. Probability density falls as e^(−2κx), so at 0.39 nm into the barrier density is e⁻² = 0.135 of its wall value; at 1 nm, e^(−5.12) ≈ 0.006. Tails are short but not negligible at device scales, where barriers are 1–5 nm.

**Example 2 — counting bound states.** Electron, L = 2 nm, V₀ = 1 eV. N ≈ (L/π) × 5.12 × √1 = 2 × 5.12/3.14 ≈ 3.3, so about 4 bound states counting the shallowest, at least 3 solidly. Infinite-well E₁ = 0.094 eV, so levels are dense compared with the 1 eV depth. Widen or deepen and states multiply; narrow to 0.5 nm and N ≈ 0.8, meaning 1 state, weakly bound if V₀ is also small.

**Example 3 — effective width estimate.** L = 1 nm, V₀ − E₁ ≈ 4.7 eV, κ ≈ 11 nm⁻¹, tail 0.09 nm each side. Effective width ≈ 1.18 nm, so E₁ ≈ 0.376/(1.18)² ≈ 0.27 eV, close to the numerical 0.25 eV quoted earlier. Crude, fast, and honest about its error. Engineers estimate this way before running solvers.

## Calculation exercises

1. Electron, V₀ − E = 4 eV. Find κ and penetration depth.
2. Electron bound by 0.04 eV. Find penetration depth and comment on device implications if barriers are 2 nm apart.
3. Estimate the number of bound states: electron, L = 3 nm, V₀ = 0.5 eV.
4. Estimate the number of bound states: electron, L = 0.5 nm, V₀ = 2 eV.
5. A state has κ = 8 nm⁻¹. By what factor does |ψ|² fall 0.5 nm into the barrier?
6. Using effective width, estimate E₁ for electron, L = 2 nm, V₀ = 1 eV. Iterate once: guess E₁, compute κ, recompute.
7. Proton in a well, V₀ − E = 1 MeV. Scale κ from the electron value using mass ratio 1836 and energy ratio. Give penetration depth in fm.
8. A trap is 0.10 eV deep at room temperature, kT = 0.026 eV. Estimate the Boltzmann factor e^(−0.10/0.026) for thermal escape and state whether the trap holds carriers well.

## Essay prompts

1. Explain why finite-well energies are always below infinite-well energies, using leakage and effective width. Where is the discrepancy largest, and why does that region dominate device leakage?
2. "In one dimension any well binds." Explain what this means physically for a very shallow well, including the tail, and why three dimensions differ.
3. Chemical bonding as tail overlap: explain how two finite wells sharing leaked wavefunction produce a lower-energy shared state, and what happens as the wells are pulled far apart.

## Solutions

1. κ = 5.12 × 2 = 10.2 nm⁻¹. Depth = 0.098 nm, about 0.1 nm. Deeply bound, barely leaks.
2. κ = 5.12 × 0.2 = 1.02 nm⁻¹, depth ≈ 0.98 nm. Tails from wells 2 nm apart overlap strongly; states merge and split, the double-well coupling behind bonding and quantum-dot molecules.
3. N ≈ (3/π) × 5.12 × √0.5 ≈ 0.955 × 3.62 ≈ 3.5, so about 4 states.
4. N ≈ (0.5/π) × 5.12 × √2 ≈ 0.159 × 7.24 ≈ 1.15, so 2 states at most, second very shallow; possibly effectively 1.
5. Factor e^(−2κx) = e^(−8) ≈ 3.4 × 10⁻⁴. Density drops by about 3000 times in half a nanometre.
6. Infinite E₁ = 0.094 eV. Guess E₁ ≈ 0.07 eV, V₀ − E ≈ 0.93 eV, κ ≈ 4.9 nm⁻¹, tail 0.20 nm each side, effective width 2.4 nm, E₁ ≈ 0.376/(2.4)² = 0.065 eV. Consistent; answer ≈ 0.065 eV.
7. κ scales as √(m × energy). √(1836 × 10⁶) ≈ 42,800 times electron κ at 1 eV: κ ≈ 5.12 × 42,800 nm⁻¹ = 219,000 nm⁻¹ = 0.219 fm⁻¹. Depth ≈ 4.6 fm, nuclear scale. Correct order.
8. e^(−3.85) ≈ 0.021. About 2% thermal weight; the trap holds most carriers but leaks noticeably, worse when hot. A 0.5 eV trap gives e^(−19) ≈ 5 × 10⁻⁹, effectively permanent.

## Summary

Finite wells leak: outside, ψ decays as e^(−κ|x|) with κ = √(2m(V₀−E))/(h/(2π)), penetration depth 1/κ ≈ 0.20 nm/√((V₀−E)/eV) for electrons. Matching ψ and its slope quantises energies below infinite-well values, finitely many of them, alternating parity, with a continuum above V₀. Leakage is not a correction to ignore; it is bonding, trapping, and device operation.

**What you can now do:** compute κ and penetration depths, estimate bound-state counts and finite-well energies, and judge trap depth against kT.

Forward link: Topic 4 turns the well sideways: a single potential step, where particles arrive from one side and reflect or transmit.
