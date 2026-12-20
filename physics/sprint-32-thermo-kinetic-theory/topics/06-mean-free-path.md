# 6. Mean Free Path

Open a bottle of perfume across a room. Molecules leave the liquid at hundreds of metres per second, yet the smell takes seconds to minutes to reach you, and much of that is air currents. Pure molecular diffusion across a still room would take hours. The resolution: a molecule does not travel straight. It collides, changes direction, collides again, billions of times per second, zigzagging in a random walk whose net progress is slow. The average distance travelled between collisions is the **mean free path**, usually written λ (lambda). It is the length scale that decides whether a gas behaves as a continuous fluid or as individual ballistic particles, and it runs vacuum technology, semiconductor fabrication, and the design of insulation.

## Collision cross-section

Model molecules as hard spheres of diameter d. Two molecules collide if their centres pass within d of each other. A moving molecule sweeps a cylinder of cross-sectional area σ = π d², the **collision cross-section**. Targets whose centres lie in that cylinder get hit. If number density is N/V, then travelling distance x sweeps volume σ x containing (N/V) σ x target centres. Expect one collision when that count is about 1, giving λ of order 1/((N/V) σ). Correcting for the fact that target molecules also move, with relative speeds larger by √2 on average, gives the standard result:

$$\lambda = 1/(\sqrt{2} \pi d^2 (N/V))$$

Using N/V = p/(k_B T), λ = k_B T/(√2 π d² p). Mean free path grows with temperature at fixed pressure (gas expands, fewer targets per volume), falls inversely with pressure, and depends on molecular size squared. Different definitions, viscosity-based, diffusion-based, differ by factors of order unity; the scaling and order of magnitude are the robust content. State your d when you quote λ, because d for a real molecule is an effective diameter, not a hard edge.

## Numbers for air

Constants stated: air at 300 K, 1 atm, N/V = 2.45×10²⁵ m⁻³, effective molecular diameter d ≈ 0.37 nm = 3.7×10⁻¹⁰ m. Then

λ = 1/(1.414 × π × (3.7×10⁻¹⁰)² × 2.45×10²⁵) = 1/(1.49×10⁷) ≈ 6.7×10⁻⁸ m.

About 67 nm, roughly 180 molecular diameters, about one seventh of the wavelength of visible light. Mean time between collisions: τ = λ/⟨v⟩ with ⟨v⟩ ≈ 468 m/s gives τ ≈ 1.4×10⁻¹⁰ s. Collision frequency per molecule, 1/τ, is about 7×10⁹ per second. Each molecule collides seven billion times a second, yet travels only 67 nm between hits. Fast and trapped: that is the molecular condition in air at atmospheric pressure, and it is why gases act as continuous fluids at ordinary scales. A millimetre of air is about 15,000 mean free paths thick.

Worked check, pressure scaling: at p = 1 Pa, about 10⁻⁵ atm, λ grows by factor 1.013×10⁵ to about 6.8×10⁻³ m, roughly 7 mm. At p = 0.01 Pa, λ ≈ 0.68 m, comparable to a vacuum chamber. There molecules fly wall to wall without meeting each other: molecular flow regime, where pumps, gauges, and deposition behave completely differently from ordinary fluid flow. The dimensionless ratio deciding the regime is the **Knudsen number**, Kn = λ/L for apparatus size L. Kn much less than 1: continuum fluid, Navier–Stokes applies. Kn near or above 1: free molecular flow, kinetic theory applies directly. Microfluidic channels, porous insulation, and high-altitude aerodynamics all live near this boundary.

Altitude check: at 30 km, pressure is about 1.2 kPa, roughly 1/84 of sea level, so λ ≈ 67 nm × 84 ≈ 5.6 μm. Still continuum for an aircraft. At 100 km, the edge of space, p is about 3×10⁻⁵ Pa and λ is of order 200 m. A satellite there is hit by individual molecules, not by a fluid; drag is computed molecule by molecule, and it still matters for orbit lifetime.

