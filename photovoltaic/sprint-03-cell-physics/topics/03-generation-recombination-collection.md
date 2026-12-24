# Topic 3 — Generation, Recombination and Collection

Absorption creates electron–hole pairs; the cell earns its keep only if the minority carrier of each pair reaches the junction before recombining. In the p-type base of a conventional silicon cell, electrons are the minority carriers; in the n-type emitter, holes are. Majority carriers are plentiful and their motion is not the bottleneck. The race is between diffusion to the junction and recombination in the bulk or at surfaces. Its outcome is summarised by two quantities: minority-carrier lifetime τ, the mean survival time before recombination, and diffusion length L = √(Dτ), the characteristic distance a minority carrier diffuses in that time, with D the diffusion coefficient (about 27 cm²/s for electrons and 12 cm²/s for holes in moderately doped silicon at room temperature, via the Einstein relation D = μkT/q from mobility).

Numbers show the design margin. With τ = 100 μs, L for electrons = √(27 × 10⁻⁴) = √(2.7 × 10⁻³) = 0.052 cm = 520 μm, about three wafer thicknesses: most carriers generated anywhere in a 170 μm wafer can reach the junction. With τ = 10 μs, L = √(27 × 10⁻⁵) = 164 μm, comparable to thickness: deep-generated infrared carriers are collected poorly and red EQE sags. With τ = 1 μs, L = 52 μm and the cell is crippled. Modern high-efficiency silicon processes achieve effective lifetimes of milliseconds in passivated wafers, pushing diffusion lengths to millimetres and making bulk collection nearly perfect; the remaining recombination is then concentrated at surfaces and contacts, which is why passivation layers and passivated contacts dominate current cell development. Lifetime is measured by photoconductance decay: flash the wafer, watch conductivity decay as excess carriers recombine.

Recombination has several mechanisms. **Radiative** recombination emits a photon; it is weak in indirect silicon but sets the fundamental limit in direct-gap materials and in the detailed-balance limit of Topic 8. **Auger** recombination gives the pair's energy to a third carrier, which then thermalises; it grows strongly with carrier density and doping and ultimately limits heavily doped regions and high-injection operation. **Shockley–Read–Hall (SRH)** recombination proceeds through defect states in the gap — impurities such as iron, dislocations, grain boundaries — and is the usual lifetime killer in production material; gettering and hydrogen passivation exist to neutralise it. **Surface** recombination is SRH at the surface, where dangling bonds provide defect states, quantified by surface recombination velocity S in cm/s: an unpassivated silicon surface can exceed 10⁵ cm/s, a well-passivated one is below 10 cm/s, and record structures reach about 1 cm/s. The emitter of a cell is a special case: heavily doped, Auger- and SRH-limited, with short lifetime, which is why emitters are made shallow (a few hundred nanometres) and, in advanced designs, only under the contacts.

Collection also depends on the junction's built-in field. Carriers generated within the depletion region — typically under a micrometre wide — are swept across by drift almost immediately. Carriers generated in the quasi-neutral base must diffuse to the depletion edge; the junction acts as a sink maintaining minority density near zero at its edge under short circuit. A back-surface field — a more heavily doped layer at the rear, or a passivating contact with band offsets — reflects minority carriers away from the rear surface, effectively shrinking the distance to the junction and cutting rear recombination. Architectures named PERC, TOPCon and heterojunction differ mainly in how they passivate surfaces and contacts while still extracting current; their efficiency ordering over the last decade is essentially a recombination-reduction ordering.

Injection level ties operation to recombination. Under one sun, excess carrier density in a good wafer is of order 10¹⁵–10¹⁶ cm⁻³. At open circuit, generation equals recombination and the excess density is highest; the splitting of electron and hole quasi-Fermi levels then equals qV_oc (Topic 5). Anything that raises recombination at fixed generation lowers the steady excess density, lowers quasi-Fermi-level splitting, and lowers voltage. This is the unifying view: J_sc measures collected generation, V_oc measures how much carrier population the cell can sustain against recombination, and efficiency is the product of winning both races at once. A cell can have excellent current and poor voltage (good optics, bad passivation) or the reverse, and the I–V parameters of PV-004 separate the diagnoses.

