# Topic 6 — Entropy and Temperature: 1/T Is a Slope

Two metal blocks, one hot, one cold, pressed together inside insulation. Energy flows from hot to cold until both reach one temperature. Thermodynamics states this as the Clausius statement. Statistical mechanics must derive it, and the derivation also defines temperature from scratch: temperature is not primarily what a thermometer reads, nor average kinetic energy, but the reciprocal slope of entropy against energy. This topic makes that definition, shows equilibrium as slope equalisation, and checks it against the ideal gas and the Einstein solid.

Consider two systems A and B in thermal contact, isolated together, so total energy U = U_A + U_B is fixed, but energy can move between them. Total entropy is S_total = S_A(U_A) + S_B(U − U_A). Equilibrium is the split maximising S_total, equivalently maximising W_A × W_B, since S = k ln W. At the maximum, a small transfer δU from B to A changes total entropy by

$$\delta S_{total} = (dS_A/dU_A - dS_B/dU_B) \delta U = 0$$

for either sign of δU, which forces dS_A/dU_A = dS_B/dU_B. The quantity that equalises at equilibrium is therefore defined as 1/T:

$$1/T = dS/dU \quad \text{at fixed } V, N$$

That is the statistical definition of temperature. It automatically gives the zeroth law: if A and B each have the same dS/dU as a thermometer, they have the same value as each other. It also gives the direction of heat flow. If 1/T_A is larger than 1/T_B, meaning T_A is smaller, then transferring energy to A raises total entropy, so energy flows into the colder body. Heat flows hot to cold because that direction increases total multiplicity. No extra postulate is needed.

Read the definition physically. dS/dU measures how much entropy a system gains per joule added — how much its multiplicity multiplies when given a little energy. A cold system has steep slope: one joule opens proportionally many new arrangements, because it had few to begin with. A hot system has shallow slope: one more joule barely multiplies its already vast arrangements. Temperature is high when entropy is insensitive to energy. This is the precise content behind the earlier observation that heat added at low temperature carries more entropy, ΔS = Q_rev/T, than the same heat at high temperature. The two definitions agree because dS = dQ_rev/T at fixed volume is exactly 1/T = dS/dU with dU = dQ_rev.

Work it for the Einstein solid: N oscillators sharing q energy units of size ε, so U = qε and W = C(q+N−1, q). For large N and q, Stirling gives ln W ≈ (q+N) ln(q+N) − q ln q − N ln N. Differentiating with respect to U, remembering dq/dU = 1/ε:

$$1/T = (k/\varepsilon) \ln(1 + N/q)$$

Check the limits. As q approaches 0, ln(1+N/q) grows without bound, so 1/T is huge and T approaches 0: a crystal with almost no vibrational energy is cold, correct. As q becomes much larger than N, ln(1+N/q) ≈ N/q, so 1/T ≈ Nk/(qε) = Nk/U, giving U = NkT. That is equipartition: each oscillator holds average energy kT, half kinetic, half potential, the Dulong–Petit law for solids at high temperature, molar heat capacity 3R per mole of atoms once three directions are counted. One counting formula contains both the cold limit and the classical limit. At intermediate q it predicts heat capacity falling below 3R as temperature drops, which is measured in every solid; Einstein's model gets the trend, Debye's refinement gets the exact low-temperature curve.

The ideal gas checks the definition differently. Its entropy, from counting positions and momenta, contains the term (3/2)Nk ln U plus Nk ln V. Then 1/T = dS/dU = (3/2)Nk/U, so U = (3/2)NkT: the familiar monatomic ideal gas result. Average kinetic energy per molecule is (3/2)kT, so the school-level slogan "temperature measures average kinetic energy" is true for this system. But it is a derived special case, not the definition. For spins, radiation, and solids at low temperature, the slogan fails while 1/T = dS/dU keeps working. Trust the slope.

Negative temperature now falls out cleanly. For the two-state system past its multiplicity peak, dS/dU is negative, so T is negative. Heat-flow logic still holds: energy flows from the system with smaller 1/T to larger 1/T. A negative 1/T is smaller than any positive 1/T, so a negative-temperature system gives energy to any positive-temperature system. It is hotter than infinite temperature, where 1/T = 0. The ordering of hotness is by 1/T decreasing: +0 K is coldest, then ordinary temperatures rising, then infinite T, then negative T approaching −0 K as the hottest limit. Celsius intuition is useless here; slope intuition is exact.

