# Topic 4 — Internal Energy and Heat Capacity

Heat a metal block and its temperature rises by an amount set by its heat capacity: how much energy must be added per degree. Microscopically, added energy redistributes the system among its microstates, populating higher ones. This topic shows that internal energy U and heat capacity C_V are the first and second temperature derivatives of ln Z, and that C_V measures energy fluctuations. That last fact is practical: measure the noise, learn the heat capacity; or compute the heat capacity, predict the noise. It also explains why heat capacities fall to zero at low temperature — frozen-out states cannot absorb energy.

## U from the first derivative

Topic 2 derived ⟨E⟩ = −∂ln Z/∂β. With β = 1/(kT), equivalent forms are

U = −∂ln Z/∂β = kT² ∂ln Z/∂T (at fixed V, N).

Use whichever variable the model hands you. If Z is written in β, differentiate in β; if in T, use the kT² form and do not drop the kT² factor — it is the most common algebraic slip here. Units check: ln Z dimensionless, ∂/∂β has units of energy (since β is inverse energy), so U has units of energy. In the T form, kT² × (1/T) = kT, also energy. Both pass.

U is an average, and it inherits the arbitrary energy zero: shifting all energies by E₀ shifts U by E₀ and leaves every measurable heat flow unchanged. What experiments measure is ΔU between states, or derivatives such as C_V. Keep that in mind when a model predicts a large negative U: it usually means the zero sits high, not that the system is exotic.

## C_V from the second derivative, and fluctuations

The heat capacity at constant volume is C_V = (∂U/∂T)_{V,N}: energy that must be supplied as heat per degree of temperature rise, when no expansion work is done. Differentiating U = −∂ln Z/∂β once more and converting variables gives

C_V = Var(E)/(kT²), where Var(E) = ⟨E²⟩ − ⟨E⟩².

This is a fluctuation–response relation: the response of U to heating is governed by how much E already fluctuates at fixed T. Physically, raising T slightly reweights probabilities toward higher states; the size of the shift depends on the spread of energies present to be reweighted. A system locked in one state (Var = 0) cannot absorb heat without a temperature jump — C_V = 0. A system with a broad energy distribution absorbs readily.

Consequences follow immediately. C_V ≥ 0 always, because a variance cannot be negative: heating a stable system at constant volume never lowers its temperature. Any model predicting negative C_V in the canonical ensemble is broken or describes a system that cannot be in equilibrium with a reservoir (self-gravitating systems are the famous exception, outside canonical assumptions). Also, C_V → 0 as T → 0 for systems with a gap above the ground state: populations freeze into the ground state, fluctuations die exponentially, and there is nothing to absorb heat. This is the microscopic reason behind the third law's requirement that heat capacities vanish at absolute zero, and why cooling gets harder the colder you go: each degree removed near 0 K carries almost no energy, but refrigerator COP also collapses.

For a macroscopic system C_V is extensive, of order Nk: each particle contributes order k. One mole with C_V = 3R ≈ 25 J/(mol·K) is the Dulong–Petit value for a solid (Topic 5). The relative energy fluctuation then is √Var/U ~ √(kT²C_V)/U; with C_V ~ Nk and U ~ NkT this is ~1/√N, recovering Topic 2's sharpness estimate from a different route. Consistency between routes is a good check that no factor of N was lost.

## Reading a heat-capacity curve

C_V(T) is a fingerprint of the energy-level structure. Each set of levels with spacing ΔE "turns on" when kT becomes comparable to ΔE: below that, frozen, contributing nothing; around kT ~ ΔE, a rise (for a two-level system, a peak — the Schottky anomaly, Topic 5); well above, a classical plateau where equipartition holds and each quadratic degree of freedom contributes (1/2)k per particle. Measuring C_V versus T therefore spectroscopically reveals level spacings without optics: rotational spacings in gases turn on at tens of kelvin, vibrations at hundreds to thousands. Engineers use the same curves in reverse: thermal mass of a structure at its operating temperature is C_V (or C_p) at that T, and using a room-temperature value for a cryogenic or furnace calculation can be wrong by factors, not percent.

Distinguish C_V from C_p, heat capacity at constant pressure, which is larger because some heat pays for expansion work: C_p − C_V = Nk for an ideal gas, small corrections for liquids and solids. Partition-function differentiation at fixed V gives C_V directly; C_p needs the equation of state as well. Lab data are usually C_p; model predictions are usually C_V. Comparing them without conversion manufactures fake discrepancies of order R per mole in gases.

> **Misconception:** "Heat capacity is a material constant." It is a function of T, sometimes a strong one. Diamond at 300 K has far below the Dulong–Petit value because its vibrational spacings are large; at low T every solid's C_V falls roughly as T³. Quote a heat capacity without its temperature and you have quoted half a fact.

> **Misconception:** "U = (3/2)NkT is the internal energy formula." That is one result, for a monatomic ideal gas (Topic 6). A solid near room temperature has U ≈ 3NkT; a two-level system saturates at ε/2 per particle. U comes from the level structure through Z, not from a universal formula.

## Worked checks

**Check 1 — two-level U and C_V.** Z = 1 + e^(−βε), U = ε/(e^(βε) + 1). At βε = 1: U = 0.269ε. C_V = k(βε)² e^(βε)/(e^(βε) + 1)²; at βε = 1, C_V = k × 0.197. Fluctuation check: Var(E) = 0.197ε² from Topic 2, and Var/(kT²) with ε = kT gives 0.197k. Matches. Limits: T → 0, U → 0, C_V → 0 exponentially; T → ∞, U → ε/2 (saturation: equal populations, no more energy can be stored), C_V → 0 again because U stops rising. A bounded spectrum must give a C_V peak in between.

