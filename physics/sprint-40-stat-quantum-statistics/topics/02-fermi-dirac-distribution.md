# Topic 2 — The Fermi-Dirac Distribution

Cool a metal toward absolute zero and its electrons do not settle into the lowest state and stop. They cannot: one electron per state. They stack up, filling state after state, like water filling a tank to a definite level. Warm the metal and only electrons near the surface of that stack can move to empty states above; the deep ones are locked in by the absence of anywhere to go. The Fermi-Dirac distribution is the precise statement of that picture: the average occupation of a state of energy ε at temperature T. Almost everything about metals and semiconductors is this one function multiplied by a density of states.

First, two definitions. The **chemical potential** μ is the energy cost of adding one particle to the system at constant temperature and volume; equivalently, the energy at which adding a particle is neither favoured nor penalised. In grand-canonical language (PHYS-039), a state in contact with a reservoir at temperature T and chemical potential μ is occupied with weights involving exp(−(ε−μ)/k_B T). The **Fermi-Dirac distribution** is the average occupation of one fermionic state:

$$ f(ε) = 1 / (exp((ε−μ)/k_B T) + 1) $$

Here k_B = 1.381 × 10⁻²³ J/K, T is absolute temperature, ε and μ are energies. The "+1" in the denominator is Pauli exclusion, compressed into one symbol. Without it you would have the classical Boltzmann factor exp(−(ε−μ)/k_B T), which can exceed 1 and would happily put many particles in one state.

## Reading the function

The argument x = (ε−μ)/k_B T measures energy relative to μ in thermal units. At ε = μ, x = 0 and f = 1/2 exactly, at any temperature. That is a definition worth memorising: **μ is the energy where occupation is one half.** Well below μ, x is large and negative, exp(x) is tiny, and f approaches 1: states are full. Well above μ, x is large and positive and f approaches exp(−x), small: states are nearly empty, with a Boltzmann-like tail. The transition from full to empty happens over an energy window of a few k_B T around μ. At T = 300 K, k_B T = 1.381 × 10⁻²³ × 300 = 4.14 × 10⁻²¹ J = 0.0259 eV, using 1 eV = 1.602 × 10⁻¹⁹ J. Room temperature smears the occupation edge by only about a fortieth of an electron-volt. Compared with Fermi energies of several eV in metals (Topic 3), that is a sharp edge with a slightly soft rim.

Numbers fix the shape. f at x = −5, −2, −1, 0, 1, 2, 5 is 0.993, 0.881, 0.731, 0.500, 0.269, 0.119, 0.0067. Notice the symmetry f(μ+δ) = 1 − f(μ−δ): the probability a state δ above μ is occupied equals the probability a state δ below μ is empty. Electrons above μ and holes below μ come in matched amounts when the density of states is symmetric, an idea semiconductors exploit directly. Notice also how fast the tails die: five k_B T above μ, occupation is under 1%. Thermal excitation in a metal is a surface effect in energy space.

At T = 0 the function becomes a step: f = 1 for ε < μ(0), f = 0 for ε > μ(0). The zero-temperature chemical potential μ(0) is called the **Fermi energy** E_F, and the filled stack of states below it is the **Fermi sea** (Topic 3). At low but nonzero T, μ shifts slightly from E_F; for a metal the shift is of relative order (k_B T/E_F)², about (0.026/7)² ≈ 1.4 × 10⁻⁵ for copper at 300 K, utterly negligible for most engineering. People therefore say "the Fermi level" for μ at working temperature and E_F interchangeably in metals. In semiconductors μ sits in a band gap and moves substantially with temperature and doping; there the distinction matters and the full function is the daily tool of device physics.

## Where the formula comes from

The derivation is short and worth owning. One fermionic state has two possibilities: empty (n = 0, energy 0) or occupied (n = 1, energy ε). In contact with a reservoir at T and μ, the grand-canonical weights are 1 for empty and exp(−(ε−μ)/k_B T) for occupied. The average occupation is the occupied weight divided by the sum of weights: exp(−x)/(1+exp(−x)) = 1/(exp(x)+1). That is the whole derivation. The same two-line method with n = 0, 1, 2, ... gives Bose-Einstein in Topic 5, and with Boltzmann weights gives the classical distribution. If you remember the method, you never need to memorise the three formulas separately; you can rebuild them.

This derivation also shows what f is: an average over time or over many identical states, not a fraction of an electron. A state with f = 0.3 contains one electron 30% of the time, or 30% of such states are occupied at an instant. Charge is never smeared into thirds. Averages are what macroscopic measurements see, because a metal contains about 10²³ electrons and fluctuations average out.

