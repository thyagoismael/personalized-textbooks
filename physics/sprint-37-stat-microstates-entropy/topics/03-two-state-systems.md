# Topic 3 — Two-State Systems: The Coin and Spin Model

A fridge magnet, a memory bit, and a coin share a skeleton: each element has two possible states. Put N such elements together and you have the simplest system in statistical mechanics that still contains energy, temperature, heat capacity, and even negative temperature as a real, measurable phenomenon. This topic works the two-state system completely, because every later model — gas, crystal, radiation — is a variation on its logic with more states per particle.

Define the model. There are N fixed, distinguishable sites. Each site carries a spin that can point down, energy 0, or up, energy ε (epsilon), where ε is a fixed energy step, for example 2μB for a magnetic moment μ in a field B. A microstate lists every spin. A macrostate is fixed by n, the number of up spins. Total energy is U = nε. Multiplicity is the binomial count of Topic 2:

$$W(n) = C(N, n), \qquad U = n\varepsilon$$

Everything follows from those two lines. At n = 0, all spins down, U = 0, W = 1. As n rises toward N/2, W rises steeply to its maximum. Past N/2, W falls symmetrically, reaching W = 1 again at n = N, all spins up, U = Nε. The multiplicity as a function of energy is a hill: low at both energy extremes, enormous in the middle. That hill shape is the single most important picture in this sprint, described in words: ln W starts at 0, climbs with decreasing slope, peaks at U = Nε/2, then descends symmetrically to 0.

An isolated two-state system prepared at a given U stays at that U; its macrostate is fixed and nothing interesting happens. Interest comes from contact: put two such systems together, or one system in contact with a reservoir, and energy moves between them. The combined multiplicity is the product of the two multiplicities, and equilibrium is the energy split maximising that product. Topic 6 turns the slope of ln W against U into 1/(kT). Here, build intuition with numbers.

Take N = 100 spins, ε = 1 unit of energy for counting. W(50) is about 1.01 × 10²⁹. W(60) = W(40) is about 1.37 × 10²⁸, roughly seven times smaller. W(90) = C(100, 90) = C(100, 10) = 2.64 × 10¹³. W(100) = 1. Notice the asymmetry of intuition: moving from n = 50 to n = 60 costs a factor of about 7 in multiplicity, while moving from 90 to 100 costs a factor of 2.6 × 10¹³. Near the peak, multiplicity is flat — small energy changes barely matter. Near the edges, it is precipitous. A system near the peak can give up or accept a little energy with almost no multiplicity penalty; a system near the edge cannot. That difference in willingness to exchange energy is exactly what temperature measures.

Real numbers anchor the model. For an electron spin in a 1 tesla field, ε = 2μ_B B is about 1.85 × 10⁻²³ J. Compare kT at room temperature, 300 K: kT = 4.14 × 10⁻²¹ J, over 200 times larger. Thermal energy at 300 K therefore randomises electron spins in a 1 T field almost completely; the magnetisation is a small imbalance, of order ε/(2kT), about 0.2%. This is why ordinary paramagnetism is weak and why MRI needs large fields and detects a tiny excess of aligned nuclear spins. For nuclear spins ε is about 1000 times smaller still, and the imbalance at 1.5 T and body temperature is only a few parts per million — yet that is the signal MRI images. Small imbalance, huge N, measurable effect: the recurring bargain of statistical mechanics.

The two-state system also exposes a feature no gas has: an upper bound on energy. Because U cannot exceed Nε, the multiplicity eventually decreases as U increases. Temperature, defined through the slope of entropy against energy, then becomes negative on the far side of the hill. Negative temperature is not colder than zero; it is hotter than any positive temperature, in the precise sense that heat flows from a negative-temperature system to a positive-temperature one. It occurs in real spin systems prepared with more spins up than down, a population inversion, the same condition that makes lasers work. You do not need negative temperature for engineering, but it is a clean test of whether you understand temperature as a slope rather than as "amount of heat". Topic 6 returns to it.