> **Misconception:** "Temperature is the average kinetic energy of the particles, full stop." For a monatomic ideal gas, average kinetic energy is (3/2)kT, so the slogan works there. For a spin system with no kinetic energy at all, temperature is still perfectly defined by dS/dU, including negative values. For a solid at low temperature, average vibrational energy is not simply proportional to T. Kinetic energy is one carrier of entropy among others; the slope definition covers all carriers.

> **Misconception:** "Two bodies in equilibrium have equal entropy, or equal energy." They have equal dS/dU, equal temperature. A bathtub of water and a thimble of water at 300 K are in equilibrium with each other despite wildly different S and U. Equilibrium equalises the intensive slope, not the extensive totals. Confusing these is the root of many heat-flow errors.

## Worked checks

**Check 1 — two Einstein solids, slope version.** Each solid N = 10, total q = 20. Topic 2, exercise 7 found W_total largest at split (10,10), ratio about 850 over (0,20). Slope check: 1/T for a solid is (k/ε) ln(1 + 10/q). At q = 10: (k/ε) ln 2 = 0.693k/ε for both solids. Equal slopes, equilibrium, consistent. At split (5,15): slopes are (k/ε) ln 3 = 1.099k/ε and (k/ε) ln(1.667) = 0.511k/ε. The q = 5 solid has larger 1/T, is colder, and gains energy. Direction correct.

**Check 2 — temperature from q.** Einstein solid, N = 10²³ oscillators, ε = 1.0 × 10⁻²¹ J. If q = N, then 1/T = (k/ε) ln 2, so T = ε/(k ln 2) = 1.0 × 10⁻²¹/(1.381 × 10⁻²³ × 0.693) = 104 K. If q = 10N, T = ε/(k ln 1.1) = 1.0 × 10⁻²¹/(1.381 × 10⁻²³ × 0.0953) = 760 K. Ten times the energy, about 7.3 times the temperature, approaching the linear U = NkT regime where it would be exactly 10 times. The approach to linearity is visible in the numbers.

**Check 3 — heat flow direction by entropy.** System A at 300 K, system B at 600 K. Transfer 1 J from B to A: ΔS_A = +1/300 = 3.33 × 10⁻³ J/K, ΔS_B = −1/600 = −1.67 × 10⁻³ J/K, total +1.67 × 10⁻³ J/K. Positive, so the transfer is spontaneous. Reverse transfer gives negative total and does not happen spontaneously. This is dS = dQ_rev/T doing the same bookkeeping as multiplicity ratios: exp(ΔS_total/k) is the factor by which total multiplicity grows.

**Check 4 — spin temperature.** N spins, n up, U = nε. From S = k ln C(N, n) and Stirling, 1/T = (k/ε) ln((N−n)/n). At n = N/4: 1/T = (k/ε) ln 3, positive T. At n = N/2: ln 1 = 0, T infinite. At n = 3N/4: ln(1/3), negative T with the same magnitude. The formula is antisymmetric around half-filling, exactly as the multiplicity hill requires.

## Calculation exercises

1. Two systems have 1/T_A = 0.0040 K⁻¹ and 1/T_B = 0.0025 K⁻¹. Find T_A and T_B. Which way does heat flow when they are put in contact, and what happens to total entropy?
2. An Einstein solid has ε = 2.0 × 10⁻²¹ J and q = N/2. Compute T using 1/T = (k/ε) ln(1 + N/q). Repeat for q = 2N.
3. For the Einstein solid, show from 1/T = (k/ε) ln(1+N/q) that when q is much larger than N, U = NkT. Use ln(1+x) ≈ x for small x, and U = qε.
4. A monatomic ideal gas has S containing (3/2)Nk ln U. Derive U as a function of T. One mole at 300 K: compute U. Compare with (3/2)RT.
5. Spin system, ε = 1.85 × 10⁻²³ J, n = N/4. Compute T from Check 4's formula. Repeat for n = 0.49N and comment on the size of T near half-filling.
6. Transfer 100 J from a reservoir at 500 K to one at 250 K. Compute ΔS of each and the total. By what factor does total multiplicity change, in the form exp(x)? Give x.
7. System A: Einstein solid N = 10, q = 30. System B: N = 10, q = 10. Compute 1/T for each in units of k/ε, state which is hotter, and which gains energy on contact. What is the equilibrium split if total q = 40?
8. A body's entropy is S = a√U with a constant, at fixed V, N. Find T as a function of U, and U as a function of T. Does heat capacity rise or fall with T? (This form resembles a photon gas variant; the algebra is the point.)