## Using it: occupation times density of states

To get measurable quantities, multiply f(ε) by the density of states g(ε), the number of single-particle states per unit energy, and integrate. Particle number N = ∫ g(ε) f(ε) dε. Total energy U = ∫ ε g(ε) f(ε) dε. For free electrons in a box, g(ε) ∝ √ε, with spin included: g(ε) = (V/2π²)(2m/ħ²)^(3/2) √ε, where ħ = h/(2π), h = 6.626 × 10⁻³⁴ J·s, V is volume, m electron mass 9.11 × 10⁻³¹ kg. You do not need to derive g(ε) here; you need to know it grows as √ε, vanishes at ε = 0, and counts states including both spins. Most errors in this subject are factor-of-two errors from spin or from using g(ε) per unit volume versus total. State which one you are using, every time.

A practical reading skill: given a band diagram or a density of states plot, sketch f(ε) on the same energy axis. Where g is large and f near 1, many electrons; where f has fallen to near 0, none, however many states exist; the action — conduction, heat capacity, optical absorption — is where f is changing, within a few k_B T of μ. This one sketch explains why insulators do not conduct (μ in a gap, no states near μ to move into) and why metals do (states at μ, partially filled at the rim).

> **Misconception:** "At room temperature electrons in copper have thermal energy (3/2)k_B T ≈ 0.039 eV, like a gas." Wrong by two orders of magnitude. Most conduction electrons in copper have energies up to E_F ≈ 7.0 eV even at T = 0, because exclusion stacked them there. Temperature only rearranges the top ~0.026 eV slice. The classical gas picture is exactly what Topic 4 shows failing for heat capacity.

> **Misconception:** "The Fermi level is a physical surface or a shelf inside the metal." It is an energy, not a place. Electrons at the Fermi energy are spread throughout the metal's volume; "sea" and "surface" refer to energy space (more precisely momentum space), not to the top layer of atoms. Polishing the metal does not change E_F; changing its electron density does.

## Worked checks

**Check 1 — occupation at a stated energy.** Copper, E_F = 7.0 eV, T = 300 K, k_B T = 0.0259 eV. Occupation of a state at ε = E_F + 0.10 eV: x = 0.10/0.0259 = 3.86, f = 1/(exp(3.86)+1) = 1/(47.5+1) = 0.021. About 2% occupied. A state 0.10 eV below E_F: by symmetry f = 0.979. Check the limiting cases: at ε = E_F, f = 0.5; far below, f → 1. Both satisfied.

**Check 2 — how sharp is the edge?** The occupation falls from 0.9 to 0.1 between x = −2.20 and x = +2.20 (solve 1/(e^x+1) = 0.9 gives e^x = 1/9). So the 10–90% width is 4.4 k_B T = 4.4 × 0.0259 = 0.114 eV at 300 K, against E_F = 7.0 eV: under 2% of the sea depth. At 3000 K the width is 1.14 eV and the edge is genuinely soft. Temperature scale for degeneracy is T_F = E_F/k_B ≈ 81,000 K for copper (Topic 3); 300 K is 0.4% of that.

**Check 3 — Boltzmann tail.** A state 0.50 eV above μ at 300 K: x = 19.3, f ≈ exp(−19.3) = 4.1 × 10⁻⁹. The +1 is irrelevant in the tail; Fermi-Dirac and Boltzmann agree there. This is why semiconductor conduction-band electrons, sitting well above μ, can often be treated classically even though they are fermions. The statistics that matters is decided by (ε−μ)/k_B T, not by particle species alone.

**Check 4 — units and scale.** μ and ε must be in the same units as k_B T. If ε is in eV, use k_B = 8.617 × 10⁻⁵ eV/K, so k_B T at 300 K is 0.0259 eV directly. Mixing joules and electron-volts in one exponent is the standard way to get nonsense; the exponent must be dimensionless, and checking that catches the error.

Engineering use, stated plainly: every transistor, diode, solar cell, and thermocouple calculation is Fermi-Dirac occupation applied to a band structure. Doping silicon moves μ; bias voltage splits μ between two regions; current flows because occupation differs on the two sides of a junction. If you later study electronics seriously, this function is the equivalent of Ohm's law: assumed, not re-derived, and used daily.

## Calculation exercises