Defects also explain manufacturing spread and degradation. Iron contamination at 10¹¹ cm⁻³ levels measurably cuts lifetime; boron–oxygen defects in boron-doped Czochralski silicon cause light-induced degradation of a few percent unless regenerated; potential-induced degradation drives sodium ions into the cell under system voltage, shunting and recombining. Each degradation mode in PV-005 and later sprints is, microscopically, a new recombination or shunt path appearing in service. Conversely, the steady march of production cell efficiency from about 18% to above 24% over two decades came mostly from recombination engineering — better wafers, passivation, selective emitters, passivated contacts — rather than from better optics, which were already near their limits.

Injection dependence complicates lifetime into a curve rather than a constant. SRH lifetime varies with excess carrier density as defect states fill; Auger lifetime falls steeply at high injection; surface recombination depends on band bending at the surface, which illumination itself modifies. A wafer quoted at one lifetime number was measured at a stated injection, commonly excess density near 10^{15} cm-3, and comparisons require matching conditions. Operating cells span injection levels between short circuit and open circuit, so models use lifetime curves, not constants. The practical consequence is that a process improving low-injection lifetime may help voltage more than current, and characterisation must cover the operating range before conclusions are drawn.

> **Misconception:** Once a photon is absorbed, its energy is safely in the circuit. Absorption only creates a pair; unless the minority carrier diffuses to the junction within its lifetime, the pair recombines and the photon becomes heat after all.

## Worked examples

1. **Diffusion length.** Holes, D = 12 cm²/s, τ = 50 μs: L = √(12 × 5×10⁻⁵) = √(6×10⁻⁴) = 0.0245 cm = 245 μm.
2. **Lifetime needed.** For L = 3 × wafer thickness = 510 μm = 0.051 cm with D = 27 cm²/s: τ = L²/D = 0.0026/27 = 9.6 × 10⁻⁵ s ≈ 96 μs.
3. **Decay.** Excess density 2 × 10¹⁵ cm⁻³, τ = 80 μs. After 160 μs (two lifetimes): 2×10¹⁵ × exp(−2) = 2.7 × 10¹⁴ cm⁻³.

## Exercises

1. Electrons D = 27 cm²/s; find L for τ = 5 μs, 20 μs and 1 ms.
2. A wafer is 160 μm thick. What electron lifetime gives L equal to thickness? L equal to twice thickness?
3. Excess carriers decay from 5 × 10¹⁵ to 5 × 10¹⁴ cm⁻³ in 230 μs. Estimate τ using ln 10 ≈ 2.30.
4. Surface recombination velocity falls from 10⁴ to 10 cm/s. In one sentence, what happens to blue EQE and V_oc, and why?
5. Generation rate uniform G = 10¹⁹ cm⁻³ s⁻¹, τ = 200 μs. Find steady excess density Δn = Gτ, assuming low injection.
6. Compare collection prospects: cell A τ = 30 μs, thickness 170 μm; cell B τ = 30 μs, thickness 80 μm (D = 27 cm²/s). Compute L and comment.

## Solutions

1. L = √(Dτ): τ=5 μs: √(1.35×10⁻⁴) = 116 μm. 20 μs: √(5.4×10⁻⁴) = 232 μm. 1 ms: √(0.027) = 1643 μm.
2. τ = L²/D. L = 0.016 cm: τ = 2.56×10⁻⁴/27 = 9.5 μs. L = 0.032 cm: τ = 38 μs (four times, since L ∝ √τ).
3. Δn(t) = Δn₀ exp(−t/τ); ratio 10 means t/τ = ln 10 = 2.30, τ = 230/2.30 = 100 μs.
4. Both improve: fewer carriers generated near the front surface recombine there, raising blue collection, and lower total recombination sustains higher excess density and quasi-Fermi splitting, raising V_oc.
5. Δn = 10¹⁹ × 2×10⁻⁴ = 2 × 10¹⁵ cm⁻³.
6. L = √(27 × 3×10⁻⁵) = √(8.1×10⁻⁴) = 285 μm in both. Cell B, at 80 μm, has L ≈ 3.6× thickness and collects deep carriers well; cell A, L ≈ 1.7× thickness, collects adequately but with more infrared loss. Thinning helps collection but hurts absorption (Topic 1).

## Essay prompts

1. Name the recombination mechanisms, state where each dominates in a silicon cell, and connect each to a manufacturing countermeasure.
2. Explain, using lifetime and diffusion length, why cell efficiency progress came mainly from passivation and contacts rather than optics, and what limits remain.
