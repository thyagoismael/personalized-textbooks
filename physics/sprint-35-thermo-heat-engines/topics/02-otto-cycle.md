# Topic 2 — The Otto Cycle: Petrol Engines

A petrol engine squeezes a fuel–air mixture, ignites it with a spark, and lets the hot gas push the piston down. The **Otto cycle** is the idealised model of that process: four reversible steps for an ideal gas, with combustion replaced by heat added from outside at constant volume. It is not a picture of the real engine — valves, turbulence, and chemistry are missing — but it predicts correctly how efficiency depends on the one geometric number designers control first: how much the mixture is compressed.

Definitions. **Compression ratio** r = V_max/V_min, the ratio of cylinder volume with piston at the bottom to volume at the top. Typical petrol values are 8 to 12. **γ (gamma)** = C_p/C_v is the heat-capacity ratio, about 1.4 for air at room temperature, falling toward 1.3 for hot combustion gas. An **adiabatic** step exchanges no heat; a reversible adiabatic step also keeps entropy constant and obeys TV^(γ−1) = constant and pV^γ = constant, from PHYS-033.

## The four steps

Label the states 1 to 4. Start at state 1: piston down, cylinder full of fresh mixture at about ambient temperature and pressure.

- **1 to 2, adiabatic compression.** Piston rises, volume falls by factor r, temperature and pressure rise. No heat exchange in the model; in reality the walls take some.
- **2 to 3, constant-volume heat addition.** Spark ignites the mixture; burning is fast compared with piston motion, so volume is nearly fixed while pressure and temperature jump. Heat Q_h enters here in the model.
- **3 to 4, adiabatic expansion.** Hot gas pushes the piston down, volume grows by factor r, temperature and pressure fall. This is the power stroke.
- **4 to 1, constant-volume heat rejection.** Exhaust valve opens, pressure drops, heat Q_c leaves in the model. The real engine then expels burnt gas and draws in fresh mixture.

On a pressure–volume diagram the loop's enclosed area is net work. Note the shape: two adiabats joined by two vertical lines.

## Efficiency depends only on r and γ

Heat added at constant volume: Q_h = nC_v(T_3 − T_2). Heat rejected: Q_c = nC_v(T_4 − T_1). So η = 1 − (T_4 − T_1)/(T_3 − T_2). The adiabatic relations give T_2 = T_1 r^(γ−1) and T_3 = T_4 r^(γ−1). Substituting, the temperature differences share the factor r^(γ−1), and everything cancels except:

$$η_{Otto} = 1 - 1/r^{γ-1}$$

With γ = 1.4: r = 8 gives η = 1 − 8^(−0.4) = 0.565. r = 10 gives 0.602. r = 12 gives 0.630. Real petrol engines achieve roughly 0.25 to 0.40 at the shaft, best at favourable load. The gap comes from heat loss to walls, finite burning time, pumping work moving gas through valves, friction, and γ being lower for hot gas. The formula still teaches the right lesson: efficiency rises with compression ratio, with diminishing returns. Going from r = 8 to 10 gains about 3.7 points; 10 to 12 gains 2.8 points, while mechanical stress and knock risk keep climbing.

**Knock** (detonation) is the limit. Compress too far and the unburnt mixture ahead of the flame front auto-ignites explosively, hammering the piston. Fuel **octane rating** measures resistance to knock. Ethanol, common in Brazilian fuel, has high octane and allows higher compression; flex-fuel engines compromise because they must also run on petrol. Direct injection, cooled exhaust-gas recirculation, and careful combustion-chamber shape push the knock limit, which is why modern engines run r near 12 to 14 in some Atkinson-cycle variants, where late intake-valve closing makes effective compression smaller than expansion.

Work and power need pressures and speed. **Mean effective pressure** (MEP) is defined by W_net = MEP × (V_max − V_min): the constant pressure that would do the same work over the swept volume. It lets you compare engines of different sizes. A 2.0 litre four-stroke engine at 3000 rpm completes 25 power cycles per second per cylinder set — each cylinder fires once per two revolutions — so total swept-volume rate is 0.002 m³ × 25 = 0.05 m³/s. At MEP 1.0 MPa, power = 1.0 × 10⁶ × 0.05 = 50 kW. Check the units: pascal × cubic metres per second = watts. Good.

> **Misconception:** "Higher compression ratio always means a better engine, so raise it without limit." Efficiency gains shrink, knock and peak pressure grow, parts must be stronger and heavier, and friction rises. The optimum is an engineering compromise, not the maximum the formula allows. The formula also assumes γ = 1.4; using it for hot gas overstates efficiency.

> **Misconception:** "The Otto efficiency formula is the engine's real efficiency." It is the air-standard ideal: reversible, no heat loss, instant burning, ideal gas. Treat it as a ceiling for that geometry, like Carnot but tighter because it respects the cycle shape. Real brake efficiency is typically half to two-thirds of the Otto value.

## Worked checks

**Check 1 — temperatures.** r = 10, γ = 1.4, T_1 = 300 K. T_2 = 300 × 10^0.4 = 300 × 2.51 = 754 K. Combustion raises gas to T_3 = 2500 K. Then T_4 = 2500/2.51 = 996 K. Exhaust gas leaves near 1000 K in the model; real exhaust is cooler after blowdown and mixing, but the order is right, and it shows why exhaust heat recovery is tempting and why exhaust valves live hard lives.