1. Compute f(ε) for x = (ε−μ)/k_B T equal to −3, 0, and +3. Verify the symmetry f(−x) = 1 − f(x) numerically.
2. At T = 300 K, a state lies 0.052 eV above μ. Compute x and f. Repeat for 0.052 eV below μ.
3. At what energy above μ (in units of k_B T, then in eV at 300 K) does f fall to 0.01? To 0.001?
4. A metal has E_F = 5.5 eV (silver). At T = 1000 K, compute k_B T in eV and the 10–90% width of the Fermi edge in eV. Compare with E_F.
5. Using the two-weight derivation, write the average occupation if a state could hold at most 2 particles with energies 0, ε, 2ε for n = 0, 1, 2. Evaluate it at ε = μ. (This is a fictitious particle; the method is the point.)
6. In a semiconductor at 300 K, μ lies 0.20 eV below the conduction-band edge E_c. Compute f(E_c) exactly and with the Boltzmann approximation exp(−(E_c−μ)/k_B T). How large is the error?
7. The Fermi temperature of sodium is about 37,600 K (E_F = 3.24 eV). Compute T/T_F at 300 K and the fraction of the sea depth thermally smeared, roughly k_B T/E_F.
8. A state has f = 0.75 at T = 300 K. Find (ε−μ) in eV. Is the state above or below μ?

## Essay prompts

1. Explain to a shopkeeper why heating a copper wire to 300 K barely changes most of its electrons, using the tank-of-water picture, and state where that picture misleads.
2. "The +1 in Fermi-Dirac is a small correction to Boltzmann statistics." Attack or defend, with numbers: when is it negligible, when does it change the answer by orders of magnitude?
3. μ is defined by f(μ) = 1/2. Why is a definition based on half-occupation useful in practice, for metals and for semiconductors, even though no state need sit exactly at μ?

## Solutions

1. x = −3: f = 1/(e⁻³+1) = 0.953. x = 0: 0.500. x = +3: 1/(e³+1) = 0.047. And 0.953 = 1 − 0.047, symmetry confirmed.
2. x = 0.052/0.0259 = 2.01, f = 1/(e^2.01+1) = 0.118. Below μ: x = −2.01, f = 0.882. Two k_B T from μ already means roughly 88/12, not 50/50.
3. f = 0.01 gives e^x = 99, x = 4.60, so 4.60 × 0.0259 = 0.119 eV above μ. f = 0.001 gives e^x = 999, x = 6.91, 0.179 eV. The tail is short in eV at room temperature.
4. k_B T = 8.617 × 10⁻⁵ × 1000 = 0.0862 eV. Width = 4.4 × 0.0862 = 0.379 eV, about 7% of E_F = 5.5 eV. Even at 1000 K the sea is mostly intact; silver melts at 1235 K long before degeneracy lifts.
5. Weights 1, e^(−x), e^(−2x) with x = (ε−μ)/k_B T; average n = (e^(−x) + 2e^(−2x))/(1 + e^(−x) + e^(−2x)). At ε = μ, x = 0: n = (1+2)/(1+1+1) = 1. Half of the maximum 2, as symmetry suggests. Real fermions stop at n = 1; bosons never stop (Topic 5).
6. x = 0.20/0.0259 = 7.72. Exact f = 1/(e^7.72+1) = 4.43 × 10⁻⁴. Boltzmann: e^(−7.72) = 4.44 × 10⁻⁴. Error about 0.04%: negligible. This justifies classical treatment of conduction electrons when μ is well below the band edge.
7. T/T_F = 300/37,600 = 0.0080. k_B T/E_F = 0.0259/3.24 = 0.0080, the same number, as it must be since T_F = E_F/k_B. Under 1% of the sea is thermally active.
8. f = 0.75 gives e^x = 1/3, x = −1.10, so ε−μ = −1.10 × 0.0259 = −0.0285 eV: the state is 0.029 eV below μ. Occupation above one half always means below μ.

## Summary

The Fermi-Dirac function f(ε) = 1/(exp((ε−μ)/k_B T)+1) gives the average occupation of a fermionic state; the +1 is Pauli exclusion. μ is the half-occupation energy, the edge width is a few k_B T (0.026 eV at 300 K), the tail above μ is Boltzmann-like, and at T = 0 the function is a step up to the Fermi energy. You can now compute occupations, edge widths, and tail probabilities, and rebuild the formula from two grand-canonical weights. Forward: Topic 3 fills the Fermi sea to get E_F from electron density and the degeneracy pressure that supports metals and white dwarfs.
