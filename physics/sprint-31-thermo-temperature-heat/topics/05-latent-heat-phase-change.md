# 5. Latent Heat and Phase Change

Ice in a drink keeps it near 0 °C for a long time, then, once the ice is gone, the drink warms quickly. A pot of boiling water stays at 100 °C however fiercely the burner roars; the extra power only boils it away faster. Energy is clearly entering, yet temperature refuses to rise. The energy is paying for a rearrangement of matter: breaking the ordered structure of ice, or pulling liquid molecules apart into gas. That payment is latent heat, and it is large.

## Phases and latent heat

A **phase** is a physically distinct form of matter: solid, liquid, gas, with uniform properties. **Phase change** converts one to another: melting, freezing, vaporisation, condensation, sublimation (solid directly to gas, as dry ice and freezer-burned food show).

**Latent heat** L is energy per unit mass required for phase change at constant temperature and pressure:

$$Q = m L$$

For water: latent heat of fusion L_f ≈ 334 kJ/kg for melting ice at 0 °C. Latent heat of vaporisation L_v ≈ 2257 kJ/kg for boiling at 100 °C and 1 atm; at body temperature evaporation needs even more per kilogram, about 2430 kJ/kg. Sign reverses on freezing and condensation: energy is released. That release is why steam condensing on skin scalds, why frost formation warms plant tissue slightly, and why a refrigerator's condenser must dump the latent energy its evaporator absorbed.

Compare scales. Melting 1 kg ice takes 334 kJ, enough to warm 1 kg liquid water by 334,000/4186 ≈ 80 K. Vaporising 1 kg water takes 2257 kJ, enough to warm it by about 539 K if it stayed liquid, which it cannot. Phase change is energetically expensive because intermolecular bonds are being broken or formed. Temperature, tracking average kinetic energy, stays fixed while potential energy changes.

## The heating curve

Heat ice steadily from −20 °C to steam at 120 °C and temperature versus energy added has flat plateaus at 0 °C and 100 °C, with sloped segments between. Slope is 1/(m c) on each segment: steam and ice segments are steeper than liquid because their c values are smaller. Plateau length is m L. Any calorimetry problem crossing a phase boundary must be split into segments: warm to transition, change phase, warm in new phase. Adding one Q = m c ΔT across a plateau is the standard fatal error.

## Worked example 1: ice to warm water

Convert 0.50 kg ice at −10 °C to water at 20 °C. Three segments. Warm ice: 0.50 × 2100 × 10 = 10,500 J. Melt: 0.50 × 334,000 = 167,000 J. Warm water: 0.50 × 4186 × 20 = 41,860 J. Total ≈ 219,000 J = 219 kJ. Melting dominates, about 76% of the total. At 1000 W ideal, about 219 s. Check: most energy goes to the plateau, so an estimate ignoring melting, about 52 kJ, would be wrong by a factor of four. Segment accounting prevents that.

## Worked example 2: ice in a drink, and steam burn

How much ice at 0 °C melts cooling 0.30 kg drink, treated as water, from 25 °C to 5 °C? Drink releases 0.30 × 4186 × 20 = 25,116 J. Melted ice mass = 25,116/334,000 ≈ 0.075 kg, 75 g, if meltwater warming is neglected. Including meltwater warming to 5 °C changes the result slightly; state the approximation. If instead 0.10 kg ice is present, not all melts and the mixture sits at 0 °C with ice remaining. Deciding which case applies — all melts or temperature pinned at plateau — is the key step in such problems. Compute energy available, compare with energy needed to melt all, then choose the branch.

Steam: 0.020 kg steam at 100 °C condenses on skin and the resulting water cools to 35 °C. Condensation releases 0.020 × 2,257,000 = 45,140 J. Cooling releases 0.020 × 4186 × 65 ≈ 5442 J. Total about 50.6 kJ. The same mass of liquid water at 100 °C cooling to 35 °C releases only the 5.4 kJ. Steam delivers roughly nine times more. That is the quantitative content of "steam burns are worse".

## Evaporation, boiling, and pressure

**Evaporation** is escape of fast molecules from a liquid surface below boiling point. It cools what remains, because the escapees carried above-average energy. Sweating exploits L_v: evaporating 0.50 kg sweat removes about 0.50 × 2.43 MJ ≈ 1.2 MJ. Over an hour that is about 340 W of cooling, comparable to hard exercise heat production. Humidity defeats it: air already saturated with vapour accepts little more, sweat drips instead of evaporating, and cooling collapses. equatorial heat with high humidity is dangerous for exactly this reason.

**Boiling** is vaporisation throughout the liquid when vapour pressure equals surrounding pressure. Lower pressure lowers boiling point: at high altitude water boils below 100 °C and cooking slows because the water itself is cooler, not because boiling is weaker. A pressure cooker raises pressure, boiling near 120 °C, and cooks faster. Conversely, a sealed system and a vacuum pump can make water boil at room temperature.