Heat capacity follows too. At very low temperature nearly all spins sit down; adding a little energy flips a few spins and U rises slowly with T in a specific way. At very high temperature the populations saturate near half up, U approaches Nε/2, and adding more heat barely raises U because there are almost no more spins to flip — the heat capacity falls toward zero. Between, the heat capacity peaks when kT is comparable to ε. This bump, the Schottky anomaly, is measured in real solids with two-level defects and is a standard fingerprint in low-temperature physics. A model with one parameter ε predicts a measurable curve shape; that is what a good microscopic model is for.

> **Misconception:** "At high temperature all spins align with the field, because heat gives them energy to point up." The opposite happens. Alignment is the low-entropy, low-multiplicity condition. Heat randomises: as T rises, n approaches N/2 from below and alignment is destroyed. A permanent magnet loses its magnetisation when heated past its Curie point for exactly this counting reason, generalised to interacting spins.

> **Misconception:** "The macrostate n = 50 in 100 spins means the system sits exactly at 50 up and stays there." It fluctuates. In contact with a reservoir, n wanders around its average with a spread of order the square root of N. For N = 100 that spread is about 5 spins, easily visible. For N = 10²³ the relative spread is about 10⁻¹², invisible. Topic 4 makes this quantitative; it is why macroscopic variables look sharp.

## Worked checks

**Check 1 — small system, full table.** N = 4, ε = 1: n = 0,1,2,3,4 gives U = 0,1,2,3,4 and W = 1,4,6,4,1. ln W = 0, 1.386, 1.792, 1.386, 0. The slope of ln W against U between n = 0 and 1 is 1.386 per unit energy; between n = 1 and 2 it is 0.405; between 2 and 3, −0.405; between 3 and 4, −1.386. Slope falls monotonically and changes sign at the peak. Temperature will be the reciprocal of this slope, times 1/k.

**Check 2 — two systems sharing energy.** System A: N = 10 spins. System B: N = 10 spins. Total up spins fixed at 10, so total energy is fixed, but the split can vary. W_total(n_A) = C(10, n_A) × C(10, 10 − n_A). At n_A = 5: 252 × 252 = 63,504. At n_A = 2: 45 × 45 = 2025. At n_A = 0: 1 × 1 = 1. The equal split is 63,504 times as probable as the extreme split and 31 times as probable as the 2–8 split. Energy shares itself evenly between identical systems because that maximises total multiplicity. No force enforces fairness; counting does.

**Check 3 — unequal sizes.** A has N = 10 spins, B has N = 30 spins, total up spins 20. Equal energy per spin means n_A = 5, n_B = 15: W = C(10,5) × C(30,15) = 252 × 155,117,520 = 3.91 × 10¹⁰. Try n_A = 10, n_B = 10: W = 1 × C(30,10) = 30,045,015 = 3.0 × 10⁷, about 1300 times smaller. Equilibrium equalises the fraction of up spins, not the raw count, when systems differ in size. Equal fraction will become equal temperature in Topic 6.

**Check 4 — magnetisation estimate.** N = 10²³ electron spins, ε = 1.85 × 10⁻²³ J at 1 T, T = 300 K. Fractional imbalance is about ε/(2kT) = 1.85 × 10⁻²³/(2 × 4.14 × 10⁻²¹) = 0.0022. Excess up spins: about 2.2 × 10²⁰. Tiny fraction, enormous absolute number — measurable magnetisation from a 0.2% counting imbalance. Check the limiting cases: B = 0 gives ε = 0 and no imbalance; T approaching 0 gives full alignment. Both correct.

## Calculation exercises

1. N = 6 spins, ε = 2.0 × 10⁻²³ J. Tabulate U and W for n = 0 to 6. At which n is W largest?
2. N = 20 spins. Compute W(10) and W(20) and their ratio. (W(10) = 184,756 from Topic 1.)
3. Two systems, N = 10 each, total up spins 10. Compute W_total for splits (5,5), (4,6), and (3,7), and the probability of the (5,5) split among all splits. You may use C(10,4) = 210, C(10,3) = 120, and the sum over splits equals C(20,10) = 184,756.
4. A two-state system has N = 1000 spins and n = 500. Estimate ln W using Topic 2's formula. Repeat for n = 600 using the general Stirling form ln W ≈ N ln N − n ln n − (N−n) ln(N−n), and find the ratio W(500)/W(600).
5. Electron spins in a field of 0.10 T: ε = 1.85 × 10⁻²⁴ J. At T = 300 K estimate the fractional imbalance ε/(2kT). Repeat at T = 3 K and comment on why low temperature helps magnetisation measurements.
6. A system of N = 50 spins has n = 48 up. Compute W. A second identical system has n = 2 up; compute its W. If the two are put in contact with total n fixed at 50, which direction does energy flow, and what is the equilibrium split?
7. For N = 4, using Check 1, compute the slope of ln W against U on each step and state where the slope, hence 1/T, is positive, zero-ish, and negative.
8. A laser medium has more atoms in the upper state than the lower: N = 10⁶ atoms, n = 600,000 excited. Without computing W, state whether its spin temperature is positive or negative, and whether heat would flow from it to a room-temperature object or the reverse.

