# Topic 7 — The Grand Canonical Ensemble (Introduction)

A sealed rigid container is the exception in real life, not the rule. A puddle exchanges molecules with the air above it. A metal surface adsorbs gas from the room. A small region inside a large gas trades both energy and particles with its surroundings. Fixing N, as the canonical ensemble does, forbids exactly the exchange that drives evaporation, adsorption, and phase equilibrium. The grand canonical ensemble fixes temperature, volume, and chemical potential μ instead, letting N fluctuate. This topic introduces its partition function Ξ and shows that the same derivative machinery works, with μ playing the role for particles that T plays for energy.

## From Z to Ξ: summing over N as well

Imagine a small system in contact with a large reservoir that can supply both energy and particles. The reservoir is characterised by T and μ, where μ is the free-energy cost of adding one particle to the reservoir (Topic 8 defines it fully). When the small system takes N particles and energy E from the reservoir, the reservoir's entropy changes by ΔS_res = −(E − μN)/T, by the thermodynamic identity dU = TdS − pdV + μdN applied to the reservoir losing E and N. The probability of the small system's microstate is proportional to exp(ΔS_res/k) = exp(−β(E − μN)). Normalising gives the grand canonical probability

p(N, s) = exp(−β(E_s − μN)) / Ξ,

where s labels microstates with N particles and energy E_s, and the **grand partition function** is

Ξ(μ, V, T) = Σ_N Σ_s exp(−β(E_s − μN)) = Σ_N e^(βμN) Z_N,

with Z_N the canonical partition function at that N. The factor e^(βμ) is called the **fugacity**, often written z in other books; here we keep it as e^(βμ) to avoid clashing with the single-particle z of Topic 6. Read Ξ as Z generalised: sum over everything the system could be doing, now including every particle number, with each particle taken from the reservoir weighted by e^(βμ). If μ is very negative, particles are expensive and only small N terms survive; if μ rises toward the energy cost of adding a particle, large N becomes probable. μ is a dial controlling mean particle number, exactly as T is a dial controlling mean energy.

## The grand potential and averages

The thermodynamic potential natural to fixed μ, V, T is the **grand potential** Ω = F − μN, and the same entropy argument as Topic 3 gives

Ω = −kT ln Ξ.

For a homogeneous bulk system Ω = −pV, so p = kT ln Ξ/V: pressure directly from Ξ. Derivatives give averages:

⟨N⟩ = kT (∂ln Ξ/∂μ)_{V,T} = (1/β) ∂ln Ξ/∂μ,
Var(N) = kT (∂⟨N⟩/∂μ)_{V,T}.

The second relation is another fluctuation–response pair: particle-number fluctuations measure how strongly ⟨N⟩ responds to μ, i.e. the system's particle capacity, related to compressibility. For an ideal gas Var(N) = ⟨N⟩ (Poisson statistics), so relative fluctuation 1/√⟨N⟩ again — negligible for a mole, dominant for a nanoscale pore holding ten molecules, where "the density" fluctuates by 30%. Grand canonical thinking is mandatory at small scales precisely because N will not sit still.

Ensemble equivalence: for large systems, canonical (fixed N) and grand canonical (fixed μ, with μ chosen to give the same ⟨N⟩) predict the same thermodynamics, because relative fluctuations vanish. Use whichever makes the mathematics easier. Grand canonical wins whenever particles are independent given μ, because Ξ factorises over single-particle states: each state of energy ε can hold 0, 1, 2, … particles (bosons) or 0 or 1 (fermions), and Ξ becomes a product over states. That factorisation is the doorway to quantum statistics next sprint, and it is unavailable in the canonical ensemble, where fixed total N couples all states together.

## A worked model: one adsorption site

A surface site can be empty (N = 0, E = 0) or occupied by one molecule bound with energy −ε_b, ε_b > 0 (N = 1, E = −ε_b). Gas in the room fixes μ. Then Ξ = 1 + exp(β(μ + ε_b)), and mean occupancy

⟨N⟩ = exp(β(μ + ε_b)) / (1 + exp(β(μ + ε_b))) = 1/(exp(−β(μ + ε_b)) + 1).

When μ + ε_b = 0, occupancy is 1/2. When μ is far below −ε_b, sites are empty; far above, full. As gas pressure rises, μ of the gas rises (Topic 8: μ = kT ln(nλ³)), sites fill, and this single-site result extended to many sites is the Langmuir adsorption isotherm, the working model for catalysis, gas sensors, and vacuum-system outgassing. Note the Fermi-function shape appearing from classical reasoning: exclusion (at most one per site) plus thermal weighting gives that form wherever it occurs.

The same structure describes a defect level in a semiconductor exchanging electrons with a reservoir, with μ the Fermi level, and a binding site on a protein exchanging a ligand with solution, with μ set by concentration. One formula, many industries: that is the return on learning Ξ.

> **Misconception:** "μ is just a mathematical trick; real systems have fixed N." Every open system — evaporating liquid, adsorbing surface, reacting mixture, electrode — exchanges particles. Even a closed gas is usefully divided into a small grand-canonical subsystem plus reservoir. Fixed N is the special case, not the general one.

> **Misconception:** "Fluctuating N means the theory is imprecise." Fluctuations are predicted quantitatively, Var(N) included, and measured in small systems. Imprecision would be pretending N is fixed when the physics exchanges particles.

## Worked checks