## Random walk: why diffusion is slow

Each free flight is a step of length about λ in a random direction, taking time τ. After N_steps steps, net displacement grows only as λ√(N_steps), the random-walk law, while total path length grows as λ N_steps. To diffuse net distance L needs about (L/λ)² steps, taking time (L/λ)² τ. With λ = 6.7×10⁻⁸ m and τ = 1.4×10⁻¹⁰ s, diffusing L = 1 m needs (1.5×10⁷)² ≈ 2.2×10¹⁴ steps and about 3×10⁴ s, roughly 8 hours. That matches the perfume estimate and Topic 7's diffusion coefficient. Molecular speed is nearly irrelevant to the slowness; the zigzag is everything. Convection, bulk air motion, is what actually carries smells across rooms in seconds. Still air is a superb insulator of both smell and heat for the same reason.

The same random walk governs heat conduction and momentum transport, Topic 7, and, with different step physics, Brownian motion of dust grains, neutron diffusion in reactors, and photon random walk out of the Sun's core, where light generated in the centre takes of order 10⁵ years to random-walk to the surface, then 8 minutes to Earth.

> **Misconception:** "Mean free path is the distance a molecule travels before it stops or runs out of energy." Collisions do not stop molecules; they redirect them and exchange energy, keeping the distribution of Topic 4 intact. A molecule's speed after collision is typically similar in magnitude, different in direction. Nor is λ a fixed property of the gas species: it depends on pressure and temperature through number density. Quote λ without p and T and you have said almost nothing.

## Measuring molecular size

Historically λ was a window into molecular dimensions. Viscosity measurements (Topic 7) give λ, and λ gives d through the formula above. Loschmidt in 1865 used such arguments to estimate molecular size and Avogadro's number decades before direct methods. The logic still works: macroscopic transport coefficients measure microscopic cross-sections. Modern values: d ≈ 0.36 nm for N₂, 0.35 nm for O₂, 0.26 nm for He, about 0.33 nm for CO₂, effective diameters that vary slightly with temperature because real molecules are soft, not hard spheres; faster collisions probe closer approach, so effective d shrinks a little as T rises, making viscosity grow slightly faster than √T.

Units check: d² (N/V) is m² × m⁻³ = m⁻¹, so 1/(that) is metres. Correct.

## Exercises

Constants: k_B = 1.381×10⁻²³ J/K. Air at 300 K, 1 atm: N/V = 2.45×10²⁵ m⁻³, d = 0.37 nm, λ ≈ 67 nm, ⟨v⟩ = 468 m/s.

1. Compute λ for air at 300 K and 0.10 atm, and at 10 atm.
2. A vacuum system operates at p = 1.0×10⁻³ Pa, T = 300 K. Estimate λ for air-like molecules. A chamber is 0.50 m across: find Kn and name the regime.
3. Find collision frequency per molecule in air at 1 atm, 300 K, and at 0.01 atm.
4. Hydrogen molecules have d ≈ 0.29 nm. At 300 K, 1 atm, estimate λ and, with ⟨v⟩ = 1782 m/s, the collision frequency. Compare with air.
5. Using random-walk scaling, estimate time for a molecule to diffuse net 0.10 m in still air at 1 atm. Use D-style estimate t ≈ L²/(λ⟨v⟩) up to factors of order unity, or step counting. State your method.
6. At fixed pressure, how does λ change if T doubles from 300 K to 600 K? At fixed volume (sealed rigid container) heated from 300 K to 600 K, how does λ change? Explain the difference.
7. A porous insulation has pores of size 50 nm filled with air at 1 atm. Compute Kn = λ/L_pore. Why does such material insulate well, and what happens if it is evacuated?
8. Estimate d for a gas with measured λ = 100 nm at 300 K, 1 atm (N/V = 2.45×10²⁵ m⁻³).

## Solutions

