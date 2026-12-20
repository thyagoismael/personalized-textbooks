# Topic 1 — A System in Thermal Contact with a Reservoir

Put a small metal block, a cup of coffee, or one gas molecule in a room. The room barely notices it. The small thing, however, does not settle at one fixed microscopic energy: collisions keep handing energy in and taking it out. Sometimes it holds more than average, sometimes less. The question of this sprint is precise: *how often* does it hold each amount? The answer is one of the most useful formulas in physics, and it comes from counting, not from a new force.

Recall the previous sprint. A **microstate** is one complete microscopic arrangement: positions and momenta of every particle, or the exact quantum state. A **macrostate** is what we specify coarsely: energy, volume, particle number, temperature. **Multiplicity** Ω is the number of microstates compatible with a macrostate, and entropy is S = k_B ln Ω, with Boltzmann's constant k_B = 1.381 × 10⁻²³ J/K. For an isolated system, all accessible microstates are taken as equally likely. That equal-probability rule is the starting postulate of statistical mechanics.

## The setup: small system plus large reservoir

A **reservoir** (also called a heat bath) is a body so large that exchanging the energies in our problem does not measurably change its temperature. A **system in thermal contact** with it can exchange energy, but not particles and not volume work in this topic: the walls are fixed and impermeable, only heat flows. The pair, system plus reservoir, is isolated, so total energy is fixed:

$$E_total = E + E_R = constant$$

Here E is the system's energy in some particular microstate and E_R is the reservoir's energy. If the system takes more, the reservoir keeps less, joule for joule. That bookkeeping is the whole mechanism.

Now count. Fix one specific microstate of the small system, with energy E. The reservoir then has energy E_total − E, and it can be in Ω_R(E_total − E) microstates. Because the combined system is isolated, each combined microstate is equally likely. So the probability of that system microstate is proportional to how many reservoir microstates remain available:

$$P(specific\ system\ microstate\ with\ energy\ E) \propto \Omega_R(E_total - E)$$

Read that slowly. A high-energy state of the small system is not forbidden by any force. It is *rare* because it leaves the reservoir with less energy, and a reservoir with less energy has fewer microstates. Probability is multiplicity of everything else.

## From multiplicity to temperature

Take logarithms and use S_R = k_B ln Ω_R:

$$ln\ P \propto (1/k_B)\ S_R(E_total - E)$$

The system is small, so E is tiny compared with E_total. Expand S_R around E_total, keeping the first term that depends on E:

$$S_R(E_total - E) \approx S_R(E_total) - E\ (dS_R/dE_R)$$

The derivative is the definition of temperature from the last sprint, 1/T = dS/dE at fixed volume and particle number. So:

$$S_R(E_total - E) \approx S_R(E_total) - E/T$$

$$P \propto exp(S_R/k_B) \propto exp(-E/(k_B T))$$

The constant part exp(S_R(E_total)/k_B) is the same for every system microstate and drops into normalisation. What survives is the exponential penalty exp(−E/(k_B T)). Topic 2 names and uses it; here, understand where it came from: a Taylor expansion of the reservoir's entropy, valid because the reservoir is large.

Three conditions were used, and each matters. First, the combined system is isolated, so equal probability applies. Second, the reservoir is large, so its temperature is constant and the expansion stops at the linear term; if the "reservoir" were the same size as the system, T would shift as energy moved and the simple exponential would fail. Third, the coupling is weak: system and reservoir exchange energy but their interaction energy is negligible, so energies add. A molecule strongly bound to a wall is not a clean example; a gas in a room is.

## What temperature means in this picture

Temperature is not "average energy" by definition here. It is the exchange rate between energy and entropy in the reservoir: 1/T = dS_R/dE_R. A hot reservoir gains little entropy per joule added, so taking a joule from it costs little multiplicity, so the system can often hold extra energy. A cold reservoir gains much entropy per joule, so removing a joule destroys many of its microstates, and the system is almost always found in its lowest states. That is the mechanical meaning behind "cold things sit in their ground state."

Note also what did *not* enter: no assumption about what the small system is made of. It can be an atom, a magnet, a resistor, a defect in a crystal. Provided the three conditions hold, the same exponential weights its microstates. That universality is why this sprint can jump from gases to semiconductors to chemical reactions.

## Worked example

A system can be in a ground microstate with E = 0 or one excited microstate with E = ε, in contact with a reservoir at temperature T. Compare probabilities.

Solution: P_excited / P_ground = exp(−ε/(k_B T)) / exp(0) = exp(−ε/(k_B T)). If ε = k_B T, the ratio is exp(−1) = 0.368. If ε = 5 k_B T, the ratio is exp(−5) = 0.0067. If ε = 0.1 k_B T, the ratio is 0.905, nearly equal.

Check: as T grows, ε/(k_B T) shrinks and the ratio approaches 1 — a very hot reservoir does not care about a fixed small ε. As T approaches 0, the ratio approaches 0. Both limits are physically right, which is a stronger check than the arithmetic.

## A numerical feel for k_B T

