# Topic 2 — Continuous versus First-Order Transitions

Put a pot of water on a stove and watch a thermometer. It climbs to 100 °C and then stops climbing, however hard the burner works, until the water is gone. The extra energy goes into turning liquid into gas at fixed temperature: the latent heat. Now instead watch a magnet being heated through its Curie point, or a fluid taken through its critical point. No temperature plateau, no latent heat, no moment where two phases sit side by side with a visible boundary. The order parameter of Topic 1 grows smoothly from zero. These are two different kinds of transition, and telling them apart is a practical skill: it decides whether a process absorbs latent heat, whether it can be supercooled, and whether it shows hysteresis.

A **first-order transition** is one where the order parameter (or density, or entropy) jumps discontinuously at the transition. Melting ice, boiling water, and most structural changes in solids are first-order. At the transition temperature, two phases coexist: ice and water at 0 °C, separated by an interface, each with its own density and entropy. Converting one to the other at fixed temperature and pressure requires **latent heat** L per unit mass, L = T Δs, where Δs is the entropy difference per unit mass between the phases. The name "first-order" comes from derivatives of the Gibbs free energy G(T, p): entropy S = −(∂G/∂T)_p and volume V = (∂G/∂p)_T are first derivatives, and at a first-order transition those first derivatives jump. G itself is continuous — the two phases have equal G at coexistence, which is why neither wins — but its slopes differ.

A **continuous transition** (also called second-order, in the older language) has no jump in the order parameter, no latent heat, and no coexistence of two distinct phases with an interface. The order parameter grows continuously from zero below T_c, as the Landau landscape of Topic 1 described: m proportional to |t|^β for t negative, with β a number Topic 6 examines. First derivatives of G are continuous; second derivatives — heat capacity, compressibility, susceptibility — misbehave: they jump, kink, or diverge. The ferromagnetic transition at zero field, the liquid–gas critical point, the superconducting transition in zero field, and the superfluid transition in liquid helium are continuous.

One system can show both. Water boiling at 1 atm is first-order. Follow the boiling curve to higher pressure and temperature and it ends at the critical point (647 K, 22.1 MPa), where liquid and gas densities become equal, the interface vanishes, latent heat goes to zero, and the transition becomes continuous. Beyond that point there is no boiling at all, only a supercritical fluid that changes smoothly from liquid-like to gas-like. The first-order line terminates at a continuous critical point. That single fact — a line of jumps ending in a point of continuity — is the map on which much of this sprint is drawn.

## Coexistence, metastability, hysteresis, nucleation

First-order transitions have a feature continuous ones lack: **metastability**. Because converting phase requires forming a droplet or crystal nucleus of the new phase inside the old, and small nuclei cost interface energy, a phase can survive past its equilibrium transition point. Water can be supercooled to −10 °C or lower in a clean container, remaining liquid where ice is the stable phase, until a nucleation site — dust, a scratch, a seed crystal — triggers freezing, often all at once. Steam can be supersaturated; a magnet or a ferroelectric driven by a field shows **hysteresis**: its state depends on history, because domains of the old phase persist. The free-energy landscape explains it: at a first-order transition the landscape has two valleys separated by a barrier, and the system can sit in the higher valley for a long time if the barrier is large compared with thermal energy k_B T. At a continuous transition there is no barrier between m = 0 and small m below T_c; the valley simply moves.

This is not academic. Supercooling is why a freezer's water bottle can stay liquid and then freeze in your hand when shaken. Hysteresis is why a transformer core wastes energy each cycle — the area of the hysteresis loop is energy dissipated per cycle — and also why magnetic memory works at all: the state persists. Nucleation control is the whole art of making ice cream smooth (many small crystals), casting metals without voids, and seeding clouds. If a transition is first-order, expect interfaces, latent heat, and history dependence, and design for them. If it is continuous, expect none of those, but expect large fluctuations and slow response near T_c instead (Topic 5).

The boundary between phases in the pressure–temperature plane, the coexistence curve, obeys the **Clausius–Clapeyron equation**:

$$dp/dT = L / (T Δv)$$

