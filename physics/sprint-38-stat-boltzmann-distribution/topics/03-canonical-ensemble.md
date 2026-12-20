# Topic 3 — The Canonical Ensemble (Introduction)

A thermometer, a resistor, and a gas cylinder on a bench share one feature: none of them is isolated. Each sits at the room's temperature and trades energy with its surroundings. Topic 1 handled one small system in a reservoir. This topic gives that situation its name and its bookkeeping: the canonical ensemble.

An **ensemble** is a mental collection of many copies of a system, each in a different microstate, with fractions equal to the probabilities of those microstates. It is a probability distribution wearing a physical costume. The **canonical ensemble** is the distribution for a system with fixed particle number N, fixed volume V, and fixed temperature T, in thermal contact with a reservoir. Contrast the **microcanonical ensemble** of the last sprint: fixed N, V, and energy E, isolated, all microstates equally likely. Real bench-top systems are usually canonical; isolated systems are the idealisation.

In the canonical ensemble the probability of microstate i with energy E_i is:

$$P_i = exp(-E_i/(k_B T)) / Z$$

$$Z = sum\ over\ i\ of\ exp(-E_i/(k_B T))$$

Z is the **partition function** (from the German *Zustandssumme*, sum over states). Its job here is humble: it normalises the probabilities so they sum to 1. Next sprint it becomes the master object from which energy, entropy, pressure, and heat capacity all follow by differentiation. For now, treat it as the denominator you must not forget.

## Averages in the canonical ensemble

Any observable A has an **ensemble average**, written with angle brackets:

$$<A> = sum_i\ P_i\ A_i$$

In particular the average energy is <E> = sum_i P_i E_i. Note carefully: <E> is generally not equal to the most probable energy, and for a small system the energy genuinely fluctuates around <E> (Topic 5). For a macroscopic system the fluctuations are relatively tiny, which is why thermodynamics can speak of "the" energy.

A compact way to get <E> uses β = 1/(k_B T), a shorthand physicists use constantly:

$$<E> = -d(ln\ Z)/d\beta$$

You do not need to derive it here; verify it on the two-level system below and trust the pattern. β has units of inverse energy. Large β means cold; small β means hot. Some texts define temperature problems entirely in β because the formulas shorten.

## Worked example: two levels, complete bookkeeping

One particle, two microstates: E = 0 and E = ε. Then Z = 1 + exp(−ε/(k_B T)). Probabilities: P_ground = 1/Z, P_excited = exp(−ε/(k_B T))/Z. Average energy: <E> = ε exp(−ε/(k_B T))/(1 + exp(−ε/(k_B T))) = ε/(exp(ε/(k_B T)) + 1).

Numbers: ε = 0.10 eV, T = 300 K, so ε/(k_B T) = 3.86, exp(−3.86) = 0.0210, Z = 1.021, P_excited = 0.0206, <E> = 0.00206 eV. Check the limits: as T approaches 0, <E> approaches 0; as T grows without bound, exp(ε/(k_B T)) approaches 1 and <E> approaches ε/2, the average of two equally likely levels. Both correct. Also verify the β formula quickly: ln Z = ln(1 + exp(−βε)); d(ln Z)/dβ = −ε exp(−βε)/(1 + exp(−βε)); negating gives <E>. It works.

Now make it N independent identical particles, each two-level. Independence means probabilities multiply and Z factorises: Z_total = Z_one^N, and <E_total> = N <E_one>. This factorisation is why ideal gases and dilute defects are tractable: solve one particle, raise to N. Interactions break factorisation, and that is where statistical mechanics gets hard — liquids, magnets near critical points, and dense matter live there (stat-phase-transitions).

## Which ensemble, and does it matter?

For a macroscopic system, canonical and microcanonical predictions for averages agree to within fluctuations of relative size about 1/sqrt(N) — utterly negligible for N near 10²³. The ensembles differ in what fluctuates: energy fluctuates in the canonical ensemble and is fixed in the microcanonical; temperature is fixed in the canonical and derived in the microcanonical. For small systems — a nanoparticle, a single molecule in a trap, a qubit — the choice matters and fluctuations are the physics, not noise. Choosing the ensemble is choosing what the environment holds fixed, so it is an experimental question, not a taste question.

There is a third ensemble you will meet later: the **grand canonical**, fixed T, V, and chemical potential μ, where particles as well as energy exchange with a reservoir. It is the right tool for adsorption, semiconductors, and quantum gases (stat-quantum-statistics). Naming it now so the pattern is visible: each ensemble fixes the variables its reservoir controls.

> **Misconception:** "The canonical ensemble is a physical collection of copies in the laboratory." No. It is a probability distribution over microstates of one system. The copies are a picture for computing averages; nothing in the lab contains them.

> **Misconception:** "Average energy equals the energy of the most probable microstate." For two levels at high T the most probable microstate is a tie and <E> = ε/2 is an energy no single particle ever has. Averages need not be attainable values, especially for small systems.