**Check 2 — pressures.** p_1 = 100 kPa, r = 10. p_2 = p_1 r^γ = 100 × 10^1.4 = 100 × 25.1 = 2510 kPa. Constant-volume heating multiplies pressure by T_3/T_2 = 2500/754 = 3.3, so p_3 ≈ 8300 kPa = 83 bar. That peak pressure, repeated thousands of times per minute, is what head gaskets and bearings must survive.

**Check 3 — heat account.** Per mole of mixture with C_v = 20.8 J/(mol·K) (γ = 1.4 gives C_v = R/(γ−1) = 20.8): Q_h = 20.8 × (2500 − 754) = 36,300 J. Q_c = 20.8 × (996 − 300) = 14,500 J. W = 21,800 J, η = 0.60, matching the formula. Internal consistency confirmed.

**Check 4 — part load.** A petrol engine controls power by throttling intake air, so at light load the cylinder fills at low pressure and pumping work eats a larger share. Efficiency falls sharply at part load, which is why a big engine cruising gently wastes fuel and why downsized turbocharged engines exist: small displacement working hard beats large displacement idling along.

## Calculation exercises

1. Compute η_Otto for r = 6, 9, 11, 14 with γ = 1.4. Comment on diminishing returns.
2. Repeat r = 10 with γ = 1.3. How much efficiency does the lower γ cost?
3. An Otto cycle has T_1 = 290 K, r = 9, γ = 1.4, T_3 = 2400 K. Find T_2, T_4, and η two ways: formula and temperature differences.
4. With p_1 = 95 kPa and the data of exercise 3, find p_2 and p_3.
5. A 1.6 litre four-stroke engine runs at 4000 rpm with MEP 0.90 MPa. Find power. What MEP is needed for 90 kW at the same speed?
6. An engine with r = 10 has ideal η = 0.60 but brake η = 0.32. It delivers 80 kW. Find fuel heat rate, and the rate at which the ideal cycle would have delivered 80 kW from the same heat input per cycle scaled accordingly. State what the comparison means.
7. Compression heats mixture from 300 K; auto-ignition concerns begin near 800 K at the end of compression in this simplified model. Find the largest r with γ = 1.4 keeping T_2 at or below 800 K.
8. Per mole, an Otto cycle absorbs 30,000 J at constant volume with r = 8, γ = 1.4, T_1 = 300 K. Find T_2, T_3, W, and Q_c.

## Essay prompts

1. Explain knock to a mechanic: what happens in the cylinder, why higher compression and lower octane provoke it, and why ethanol helps.
2. Why do petrol engines lose so much efficiency at part load, and how do downsizing, turbocharging, and hybridisation each attack that loss?
3. The Otto model replaces combustion with external heat addition. Name three real effects this hides and say how each moves real efficiency away from the formula.

## Solutions

1. r = 6: 1 − 6^(−0.4) = 0.512. r = 9: 0.585. r = 11: 0.617. r = 14: 0.652. Each step gains less; doubling r from 7 to 14 would gain only about 11 points.
2. η = 1 − 10^(−0.3) = 1 − 0.501 = 0.499. The lower γ costs about 10 points, a large part of the ideal-versus-real gap.
3. r^0.4 = 9^0.4 = 2.41. T_2 = 290 × 2.41 = 698 K. T_4 = 2400/2.41 = 997 K. Formula: η = 1 − 1/2.41 = 0.585. Differences: 1 − (997 − 290)/(2400 − 698) = 1 − 707/1702 = 0.585. Agreement as required.
4. p_2 = 95 × 9^1.4 = 95 × 21.7 = 2060 kPa. p_3 = p_2 × T_3/T_2 = 2060 × 2400/698 = 7080 kPa, about 71 bar.
5. Cycles per second = 4000/120 = 33.3. Swept rate = 0.0016 × 33.3 = 0.0533 m³/s. Power = 0.90 × 10⁶ × 0.0533 = 48 kW. For 90 kW, MEP = 90,000/0.0533 = 1.69 MPa, high but reachable with turbocharging.
6. Fuel heat rate = 80/0.32 = 250 kW. Ideal cycle at that heat rate would give 0.60 × 250 = 150 kW. The comparison shows losses consume nearly half the ideal work; it does not mean 150 kW is achievable, since the ideal assumes away friction, heat loss, and finite burning.
7. r^0.4 = 800/300 = 2.667, so r = 2.667^2.5 = 11.6. Above roughly r = 12, this simplified criterion predicts knock risk, matching practice.
8. r^0.4 = 8^0.4 = 2.30. T_2 = 689 K. Q_h = C_v(T_3 − T_2) with C_v = 20.8: T_3 − T_2 = 30,000/20.8 = 1442 K, T_3 = 2131 K. η = 1 − 1/2.30 = 0.565. W = 0.565 × 30,000 = 16,950 J. Q_c = 13,050 J.

## Summary

The Otto cycle — adiabatic compression and expansion, constant-volume heat addition and rejection — has η = 1 − r^(1−γ), rising with compression ratio until knock, stress, and diminishing returns stop you. You can now compute cycle temperatures, pressures, work, and power from r, γ, and MEP. Forward: Topic 3 treats the diesel cycle, where compression ignition permits far higher r (node thermo-heat-engines).