Phase boundaries shift with pressure generally, described by a phase diagram. Water is unusual: ice is less dense than liquid, so increased pressure lowers melting point slightly, and ice floats, insulating lakes below. Most substances contract on freezing and their solids sink in their melt. Water's anomaly also drives frost heave and burst pipes: freezing expansion, Topic 7, about 9% by volume.

**Supercooling** is liquid cooled below freezing point without solidifying, for lack of nucleation sites; a disturbance triggers sudden freezing and temperature jumps back to 0 °C as latent energy releases. It is a reminder that equilibrium phase rules describe the stable state, while kinetics can delay reaching it.

> **Misconception:** "Boiling water gets hotter if the flame is bigger, and ice at 0 °C cannot absorb energy." At fixed pressure, boiling temperature is pinned; bigger flame increases vaporisation rate, wasting energy and risking boil-dry. Ice at 0 °C absorbs 334 kJ/kg while melting at constant temperature. Temperature is not an energy meter; plateaus prove it.

## Exercises

1. Energy to melt 2.0 kg ice at 0 °C? To vaporise 0.20 kg water at 100 °C?
2. Convert 0.20 kg ice at 0 °C to water at 50 °C. Total energy, by segments.
3. A 1500 W kettle, 90% efficient, boils 1.0 kg water from 25 °C and then boils away 0.050 kg. Find total time.
4. How much ice at 0 °C must melt to cool 0.50 kg water from 30 °C to 10 °C, neglecting meltwater warming? Then estimate correction direction.
5. 0.050 kg ice at 0 °C is added to 0.20 kg water at 20 °C in insulation. Does all ice melt? Find final state.
6. Sweat evaporates at 0.80 kg per hour. Cooling power, using L_v = 2430 kJ/kg? What if humidity halves evaporation?
7. Steam at 100 °C condenses and cools to 40 °C. Energy released per kilogram, total? Ratio to liquid water cooling 100 °C to 40 °C?
8. A freezer must freeze 1.0 kg water at 20 °C to ice at −18 °C. Energy to remove, by segments? If it removes heat at 100 W, ideal time?

## Solutions

1. Melt: 2.0×334 kJ = 668 kJ. Vaporise: 0.20×2257 kJ ≈ 451 kJ.
2. Melt: 0.20×334,000 = 66,800 J. Warm: 0.20×4186×50 = 41,860 J. Total ≈ 108.7 kJ.
3. Warm: 1.0×4186×75 = 313,950 J. Boil away: 0.050×2,257,000 = 112,850 J. Total 426,800 J. Useful power 1350 W. Time ≈ 316 s, about 5.3 minutes.
4. Water releases 0.50×4186×20 = 41,860 J. Ice melted = 41,860/334,000 ≈ 0.125 kg. Meltwater must also warm to 10 °C, absorbing extra, so slightly less ice is needed than 125 g if final mass includes meltwater at 10 °C; full solution gives about 0.111 kg. Approximation stated, direction known.
5. Water cooling to 0 °C releases 0.20×4186×20 = 16,744 J. Melting all ice needs 0.050×334,000 = 16,700 J. Almost exactly enough: essentially all ice melts and final temperature is near 0 °C, about 0.04 °C by these numbers. Branch decision was the point; near equality means table-value rounding matters.
6. Energy per hour = 0.80×2.43 MJ = 1.944 MJ. Power = 1.944×10⁶/3600 = 540 W. Halved evaporation gives about 270 W, and unevaporated sweat gives almost no cooling.
7. Condensation 2257 kJ plus cooling 4186×60 ≈ 251 kJ gives about 2508 kJ/kg. Liquid alone gives 251 kJ/kg. Ratio about 10.
8. Cool water: 4186×20 = 83,720 J. Freeze: 334,000 J. Cool ice: 2100×18 = 37,800 J. Total ≈ 455,500 J. At 100 W, 4555 s, about 76 minutes ideal; real freezer longer with losses and warm air ingress.

## Essay prompts

1. Explain the heating curve to a cook: why a fiercer flame does not make boiling water hotter, what it does instead, and when that matters.
2. Why does humidity make heat dangerous even at the same air temperature? Use latent heat and a cooling-power estimate.
3. Ice floats and lakes freeze from the top. Explain the consequences for fish, pipes, and roads, and why most other liquids would behave differently.

## Summary

Phase change absorbs or releases latent heat Q = m L at constant temperature: fusion 334 kJ/kg and vaporisation 2257 kJ/kg for water. Heating curves have plateaus; problems must be segmented, and mixing problems require deciding whether the phase change completes. Evaporation cools powerfully until humidity blocks it.

What you can now do: do multi-segment energy accounting, decide plateau branches, and estimate evaporative and steam-burn energies.

Forward link: Topic 6 turns to gases, where pressure, volume, and absolute temperature lock together (thermo-temperature-heat).