## Essay prompts

1. Define temperature from entropy, then explain heat flow hot-to-cold as multiplicity maximisation. Where does the Clausius statement sit in this derivation — assumed, or derived?
2. "Temperature measures average kinetic energy." Give two systems where this fails and show how 1/T = dS/dU still assigns them a temperature, including one negative case.
3. Explain why equilibrium equalises temperature rather than entropy or energy, using a bathtub and a thimble of water. What would go wrong physically if equilibrium equalised total entropy instead?

## Solutions

1. T_A = 1/0.0040 = 250 K. T_B = 1/0.0025 = 400 K. Heat flows from B (hot) to A (cold). Total entropy increases until slopes equalise. Check by transfer: 1 J B to A gives ΔS = 1/250 − 1/400 = +0.0015 J/K, positive.
2. q = N/2: ln(1+2) = ln 3 = 1.099. T = ε/(k × 1.099) = 2.0 × 10⁻²¹/(1.517 × 10⁻²³) = 132 K. q = 2N: ln(1.5) = 0.405. T = 2.0 × 10⁻²¹/(5.60 × 10⁻²⁴) = 357 K. Four times the energy, 2.7 times the temperature; not yet in the linear regime.
3. For q much larger than N, N/q is small, ln(1+N/q) ≈ N/q. Then 1/T ≈ (k/ε)(N/q) = Nk/(qε) = Nk/U, so U = NkT. Equipartition recovered as the high-energy limit of counting.
4. 1/T = (3/2)Nk/U, so U = (3/2)NkT. One mole: (3/2)RT = 1.5 × 8.314 × 300 = 3741 J. Identical, as it must be.
5. n = N/4: 1/T = (k/ε) ln 3, T = ε/(k ln 3) = 1.85 × 10⁻²³/(1.517 × 10⁻²³) = 1.22 K. n = 0.49N: (N−n)/n = 0.51/0.49 = 1.041, ln = 0.0400, T = ε/(0.0400k) = 33.5 K. Near half-filling the slope is nearly flat, so T shoots up; small population changes near n = N/2 mean enormous temperature changes. Infinite T is just the flat top of the hill.
6. ΔS_hot = −100/500 = −0.20 J/K. ΔS_cold = +100/250 = +0.40 J/K. Total +0.20 J/K. Multiplicity multiplies by exp(ΔS/k) = exp(0.20/1.381 × 10⁻²³) = exp(1.45 × 10²²). The reverse flow would require multiplicity to shrink by that factor.
7. A: (k/ε) ln(1 + 10/30) = (k/ε) ln(1.333) = 0.288k/ε. B: (k/ε) ln 2 = 0.693k/ε. Smaller 1/T means hotter: A is hotter. Energy flows A to B. Equilibrium at equal slopes, identical solids, so q = 20 each.
8. 1/T = dS/dU = a/(2√U), so T = 2√U/a and U = (aT/2)² = a²T²/4. Heat capacity C = dU/dT = a²T/2, rising linearly with T. A system whose entropy grows as √U gets easier to heat, in energy terms, as it warms — opposite of the saturating spin system.

## Summary

Temperature is defined statistically by 1/T = dS/dU at fixed V, N: the entropy gained per joule added. Two systems in contact reach equilibrium when their slopes equalise, and heat flows from small 1/T (hot) to large 1/T (cold) because that increases total multiplicity. The Einstein solid gives 1/T = (k/ε) ln(1+N/q), recovering U = NkT at high energy; the ideal gas gives U = (3/2)NkT; spins give negative T past half-filling. You can now derive temperatures from entropy functions, predict heat-flow direction, and explain why equal temperature, not equal entropy, is equilibrium. Forward: Topic 7 uses multiplicity ratios to show why macroscopic irreversibility is, in practice, absolute.