## Worked check: three levels

Levels E = 0, ε, 2ε with ε = k_B T. Weights: 1, exp(−1) = 0.368, exp(−2) = 0.135. Z = 1.503. Probabilities: 0.665, 0.245, 0.090. They sum to 1.000 — always run this check. <E> = (0 × 1 + 1 × 0.368 + 2 × 0.135)/1.503 × ε = 0.638/1.503 ε = 0.425 ε. The ground state dominates but does not monopolise; that is typical when level spacing is about k_B T.

## Entropy in the canonical ensemble

There is a compact entropy formula for any probability distribution, the Gibbs entropy: S = −k_B sum_i P_i ln P_i. For the microcanonical ensemble, where Ω microstates each have P = 1/Ω, it reduces to S = k_B ln Ω, the formula from the last sprint. For the canonical ensemble it gives the correct thermodynamic entropy of the system at temperature T, and it makes one point vivid: entropy measures the spread of the distribution. A distribution concentrated on one microstate has S = 0. A distribution spread evenly over many has large S. Heating a system spreads its canonical distribution over more microstates, which is the microscopic content of "entropy increases with temperature at fixed volume." You will derive S from Z next sprint; here, keep the picture: temperature controls the spread, entropy counts it, and the Boltzmann weights are the shape of the spread. When you later meet information theory, the same sum reappears with a different name, because it is the same mathematics of uncertainty.

## Exercises

### Calculation

1. Two levels, ε = 2 k_B T. Find Z, both probabilities, and <E>/ε.
2. Three levels 0, ε, 2ε with ε = 0.5 k_B T. Find Z, the probabilities, and <E> in units of k_B T.
3. A system has levels 0 (g = 1) and ε (g = 4), ε = 3 k_B T. Write Z and find the excited-level probability.
4. For N = 1000 independent two-level particles with ε = k_B T, find <E_total> in units of ε.
5. Compute β = 1/(k_B T) at 300 K in J⁻¹ and in eV⁻¹.
6. Two-level system, ε = 0.0259 eV. Find <E> at 300 K and at 3000 K, in eV.
7. Levels 0 and ε, but the excited level is doubly degenerate. Show Z and find P_excited when ε = k_B T.
8. A four-level system has energies 0, 1, 2, 3 in units of k_B T, all non-degenerate. Find Z and the ground-state probability.

### Essay

1. Explain the difference between microcanonical and canonical in terms of what the environment holds fixed. Give one bench-top example of each, approximately.
2. Why does factorisation Z_total = Z_one^N require independence? Name a real system where it fails and say what physical effect breaks it.
3. "Fluctuations are just measurement noise." Refute for a small canonical system, and explain why the statement is nearly true for a mole of gas.

## Solutions

1. Z = 1 + exp(−2) = 1.135. P_ground = 0.881, P_excited = 0.119. <E>/ε = 0.119.
2. Weights: 1, exp(−0.5) = 0.607, exp(−1) = 0.368. Z = 1.975. Probabilities: 0.506, 0.307, 0.186 (sum 0.999, rounding). <E> = (0.5 × 0.607 + 1.0 × 0.368)/1.975 k_B T = 0.672/1.975 = 0.340 k_B T.
3. Z = 1 + 4 exp(−3) = 1 + 4 × 0.0498 = 1.199. P_excited level = 0.199/1.199 = 0.166.
4. One particle: <E> = ε/(exp(1) + 1) = 0.269 ε. Total: 269 ε.
5. β = 1/(4.14 × 10⁻²¹ J) = 2.41 × 10²⁰ J⁻¹. In eV: 1/0.0259 = 38.6 eV⁻¹.
6. At 300 K, ε = k_B T, <E> = ε/(e + 1) = 0.269 × 0.0259 = 0.00697 eV. At 3000 K, ε/(k_B T) = 0.1, <E> = ε/(exp(0.1) + 1) = 0.475 ε = 0.0123 eV, approaching ε/2 = 0.0130 eV.
7. Z = 1 + 2 exp(−ε/(k_B T)). At ε = k_B T: Z = 1 + 0.736 = 1.736, P_excited = 0.736/1.736 = 0.424.
8. Z = 1 + 0.368 + 0.135 + 0.0498 = 1.553. P_ground = 1/1.553 = 0.644.

## Summary

The canonical ensemble describes fixed N, V, T: microstate probabilities are Boltzmann weights divided by their sum Z, the partition function. Averages are probability-weighted sums; independent particles factorise. For large N the canonical and microcanonical ensembles agree on averages; for small systems, fluctuations are real and the ensemble choice matters.

What you can now do: write P_i and Z for any small level scheme, compute probabilities and <E>, check normalisation and limiting cases, and say which ensemble a given experimental setup realises.

Forward: Topic 4 applies this to two-level systems and heat capacity; stat-partition-functions develops Z into the full thermodynamic machinery.