## Essay prompts

1. Explain why heating a magnet destroys its alignment, using multiplicity. Why does the same argument not destroy the alignment of spins at very low temperature?
2. The two-state system has a maximum energy; a gas does not. Explain how this single difference produces negative temperature in one case and forbids it in the other.
3. MRI detects an imbalance of a few parts per million. Explain, with the numbers from this topic, why such a tiny imbalance is still a usable signal, and what would happen to the signal if N were only 10⁶ spins.

## Solutions

1. U = nε: 0, 2, 4, 6, 8, 10, 12 in units of 10⁻²³ J. W = C(6,n): 1, 6, 15, 20, 15, 6, 1. Largest at n = 3, half up, as always.
2. W(10) = 184,756. W(20) = 1. Ratio 184,756. The balanced macrostate is about 185,000 times as probable as all-up, already at N = 20.
3. (5,5): 252² = 63,504. (4,6): 210 × 210 = 44,100. (3,7): 120 × 120 = 14,400. P(5,5) = 63,504/184,756 = 34.4%. The most probable split is not overwhelming at this size; neighbouring splits carry most of the remaining probability. Sharpness needs large N (Topic 4).
4. ln W(500) ≈ 1000 ln 2 − (1/2) ln(500π) = 693.1 − 3.68 = 689.5. ln W(600) ≈ 1000 ln 1000 − 600 ln 600 − 400 ln 400 = 6907.8 − 3839.0 − 2396.6 = 672.2. Difference 17.3, ratio e^17.3 = 3.3 × 10⁷. A 60–40 split in 1000 spins is already thirty million times less probable than 50–50.
5. At 300 K: ε/(2kT) = 1.85 × 10⁻²⁴/(8.28 × 10⁻²¹) = 2.2 × 10⁻⁴, about 0.02%. At 3 K: kT is 100 times smaller, imbalance about 2.2%. Cooling multiplies alignment because thermal randomisation weakens relative to the fixed step ε.
6. W(48) = C(50,48) = C(50,2) = 1225. W(2) = 1225. Equal multiplicities, opposite sides of the hill. In contact, total W is maximised at split (25,25), W_total = C(50,25)², enormously larger. Energy flows from the n = 48 system (negative temperature side) to the n = 2 system until both reach n = 25. Heat flows from negative T to positive T.
7. Slopes per unit ε: +1.386, +0.405, −0.405, −1.386. Positive slope (positive 1/T, positive T) for n below 2; slope crosses zero at the peak n = 2, where T is infinite; negative slope (negative T) for n above 2. Temperature runs from +0 up through infinity and back from −infinity to −0 as U increases — hotter throughout, never colder than zero.
8. n above N/2 means the system is past the multiplicity peak, slope negative, temperature negative. Negative temperature is hotter than any positive temperature, so heat flows from the laser medium to the room-temperature object. Population inversion is stored, extractable energy, which is why it can amplify light.

## Summary

A two-state system of N sites with step ε has U = nε and W(n) = C(N, n): a multiplicity hill peaking at n = N/2. Systems in contact share energy so as to maximise total multiplicity, equalising the up-fraction. Near the peak multiplicity is flat in energy; near the edges it is steep — that slope difference is temperature in embryo. Past the peak, temperature is negative and hotter than positive. You can now compute W, energy splits, and magnetisation imbalances for spin systems and explain heating destroying alignment. Forward: Topic 4 shows why, at large N, the peak becomes so sharp that macroscopic behaviour looks deterministic.