where L is latent heat per unit mass and Δv is the change in specific volume (volume per unit mass) between phases. It says how much pressure must rise to raise the boiling point, given the latent heat and the volume change. For water boiling, Δv is large and positive (gas takes far more room), so dp/dT is positive: higher pressure, higher boiling point — a pressure cooker. For ice melting, liquid water is denser than ice, Δv is negative, so dp/dT is negative: pressure lowers the melting point, which is part of why ice skates glide and why glaciers flow at their base. The equation is exact thermodynamics, no model assumed; it is a bookkeeping identity at coexistence.

> **Misconception:** "First-order means fast or violent, continuous means gentle." The classification is about discontinuities in equilibrium quantities, not speed. Melting can be arbitrarily slow and remain first-order; a continuous transition can have dramatic effects, such as critical opalescence (Topic 5) or the sudden onset of superconductivity. Rate is kinetics; order of transition is thermodynamics.

> **Misconception:** "If there is no latent heat, nothing much happens at T_c." At a continuous transition the heat capacity can diverge, susceptibility can diverge, and fluctuations grow to macroscopic size. No latent heat means no entropy jump; it does not mean no anomaly. The anomaly is in the derivatives, and it can be stronger, not weaker, than a jump.

## Worked checks

**Check 1 — latent heat bookkeeping.** Melting 0.50 kg of ice at 0 °C needs Q = m L = 0.50 × 334,000 J/kg = 167,000 J. At a heating power of 500 W that is 334 s, about 5.6 minutes, during which temperature does not rise. Check the entropy jump: ΔS = Q/T = 167,000/273 = 612 J/K for the half kilogram. That entropy jump is the first-derivative discontinuity, measured directly.