At T = 300 K, k_B T = 4.14 × 10⁻²¹ J per particle, or 0.0259 eV. Per mole, RT = 2494 J/mol ≈ 2.5 kJ/mol, using R = 8.314 J/(mol·K). Memorise these two numbers. Almost every estimate in this sprint is "compare the energy with k_B T (or RT)". A chemical bond of 300 kJ/mol is about 120 RT at room temperature: thermally breaking it outright is hopeless. A weak interaction of 2.5 kJ/mol is about 1 RT: thermal motion rearranges it constantly. Much of practical chemistry and materials science is that comparison done honestly.

> **Misconception:** "The system settles at the energy where its own entropy is maximum." No. The small system alone is not isolated; its energy fluctuates. What is maximised, in the counting sense, is the total multiplicity, and the reservoir's loss of microstates is what penalises high E. Judging the system alone is the same system-only error as judging a freezer's entropy alone in the second-law sprint.

> **Misconception:** "A reservoir must be huge in absolute terms." It must be huge *compared with the system and the energies exchanged*. A litre of water is an excellent reservoir for a thermometer bulb and a poor one for a kettle element. Size is relative to the problem.

## Exercises

### Calculation

1. Compute k_B T in joules and in electron-volts at 273 K and at 1000 K. (1 eV = 1.602 × 10⁻¹⁹ J.)
2. Compute RT in kJ/mol at 300 K and at 350 K.
3. A two-state system has ε = 0.050 eV. Find P_excited/P_ground at 300 K.
4. The same system as in Question 3: at what temperature is the ratio exactly 0.50?
5. A reservoir's entropy increases by 0.020 J/K when it gains 6.0 J at fixed volume. Find its temperature.
6. A system microstate has E = 3 k_B T. By what factor is it less probable than a microstate with E = 0, all else equal? Repeat for E = 10 k_B T.
7. Taking 1.0 × 10⁻²⁰ J from a reservoir at 300 K: by what factor does the reservoir's multiplicity change? Use ΔS = −E/T and Ω ∝ exp(S/k_B).
8. A bond energy is 150 kJ/mol. Express it as a multiple of RT at 300 K, and estimate exp(−that multiple).

### Essay

1. Explain to a shopkeeper, without equations, why a small object in a warm room sometimes holds extra energy but rarely holds a lot extra. Use the idea of counting arrangements, not "heat wants to spread."
2. Which of the three conditions (isolated pair, large reservoir, weak coupling) fails first if the "system" is half the gas in a sealed box and the "reservoir" is the other half? What would go wrong with the exponential?
3. Temperature was defined here through dS/dE. Explain why a hot reservoir is *generous* and a cold one *stingy* in terms of microstates per joule.

## Solutions

1. At 273 K: k_B T = 3.77 × 10⁻²¹ J = 0.0235 eV. At 1000 K: 1.38 × 10⁻²⁰ J = 0.0862 eV. Check: both scale linearly with T; 1000/273 ≈ 3.66 and 0.0862/0.0235 ≈ 3.67.
2. RT = 2494 J/mol ≈ 2.49 kJ/mol at 300 K; 2910 J/mol ≈ 2.91 kJ/mol at 350 K.
3. ε/(k_B T) = 0.050/0.0259 = 1.93. Ratio = exp(−1.93) = 0.145.
4. exp(−ε/(k_B T)) = 0.50 gives ε/(k_B T) = ln 2 = 0.693, so k_B T = 0.050/0.693 = 0.0721 eV, T = 0.0721/(8.617 × 10⁻⁵ eV/K) ≈ 837 K.
5. 1/T = ΔS/ΔE = 0.020/6.0 = 0.00333 K⁻¹, so T = 300 K.
6. exp(−3) = 0.0498, about 20 times less probable. exp(−10) = 4.5 × 10⁻⁵, about 22,000 times less probable.
7. ΔS = −1.0 × 10⁻²⁰/300 = −3.33 × 10⁻²³ J/K. ΔS/k_B = −2.41. Multiplicity multiplies by exp(−2.41) = 0.090. Removing about 2.4 k_B T of energy cuts the reservoir's microstates by a factor of about 11.
8. 150/2.494 ≈ 60. exp(−60) ≈ 8.8 × 10⁻²⁷. Direct thermal breaking is negligible; reactions need lower-barrier paths (Topic 8).

## Summary

A small system in thermal contact with a large reservoir does not have a fixed energy; it has probabilities. Each of its microstates is weighted by the reservoir multiplicity left over, Ω_R(E_total − E), and expanding the reservoir entropy gives the exponential exp(−E/(k_B T)). Temperature enters as the reservoir's entropy-per-joule exchange rate. The comparison scale is k_B T ≈ 0.0259 eV at 300 K, or RT ≈ 2.5 kJ/mol.

What you can now do: derive the exponential weight from counting, state its three conditions, and compare any energy with k_B T or RT to judge whether thermal motion can supply it.

Forward: Topic 2 turns the weight into the Boltzmann factor and probability ratios; the full machinery is formalised in stat-partition-functions.
