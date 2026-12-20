# Topic 8 — Magnetic Materials and Magnetisation (Introduction)

Slide an iron rod into a solenoid and the field jumps — not by percent, but by factors of hundreds. The same ampere-turns that made 3.8 mT in air now make a field strong enough to lift tools. Nothing about the winding changed; the material added its own contribution. This topic introduces how matter responds magnetically: magnetisation, the H field, permeability, and the three families of behaviour — diamagnetic, paramagnetic, ferromagnetic — with enough honesty about nonlinearity to keep you from misusing the simple formulas.

## Magnetisation and the H field

Atoms carry magnetic dipole moments (electron orbital motion and spin; the quantum story belongs to later sprints). In most materials these moments point randomly and cancel. In a field, they may align partially, giving the material a net dipole moment per unit volume, the **magnetisation** **M**, units A/m (dipole moment A·m² divided by volume m³). The total field inside the material is then

$$ B = μ₀ (H + M) $$

where **H**, the **magnetic field strength** (also A/m), is defined by this relation and is the part tied directly to free currents — the currents in windings, as opposed to the atomic "bound" currents that M represents. Ampère's law in terms of H counts only free current: ∫_C H·ds = I_free,enc. That is H's engineering purpose: the winding designer controls H through ampere-turns (for a solenoid, H ≈ nI inside), and the material's response M(H) then determines B. For a long solenoid with a core, H = nI regardless of core material (approximately, for a closed magnetic circuit), and B = μ₀(nI + M).

A magnetised material can equivalently be described by **bound currents**: a surface current density K_b = M × n̂ on its boundary and volume current J_b = curl M inside, which produce exactly the field that M contributes. You do not need to compute with these yet; you need the picture: iron's contribution is real current-like circulation at atomic scale, aligned. That is why a permanent magnet and a coil are the same kind of object, as Topic 4 claimed.

## Linear materials: permeability and susceptibility

For weak-response materials, M is proportional to H: M = χ_m H, where **χ_m** is the magnetic susceptibility (dimensionless, can be negative). Then

$$ B = μ₀ (1 + χ_m) H = μ H,  with μ = μ_r μ₀ $$

where **μ** is permeability and **μ_r** = 1 + χ_m the relative permeability. Vacuum: μ_r = 1. Air: μ_r ≈ 1.0000004, vacuum for all practical purposes. With a linear core filling a solenoid, B = μ_r μ₀ nI: the field is multiplied by μ_r for the same ampere-turns.

**Diamagnetic** materials (χ_m small and negative, of order −10⁻⁵): bismuth, copper, water, most organic matter. Induced moments oppose the field; the material is weakly repelled from strong-field regions. A frog levitated in a 16 T magnet is diamagnetism of water, demonstrated at heroic field strength. **Paramagnetic** materials (χ_m small and positive, of order +10⁻⁵ to +10⁻³): aluminium, platinum, oxygen. Existing atomic moments align partially against thermal disorder; weakly attracted into strong field. Both effects are tiny: μ_r differs from 1 in the fifth decimal place, and no motor was ever built on them. Their importance is conceptual and in precision measurement, not power engineering.

> **Misconception:** "Iron has μ_r = 5000, so B is always 5000 times the air-core value." μ_r for ferromagnetic material is not a constant; it depends on H, on history, and it collapses toward 1 as the material saturates. Quoting a single μ_r for iron without stating H and operating point is quoting a slogan. The linear formula B = μH is exact only for the weak linear materials above; for iron it is a local approximation on a curve.

## Ferromagnetism: domains, saturation, hysteresis

**Ferromagnetic** materials — iron, nickel, cobalt, and their alloys — have atomic moments that align spontaneously within microscopic regions called **domains**, each domain fully magnetised even with no applied field, but domains pointing in different directions so the bulk M can be zero. An applied H grows favourably oriented domains and rotates others, producing large M at modest H: effective μ_r of hundreds to tens of thousands. This is the multiplier that makes practical electromagnets, motors, and transformers possible.