**Check 2 — power-law Z.** Suppose Z ∝ T^(aN) with a a number (ideal gas has a = 3/2 from translation). Then U = kT² × aN/T = aNkT and C_V = aNk, constant. Power law in T means classical equipartition behaviour: U linear in T. Whenever a model's Z is a power of T, expect constant C_V; exponentials in Z signal freeze-out.

**Check 3 — fluctuation from measured C_V.** One mole of solid, C_V = 25 J/K at 300 K. Var(E) = kT²C_V = 1.381 × 10⁻²³ × 9 × 10⁴ × 25 = 3.1 × 10⁻¹⁷ J², so the standard deviation is 5.6 × 10⁻⁹ J. Against U ~ 3RT ≈ 7500 J, relative fluctuation ~7 × 10⁻¹³. Temperature of a mole-sized sample is defined to twelve digits by equilibrium statistics; observed thermometer noise is instrumental, not fundamental, at this size. Shrink to a nanoparticle of 10⁴ atoms and the relative fluctuation grows to ~10⁻², and "the temperature" itself wobbles — a real design issue in nanoscale thermal devices.

## Calculation exercises

1. Z = 1 + e^(−βε) with βε = 0.5. Compute U/ε and C_V/k.
2. A model gives ln Z = N[ln V + (3/2) ln T + const]. Compute U and C_V for N particles. Identify the system.
3. One mole of gas has C_V = (5/2)R. Compute Var(E) and the standard deviation of E at 300 K. Compare with U = (5/2)RT.
4. Two-level system with ε = 0.010 eV. At what T is βε = 2.4 (near the C_V peak)? Use kT = 0.0259 eV at 300 K.
5. Show from C_V = Var(E)/(kT²) that C_V cannot be negative, and state the physical meaning in one sentence.
6. A system has U = aT⁴ (radiation-like, a constant) at fixed V. Compute C_V and its T-dependence. What happens as T → 0?
7. N independent two-level systems, βε = 1. Compute total U and C_V in terms of N, ε, k. For N = 6.02 × 10²³ and ε = k × 300 K, give C_V in J/K.
8. A calorimeter measures C_p = 29 J/(mol·K) for a gas at 300 K. Estimate C_V and the ratio C_p/C_V. Which molecular structure does this suggest?

## Essay prompts

1. Explain to a shopkeeper why a cold block near absolute zero barely warms when given a tiny amount of heat — wait, check the direction: does it warm easily or hardly? Resolve this carefully using C_V → 0, and state which everyday intuition it violates.
2. "Fluctuations and heat capacity are the same physics." Explain the fluctuation–response idea in words, with one measurement consequence.
3. A vendor claims a material with negative heat capacity for thermal storage. Using this topic, write the two questions you would ask and the likely explanations if the measurement is real.

## Solutions

1. U/ε = 1/(e^0.5 + 1) = 1/2.649 = 0.378. C_V/k = (0.5)² e^0.5/(e^0.5 + 1)² = 0.25 × 1.649/7.02 = 0.0588. Small, because at βε = 0.5 populations are already near equal and U is near saturation.
2. U = kT² × N(3/2)/T = (3/2)NkT. C_V = (3/2)Nk. Monatomic ideal gas (translation only), Topic 6.
3. C_V = 2.5 × 8.314 = 20.8 J/K. Var = kT²C_V = 1.381 × 10⁻²³ × 9 × 10⁴ × 20.8 = 2.59 × 10⁻¹⁷ J²; standard deviation 5.1 × 10⁻⁹ J. U = 2.5 × 8.314 × 300 = 6240 J. Relative fluctuation ~8 × 10⁻¹³, negligible.
4. kT = ε/2.4 = 0.00417 eV. T = 300 × 0.00417/0.0259 ≈ 48 K. The Schottky peak sits near T ≈ 0.42ε/k.
5. Var(E) = ⟨(E − ⟨E⟩)²⟩ ≥ 0 and kT² > 0, so C_V ≥ 0. Physically, supplying heat at constant volume cannot lower the equilibrium temperature of a system in contact with a reservoir.
6. C_V = dU/dT = 4aT³, vanishing as T³ when T → 0. Consistent with freeze-out; radiation in a cavity and low-T solids share this form for different microscopic reasons.
7. U = 0.269Nε, C_V = 0.197Nk. With N = 6.02 × 10²³, Nk = R = 8.314 J/K, so C_V = 0.197 × 8.314 = 1.64 J/K. Small next to typical molar heat capacities because only one two-level degree per particle is active and partly saturated.
8. C_V ≈ C_p − R = 29 − 8.3 = 20.7 J/(mol·K) ≈ (5/2)R, ratio ≈ 1.40. Diatomic gas with rotation active, vibration frozen — air at room temperature.

## Summary

U = −∂ln Z/∂β = kT²∂ln Z/∂T and C_V = (∂U/∂T)_V = Var(E)/(kT²). Heat capacity is therefore nonnegative, vanishes as states freeze out at low T, plateaus classically when kT exceeds level spacings, and measures equilibrium energy fluctuations. You can now extract U and C_V from any Z, convert between fluctuation size and heat capacity, and read level structure off a C_V(T) curve. Forward: Topic 5 applies the machinery to the two model systems that recur everywhere — the two-level system and the harmonic oscillator.