**Check 1 — ideal gas in grand canonical form.** Z_N = (V/λ³)^N/N!, so Ξ = Σ_N [e^(βμ)V/λ³]^N/N! = exp(e^(βμ)V/λ³). Then ⟨N⟩ = e^(βμ)V/λ³, i.e. e^(βμ) = nλ³, recovering μ = kT ln(nλ³) from Topic 6. Pressure: p = kT ln Ξ/V = kT⟨N⟩/V, the ideal-gas law again. Var(N) = ⟨N⟩ follows from differentiating ⟨N⟩ with respect to μ. Two ensembles, identical thermodynamics: equivalence verified on the model where both are computable.

**Check 2 — adsorption numbers.** Site binding ε_b = 0.50 eV, T = 300 K, gas μ = −0.40 eV (Topic 6 value at 1 atm). μ + ε_b = 0.10 eV, β(μ + ε_b) = 3.87, occupancy = 1/(e^(−3.87) + 1) = 0.98. Sites nearly full. Drop pressure by 10⁶: μ falls by kT ln 10⁶ = 0.36 eV to −0.76 eV, μ + ε_b = −0.26 eV, occupancy = 1/(e^10 + 1) ≈ 4.5 × 10⁻⁵. Six decades of pressure switch the surface from full to empty, with the transition centred where μ = −ε_b. Vacuum engineers live on this curve: bakeout raises T and lowers pressure to empty the sites.

**Check 3 — fluctuation size in a pore.** A nanopore holds ⟨N⟩ = 25 molecules on average. Var(N) = 25 for ideal-gas-like exchange, standard deviation 5, relative fluctuation 20%. A sensor reading density in such a pore has intrinsic 20% noise per independent sample, reducible only by averaging over time or many pores. Designing the sensor without this number wastes money on electronics quieter than the physics.

## Calculation exercises

1. A site can hold 0 or 1 particle, bound energy −ε_b, with β(μ + ε_b) = 1. Compute Ξ and mean occupancy.
2. Same site, occupancy measured 0.90 at 300 K. Find β(μ + ε_b) and (μ + ε_b) in eV.
3. Using Ξ = exp(e^(βμ)V/λ³) for an ideal gas, derive ⟨N⟩, p, and Var(N).
4. A subsystem has ⟨N⟩ = 10⁴. Estimate relative particle-number fluctuation assuming Var(N) = ⟨N⟩. Repeat for ⟨N⟩ = 100.
5. Two independent adsorption sites, each Ξ₁ = 1 + e². Compute Ξ for the pair and total mean occupancy.
6. A state of energy ε can hold any number of bosons. Write its grand partition factor as a geometric series in e^(β(μ−ε)) and sum it. For what μ does the series diverge, and what does that mean?
7. Same state but fermions: occupancy 0 or 1 only. Write Ξ_state and ⟨n⟩. Evaluate ⟨n⟩ at μ = ε.
8. Gas μ rises by kT ln 10 when pressure rises tenfold. An adsorption site had occupancy 0.50; what is the new occupancy?

## Essay prompts

1. Explain to a shopkeeper why a puddle in a sealed room stops evaporating while one outdoors does not, using particle exchange and μ in plain language.
2. "Ensembles are interchangeable, so grand canonical is redundant." Attack or defend, naming one calculation that is easy in grand canonical and painful in canonical, and why.
3. Why does fixing μ instead of N resemble fixing T instead of E? Develop the parallel: reservoirs, dials, fluctuations, and response functions.

## Solutions

1. Ξ = 1 + e¹ = 3.718. Occupancy = e/(1 + e) = 0.731.
2. Occupancy θ = 1/(e^(−x) + 1) = 0.90 gives e^(−x) = 1/9, x = ln 9 = 2.20. μ + ε_b = 2.20kT = 2.20 × 0.0259 = 0.057 eV.
3. ln Ξ = e^(βμ)V/λ³. ⟨N⟩ = (1/β)∂ln Ξ/∂μ = e^(βμ)V/λ³. p = kT ln Ξ/V = kT⟨N⟩/V. Var(N) = kT ∂⟨N⟩/∂μ = kT × β⟨N⟩ = ⟨N⟩.
4. Relative fluctuation 1/√⟨N⟩: for 10⁴, 1%; for 100, 10%.
5. Ξ = Ξ₁² = (1 + e²)² = 8.389² = 70.4. Each site occupancy e²/(1 + e²) = 0.881, total ⟨N⟩ = 1.762. Factorisation over independent sites, as with Z.
6. Ξ_state = Σ_{n=0}^∞ e^(β(μ−ε)n) = 1/(1 − e^(β(μ−ε))), valid for μ < ε. As μ → ε from below, Ξ and ⟨n⟩ diverge: particles pile into the state without limit — the seed of Bose–Einstein condensation, next sprint.
7. Ξ_state = 1 + e^(β(μ−ε)). ⟨n⟩ = 1/(e^(β(ε−μ)) + 1), the Fermi–Dirac function. At μ = ε, ⟨n⟩ = 1/2.
8. β(μ + ε_b) increases by ln 10, so the occupancy odds θ/(1 − θ) multiply by 10: from 1 to 10, giving θ = 10/11 = 0.909. One decade of pressure takes a half-full surface to 91% full.

## Summary

The grand canonical ensemble fixes μ, V, T and lets N fluctuate, with p(N, s) ∝ exp(−β(E_s − μN)) and Ξ = Σ_N e^(βμN)Z_N. The grand potential Ω = −kT ln Ξ = −pV, and ⟨N⟩ and Var(N) come from μ-derivatives of ln Ξ. Independent states factorise in Ξ, yielding Langmuir adsorption here and quantum statistics next. You can now set up Ξ for open systems, compute occupancy and particle fluctuations, and recover ideal-gas results in either ensemble. Forward: Topic 8 defines μ itself — what it costs to add a particle, which way particles flow, and when exchange equilibrium holds.