Three features define ferromagnetic behaviour. **Saturation:** once all domains align, M cannot grow further; M saturates at M_s, and B = μ₀(H + M_s) then grows only with the μ₀H term, slope μ₀, like air. For iron, saturation flux density is about 2.15 T; silicon steel about 2 T; ferrites 0.3–0.5 T. No amount of ampere-turns pushes iron much past 2 T — the ceiling behind Check 2 of Topic 6 and the transformer margin in Topic 7. **Remanence:** remove H and M does not return to zero; the material keeps a remanent magnetisation, which is a permanent magnet if large and stable (hard magnetic materials: high remanence, hard to demagnetise), or a nuisance if small (soft materials for cores: low remanence, easy to cycle). **Coercivity:** the reverse H needed to bring B back to zero; large for permanent-magnet materials, small for core materials. Plotting B against H through a full cycle traces a **hysteresis loop**; its area is energy lost as heat per unit volume per cycle, a direct cost in every AC transformer and motor, minimised by choosing soft, low-coercivity, laminated core steel.

Above the **Curie temperature** (iron: 770 °C), thermal disorder destroys domain alignment and ferromagnetism vanishes, leaving weak paramagnetism. A magnet heated past its Curie point and cooled in zero field comes back demagnetised — a fact used deliberately in some demagnetising procedures and suffered accidentally in overheated motors.

> **Misconception:** "A permanent magnet's field comes from stored energy that runs out as it lifts things." A permanent magnet lifting a load and being pulled off again returns the energy; over a closed cycle the magnet does no net work, like gravity. What degrades magnets is heat, shock, and opposing fields rearranging domains — not use. The energy in a motor comes from the supply, with the magnet providing the field geometry, not the fuel.

## Worked checks

**Check 1 — linear core estimate.** Solenoid n = 2000/m, I = 1.0 A, so H = nI = 2000 A/m. Air core: B = μ₀H ≈ 2.5 mT. With a core of effective μ_r = 800 at this operating point (stated as an operating-point value, not a constant of nature): B ≈ 800 × 2.5 mT = 2.0 T — at iron's saturation ceiling, which tells you μ_r = 800 cannot hold at higher H; the material is already at its limit. The check catches its own approximation: that is what checks are for.

**Check 2 — susceptibility scale.** Aluminium χ_m ≈ +2.2 × 10⁻⁵. In H = 10,000 A/m, M = χ_m H = 0.22 A/m, contributing μ₀M ≈ 2.8 × 10⁻⁷ T against μ₀H ≈ 0.0126 T. A 0.002% correction. Paramagnetism is real and, for engineering fields, negligible — know both halves of that sentence.

**Check 3 — magnetisation of iron.** Saturated iron B_s ≈ 2.15 T with modest H, so M_s ≈ B_s/μ₀ ≈ 2.15/(4π × 10⁻⁷) ≈ 1.7 × 10⁶ A/m. Compare the H a strong solenoid winding provides, of order 10⁴–10⁵ A/m: the material's aligned atomic moments supply the overwhelming majority of B. Ampere-turns are the trigger; the iron is the amplifier.

## Calculation exercises

1. A solenoid n = 1000/m carries I = 2.0 A with an air core. Find H and B inside. A core with effective μ_r = 500 at this operating point is inserted; estimate B and state the caveat.
2. A material has χ_m = −1.0 × 10⁻⁵ (diamagnetic). In H = 50,000 A/m, find M and the sign of its contribution to B. Find μ_r.
3. H = 100 A/m in a linear material μ_r = 1000. Find B and M. (Treat as linear for this exercise; note where real iron would object.)
4. A toroid core, mean radius 0.050 m, N = 400 turns, I = 0.50 A. Find H at the mean radius. With effective μ_r = 2000, estimate B; check against ferrite saturation 0.4 T and comment.
5. Saturated iron M_s ≈ 1.7 × 10⁶ A/m. What H would an air-core solenoid need to reach B = 2.15 T, and what nI does that imply? Compare with Check 1's winding.
6. A permanent magnet material has remanence B_r = 1.2 T and coercivity H_c = 900 kA/m (neodymium class). A soft core steel has H_c ≈ 50 A/m. Which is which in application, and why does the core material's low coercivity matter for AC losses?
7. A core is cycled at 60 Hz; hysteresis loop area is 200 J/m³ per cycle; core volume 0.0020 m³. Find hysteresis power loss.
8. A solenoid H = 5000 A/m has a core whose B is measured as 1.5 T. Find effective μ_r at this operating point and M. If H doubles and B rises only to 1.9 T, what is happening?