**Check 2 — Clausius–Clapeyron for boiling water.** L = 2.26 × 10⁶ J/kg, T = 373 K, Δv ≈ 1.67 m³/kg (steam specific volume minus liquid's, liquid negligible). dp/dT = 2.26 × 10⁶/(373 × 1.67) ≈ 3630 Pa/K, about 0.036 atm per kelvin. Invert: raising pressure by 1 atm (101,000 Pa) raises boiling point by roughly 101,000/3630 ≈ 28 K, consistent with a pressure cooker at 2 atm boiling near 120 °C (the slope changes with T, so this linear estimate is rough). Units: (J/kg)/(K·m³/kg) = J/(K·m³) = Pa/K. Correct.

**Check 3 — continuous growth.** Suppose m = |t|^β with β = 0.326 (the real 3D value, Topic 6) and amplitude 1. At t = −0.01, m = 0.01^0.326 = 0.223. At t = −0.0001, m = 0.0497. The order parameter is small near T_c and grows steeply at first — the derivative dm/dt diverges at t = 0 because β is less than 1 — yet m itself is continuous, reaching exactly zero at T_c. Steep is not the same as discontinuous; that distinction is the topic in one line.

A useful diagnostic table for an unknown transition: measure the order parameter through the transition (jump or continuous?), look for latent heat (temperature plateau or calorimetry peak with area), look for coexistence and interfaces, and test for hysteresis or supercooling. Two or more "jump" answers mean first-order. Continuous order parameter with diverging response functions means a critical point, and the machinery of Topics 5–8 applies.

## Calculation exercises

1. How much heat melts 2.0 kg of ice at 0 °C (L = 334,000 J/kg)? What is the entropy increase of the water?
2. A 1000 W heater boils water at 100 °C (L = 2.26 × 10⁶ J/kg). How long to vaporise 0.30 kg, assuming all power goes into latent heat?
3. For ice melting: L = 334,000 J/kg, T = 273 K, specific volumes: ice 1.091 × 10⁻³ m³/kg, water 1.000 × 10⁻³ m³/kg. Compute dp/dT. How much pressure lowers the melting point by 1 K?
4. Using Check 2's slope, estimate the boiling point at 0.70 atm (a high-altitude kitchen). State why the linear estimate is only approximate.
5. A continuous transition has m = 1.2 |t|^0.326. Find m at t = −0.02 and t = −0.001. By what factor does m grow when |t| increases twentyfold?
6. A first-order transition has entropy jump Δs = 1200 J/(kg·K) at T = 273 K. Find L. Which substance from this topic does that resemble?
7. A sample is supercooled liquid water at −8 °C. A seed crystal is dropped in and freezing starts; the released latent heat warms the mixture back toward 0 °C. Roughly what fraction of 1 kg must freeze to warm 1 kg of water by 8 K (c = 4186 J/(kg·K), L = 334,000 J/kg)? Ignore the container.
8. Heat capacity near a continuous transition behaves as C proportional to |t|^(−α) with α = 0.11. By what factor does C grow when |t| shrinks from 0.01 to 0.0001?

## Essay prompts

1. Explain to a cook why a pressure cooker raises the boiling point but squeezing ice lowers its melting point, using the sign of Δv. No equations beyond naming quantities.
2. "Supercooled water proves thermodynamics is wrong, because liquid below 0 °C should be ice." Refute: distinguish stable, metastable, and unstable states with the two-valley landscape, and say what the seed crystal changes.
3. A material shows a sharp heat-capacity peak but no latent heat and no hysteresis. Argue whether its transition is first-order or continuous, and name two further measurements that would settle it.

## Solutions

1. Q = 2.0 × 334,000 = 668,000 J. ΔS = 668,000/273 = 2447 J/K.
2. Q = 0.30 × 2.26 × 10⁶ = 678,000 J. Time = 678,000/1000 = 678 s, about 11 minutes. Real stoves lose heat to the room, so longer in practice.
3. Δv = v_water − v_ice = −9.1 × 10⁻⁵ m³/kg. dp/dT = 334,000/(273 × (−9.1 × 10⁻⁵)) = −1.34 × 10⁷ Pa/K, about −134 atm/K. Lowering melting point by 1 K needs about 134 atm of extra pressure — large, which is why pressure melting alone does not explain skating, though it contributes under a blade's concentrated load.
4. Δp = −0.30 atm = −30,400 Pa. ΔT = Δp/(dp/dT) = −30,400/3630 = −8.4 K, so boiling near 91–92 °C. Approximate because L and Δv themselves change with temperature along the coexistence curve; the slope is local.
5. At |t| = 0.02: 0.02^0.326 = 0.279, m = 0.335. At |t| = 0.001: 0.001^0.326 = 0.105, m = 0.126. Ratio 0.335/0.126 = 2.66, while |t| grew by factor 20; 20^0.326 = 2.66, consistent. Slow growth with |t| is the signature of a small exponent.
6. L = T Δs = 273 × 1200 = 327,600 J/kg, close to ice melting (334,000 J/kg). The numbers were ice in disguise.
7. Heat needed: 1 × 4186 × 8 = 33,488 J. Fraction freezing f satisfies f × 334,000 = 33,488, so f ≈ 0.10. About a tenth freezes suddenly, warming the rest to 0 °C; the remainder then freezes slowly as heat escapes. This sudden partial freezing is the visible "flash" when supercooled water is triggered.
8. C ratio = (0.0001/0.01)^(−0.11) = (0.01)^(−0.11) = 10^0.22 = 1.66. A weak divergence: C grows, but slowly. Small α is why the heat-capacity anomaly, though real, is hard to measure precisely.

## Summary

First-order transitions jump: order parameter, entropy, and density are discontinuous, phases coexist across an interface, latent heat L = T Δs is absorbed at fixed temperature, and metastability, supercooling, nucleation, and hysteresis appear. Continuous transitions have no jump and no latent heat; the order parameter grows as |t|^β and response functions such as heat capacity and susceptibility diverge. The Clausius–Clapeyron equation dp/dT = L/(T Δv) governs coexistence curves, and a first-order line can end at a continuous critical point, as liquid–gas does. You can now classify a transition from measurements and compute latent-heat and coexistence-slope numbers. Forward: Topic 3 builds the Ising model, the simplest microscopic system with a continuous transition, where these ideas can be computed rather than asserted.