1. λ ∝ 1/p: at 0.10 atm, λ ≈ 670 nm; at 10 atm, λ ≈ 6.7 nm. Even at 10 atm, λ is about 18 diameters; continuum behaviour persists.
2. λ scales as 1/p from 67 nm at 1.013×10⁵ Pa: λ ≈ 67×10⁻⁹ × 1.013×10⁵/1.0×10⁻³ ≈ 6.8×10³ m. Kn = 6800/0.50 ≈ 1.4×10⁴, deep free-molecular regime. Molecules hit walls, essentially never each other. Pumping speed is set by aperture conductance, not fluid viscosity.
3. τ = λ/⟨v⟩ = 6.7×10⁻⁸/468 ≈ 1.43×10⁻¹⁰ s, frequency ≈ 7.0×10⁹ s⁻¹. At 0.01 atm λ is 100 times larger, τ 100 times larger (⟨v⟩ unchanged at fixed T), frequency ≈ 7.0×10⁷ s⁻¹.
4. λ = 1/(√2 π d² N/V) = 1/(1.414 × π × (2.9×10⁻¹⁰)² × 2.45×10²⁵) ≈ 1.1×10⁻⁷ m = 110 nm. τ = 1.1×10⁻⁷/1782 ≈ 6.2×10⁻¹¹ s, frequency ≈ 1.6×10¹⁰ s⁻¹. Smaller, faster molecules collide more often despite longer λ.
5. Step count (L/λ)² = (0.10/6.7×10⁻⁸)² ≈ (1.49×10⁶)² ≈ 2.2×10¹² steps. Time = steps × τ ≈ 2.2×10¹² × 1.43×10⁻¹⁰ ≈ 320 s, about 5 minutes, up to factors of order unity from the exact diffusion formula (Topic 7 gives about 250 s). Ten centimetres by pure diffusion takes minutes; a draught does it in a second.
6. Fixed p: N/V ∝ 1/T, so λ ∝ T: doubling T doubles λ to about 134 nm. Fixed V: N/V constant, λ unchanged (d taken constant), though collision frequency rises as ⟨v⟩ ∝ √T. Pressure rises instead. λ tracks density, not temperature directly.
7. Kn = 67/50 ≈ 1.3. Molecules hit pore walls as often as each other; gas conduction is suppressed because energy carriers cannot travel freely, the Knudsen regime exploited by aerogels and vacuum insulation panels. Evacuating removes carriers almost entirely; remaining heat transfer is solid conduction through the skeleton plus radiation.
8. d = 1/√(√2 π λ N/V) = 1/√(1.414 × π × 1.0×10⁻⁷ × 2.45×10²⁵) = 1/√(1.09×10¹⁹) ≈ 3.0×10⁻¹⁰ m = 0.30 nm. Transport measurements measure molecular size; that is the historical point.

## Essay prompts

1. Explain to a shopkeeper why perfume takes so long to cross a still room even though its molecules move at hundreds of metres per second, and why a fan changes everything.
2. Vacuum engineers speak of viscous flow and molecular flow. Explain the transition using λ and Kn, and give one design consequence for pumping a chamber at 10⁻³ Pa.
3. "Mean free path is a property of the gas." Criticise this statement: what else must be specified, and how would you measure d for an unknown gas using only macroscopic instruments?

## Summary

λ = 1/(√2 π d² N/V) = k_B T/(√2 π d² p). Air at 300 K, 1 atm: λ ≈ 67 nm, collision frequency about 7×10⁹ s⁻¹ per molecule. λ ∝ 1/p; at 0.01 Pa λ is of order a metre and flow becomes molecular (Kn = λ/L). Random-walk steps of length λ make net diffusion slow: about hours per metre in still air.

What you can now do: compute λ and collision frequency, scale them with p and T, evaluate Kn for an apparatus, and estimate diffusion times by random-walk scaling.

Forward link: Topic 7 turns λ and ⟨v⟩ into diffusion, viscosity, and thermal conductivity coefficients (thermo-kinetic-theory).