## Essay prompts

1. Explain domains to a shopkeeper: why an unmagnetised iron bar is full of aligned atomic magnets yet shows no field, why a coil magnetises it, and why it stays partly magnetised afterward.
2. "Just use a bigger μ_r material and the electromagnet gets arbitrarily strong." Refute using saturation, stating the ceiling for iron and what machine designers do when they need fields beyond it.
3. Soft versus hard magnetic materials: define remanence and coercivity, assign one material class to a transformer core and one to a permanent magnet, and justify each choice by what the device does every cycle or every year.

## Solutions

1. H = nI = 2000 A/m. Air: B = μ₀H = 4π × 10⁻⁷ × 2000 ≈ 2.5 mT. With core: B ≈ 500 × 2.5 mT ≈ 1.26 T. Caveat: μ_r = 500 is an operating-point value; at higher H it falls as saturation approaches, so this estimate does not extrapolate.
2. M = χ_m H = −1.0 × 10⁻⁵ × 50,000 = −0.50 A/m, opposite H, reducing B slightly. μ_r = 1 + χ_m = 0.99999.
3. B = μ_r μ₀ H = 1000 × 4π × 10⁻⁷ × 100 ≈ 0.126 T. M = (μ_r − 1)H ≈ 999 × 100 ≈ 1.0 × 10⁵ A/m. Real iron's μ_r at H = 100 A/m depends on the specific alloy and history; the linear treatment is the exercise's simplification.
4. H = NI/(2πr) = 400 × 0.50/(2π × 0.050) ≈ 637 A/m. B ≈ μ_r μ₀ H = 2000 × 4π × 10⁻⁷ × 637 ≈ 1.6 T. That exceeds ferrite saturation (0.4 T) by a factor of four, so the assumed μ_r cannot hold: the core would saturate near 0.4 T and effective μ_r would collapse. The estimate refutes itself — the correct conclusion is saturation, not 1.6 T.
5. H = B/μ₀ = 2.15/(4π × 10⁻⁷) ≈ 1.7 × 10⁶ A/m, so nI ≈ 1.7 × 10⁶ ampere-turns/m, against Check 1's 2000 ampere-turns/m — about 850 times more, with heating to match. Iron supplies M; air supplies nothing.
6. Neodymium-class (high B_r, high H_c) is the permanent magnet: it must keep its magnetisation against its own demagnetising field and external abuse. Soft steel (low H_c) is the core: it must reverse magnetisation every half-cycle with minimal energy loss, and hysteresis loss per cycle grows with loop width, hence with coercivity. Swapping them gives a transformer that heats and a magnet that forgets.
7. Energy per cycle = 200 × 0.0020 = 0.40 J. At 60 cycles/s, power = 24 W of heat in the core from hysteresis alone. (Eddy currents add more; lamination fights those.)
8. μ_r = B/(μ₀H) = 1.5/(4π × 10⁻⁷ × 5000) ≈ 239. M = B/μ₀ − H ≈ 1.19 × 10⁶ − 5000 ≈ 1.19 × 10⁶ A/m, most of B coming from M. Doubling H to 10,000 A/m raises B only to 1.9 T: the core is approaching saturation, domains nearly all aligned, incremental μ_r collapsing toward 1. Extra ampere-turns now buy mostly heat.

## Summary

Magnetisation M (A/m) is dipole moment per volume; B = μ₀(H + M), with H set by free currents (H ≈ nI in a solenoid) and M the material's response. Weak linear materials obey B = μ_rμ₀H with μ_r within a hair of 1 (diamagnetic below, paramagnetic above); ferromagnets align domains to give effective μ_r of hundreds to thousands, bounded by saturation near 2 T for iron, with remanence, coercivity, and hysteresis deciding soft-core versus permanent-magnet use. You can now estimate core fields with stated operating-point caveats and recognise saturation when an estimate refutes itself. Forward: em-faraday-induction makes flux change with time — the step from static fields to generators, transformers, and Maxwell's equations.
