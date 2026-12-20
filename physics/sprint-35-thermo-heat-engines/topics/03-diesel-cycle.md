# Topic 3 — The Diesel Cycle

A diesel truck climbing a grade near the equator is doing something a petrol car cannot: burning fuel at compression ratios of 16 to 22, with no spark plugs, and converting a larger share of fuel heat into work. The trick is order of operations. Compress air alone, very hard, until it is hot enough to ignite fuel on contact. Then inject fuel; it burns as it enters, while the piston is already moving down. The **Diesel cycle** models this with heat addition at constant pressure instead of constant volume.

Definitions. **Cutoff ratio** r_c = V_3/V_2, the factor by which volume grows during heat addition, typically 1.5 to 2.5. Compression ratio r and γ mean the same as in Topic 2. **Compression ignition** means the fuel ignites from the temperature of compressed air, roughly 800 to 1000 K at injection, not from a spark.

## The four steps

- **1 to 2, adiabatic compression** of air alone, r = 16 to 22. Temperature reaches 900 K or more; pressure reaches 40 to 60 bar before any fuel burns.
- **2 to 3, constant-pressure heat addition.** Fuel injects and burns; the piston moves down so pressure stays roughly constant while volume grows by r_c and temperature rises further.
- **3 to 4, adiabatic expansion** to full volume, doing the power stroke.
- **4 to 1, constant-volume heat rejection** as exhaust opens.

Because heat addition happens while volume expands, some of the heat immediately becomes work during burning itself. That is the structural difference from Otto, where all heat arrives before expansion begins.

## Efficiency formula

Q_h = nC_p(T_3 − T_2) at constant pressure. Q_c = nC_v(T_4 − T_1) at constant volume. Using adiabatic relations and T_3 = r_c T_2, algebra gives:

$$η_{Diesel} = 1 - (1/r^{γ-1}) × [(r_c^γ - 1)/(γ(r_c - 1))]$$

The bracketed factor exceeds 1 whenever r_c > 1, so at the same compression ratio a Diesel cycle is less efficient than an Otto cycle. That surprises many people. Diesel engines win in practice not because their cycle shape is superior, but because compressing air alone avoids knock, permitting r near 20 where no petrol engine can go. Compare honestly: Otto at r = 10, γ = 1.4 gives 0.602. Diesel at r = 10, r_c = 2 gives 1 − (1/2.51) × [(2^1.4 − 1)/(1.4 × 1)] = 1 − 0.398 × 1.171 = 0.534. Diesel at r = 20, r_c = 2: 20^0.4 = 3.31, η = 1 − (1/3.31) × 1.171 = 0.646. The high compression more than pays for the cutoff penalty.

Smaller cutoff ratio helps: injecting fuel faster, so burning finishes earlier in the stroke, moves the cycle toward Otto shape. Modern common-rail injection at pressures above 2000 bar, with multiple precisely timed injections per cycle, exists largely to control this, plus noise and emissions. Large marine diesels run slowly, burn fuel in a controlled way, and reach brake efficiencies above 0.50, the highest of any heat engine in regular service. A ship engine at 50% efficiency and a car petrol engine at 30% are both "engines"; the difference is compression ratio, size, speed, and how much cost per kilowatt the owner can justify.

Diesels also keep efficiency at part load better than petrol engines. Power is controlled by fuel quantity, not by throttling air, so pumping losses stay small and the cylinder always compresses a full charge of air. This is why trucks, buses, tractors, and generators use diesel where fuel cost dominates, despite heavier construction to withstand peak pressures of 150 to 200 bar in modern designs.

> **Misconception:** "Diesel fuel contains more energy, and that is why diesels are efficient." Diesel does carry about 10% more energy per litre than petrol, which helps range per tank. But efficiency is work divided by heat in; energy per litre cancels. The efficiency advantage comes from compression ratio and unthrottled operation, not from the fuel's energy density.

> **Misconception:** "At the same compression ratio, diesel beats petrol." The formula says the opposite: constant-pressure heat addition is thermodynamically inferior to constant-volume at fixed r. Diesel wins by being allowed a much larger r. Comparing engines without stating r is meaningless.

## Worked checks

**Check 1 — compression temperature.** r = 18, γ = 1.4, T_1 = 300 K. T_2 = 300 × 18^0.4 = 300 × 3.18 = 954 K. Hot enough to ignite injected diesel. On a cold morning with T_1 = 260 K and slow cranking losing heat to walls, T_2 may fall short, which is why glow plugs and intake heaters exist.

**Check 2 — efficiency.** r = 18, r_c = 2, γ = 1.4. r^0.4 = 3.18. Bracket: (2^1.4 − 1)/(1.4) = (2.64 − 1)/1.4 = 1.171. η = 1 − 1.171/3.18 = 0.632. Real truck engines reach 0.42 to 0.46 at best point; the gap is friction, heat loss, turbocharger and pumping work, and γ below 1.4 for hot gas.

**Check 3 — cutoff effect.** Same r = 18 but r_c = 1.5: bracket = (1.5^1.4 − 1)/(1.4 × 0.5) = (1.76 − 1)/0.70 = 1.089. η = 1 − 1.089/3.18 = 0.658. Faster burning gains 2.6 points of ideal efficiency. At r_c = 2.5: bracket = (3.61 − 1)/(1.4 × 1.5) = 1.243, η = 0.609. Slow burning is expensive.

**Check 4 — fuel saving.** A truck needs 200 kW average. At brake η = 0.44, fuel heat rate = 455 kW. A petrol engine at 0.30 would need 667 kW. Over 2000 hours a year the difference is (667 − 455) × 2000 = 424,000 kWh of heat, about 1527 GJ, roughly 36,000 litres of diesel equivalent. That is the economic wall petrol trucks run into.

## Calculation exercises

1. Compute η_Diesel for r = 16, 20, 22 with r_c = 2, γ = 1.4. Compare with Otto at r = 10.
2. At r = 20, compute η for r_c = 1.2, 2, 3. What does the trend tell an injection-system designer?
3. A diesel compresses air from 295 K at r = 17, γ = 1.4. Find T_2. If heat addition at constant pressure raises temperature to 2400 K, find r_c and η.
4. With p_1 = 100 kPa, r = 17, γ = 1.4, find p_2. Heat addition is at constant pressure, so state p_3. Compare with the Otto peak pressure in Topic 2, Check 2, and comment.
5. A marine diesel delivers 20 MW at brake η = 0.52. Find fuel heat rate and waste-heat rate. Fuel carries 42 MJ/kg; find fuel consumption in kg per hour and tonnes per day.
6. A generator diesel runs 5000 h/year at 100 kW output. Compare annual fuel heat at η = 0.40 versus a petrol unit at η = 0.27.
7. Show numerically that Diesel at r = 12, r_c = 2 is less efficient than Otto at r = 12, γ = 1.4 both. Then find the Diesel r (r_c = 2) that matches Otto r = 12. Try r = 16 and r = 18.
8. Per mole of air, C_p = 29.1 and C_v = 20.8 J/(mol·K). A Diesel cycle has T_1 = 300 K, r = 18, r_c = 2, γ = 1.4. Find T_2, T_3, T_4, Q_h, Q_c, W, η.

## Essay prompts

1. Explain why a diesel needs no spark plug but needs a much stronger, heavier engine than a petrol engine of the same power.
2. A salesman says diesel efficiency proves constant-pressure burning is superior. Refute or qualify this using the formulas, stating the comparison that is actually fair.
3. Why do large slow marine diesels reach efficiencies no car engine approaches? Discuss size, speed, compression, heat loss scaling, and cost tolerance.

## Solutions

1. Bracket for r_c = 2 is 1.171. r = 16: 16^0.4 = 3.03, η = 1 − 1.171/3.03 = 0.614. r = 20: 0.646. r = 22: 22^0.4 = 3.44, η = 0.660. All exceed Otto r = 10 at 0.602, because of higher r.
2. r = 20, r^0.4 = 3.31. r_c = 1.2: bracket = (1.2^1.4 − 1)/(1.4 × 0.2) = 0.291/0.28 = 1.039, η = 0.686. r_c = 2: 0.646. r_c = 3: bracket = (4.66 − 1)/(1.4 × 2) = 1.307, η = 0.605. Faster, earlier burning pays; injection speed and mixing are efficiency features.
3. 17^0.4 = 3.10. T_2 = 295 × 3.10 = 915 K. At constant pressure T scales with V, so r_c = 2400/915 = 2.62. Bracket = (2.62^1.4 − 1)/(1.4 × 1.62) = (3.85 − 1)/2.27 = 1.256. η = 1 − 1.256/3.10 = 0.595.
4. p_2 = 100 × 17^1.4 = 100 × 52.7 = 5270 kPa. p_3 = p_2 = 5270 kPa in the model. Otto peak was about 8300 kPa at r = 10 because constant-volume burning spikes pressure; real modern diesels exceed the model value with turbocharging, reaching 150 bar and beyond, which the structure must carry.
5. Fuel heat = 20/0.52 = 38.5 MW. Waste = 18.5 MW. Per hour: 38.5 × 3600 = 138,500 MJ, divided by 42 = 3298 kg/h, about 79 tonnes per day. Large, but a ship moves tens of thousands of tonnes of cargo on it.
6. Diesel fuel heat rate = 100/0.40 = 250 kW; annual = 250 × 5000 = 1.25 × 10⁶ kWh of heat. Petrol: 100/0.27 = 370 kW; annual 1.85 × 10⁶ kWh. Difference 600,000 kWh of heat per year, the reason standby sets that run rarely may still be petrol or gas while prime-power sets are diesel.
7. Otto r = 12: η = 0.630. Diesel r = 12, r_c = 2: 12^0.4 = 2.70, η = 1 − 1.171/2.70 = 0.566. Diesel r = 16: 0.614, still below. r = 18: 0.632, about equal. Diesel needs roughly r = 18 to match Otto r = 12 in the ideal model, and it can have it because air-only compression avoids knock.
8. T_2 = 300 × 3.18 = 954 K. T_3 = r_c T_2 = 1908 K. Expansion from V_3 to V_1 is ratio r/r_c = 9, so T_4 = T_3/9^0.4 = 1908/2.41 = 792 K. Q_h = 29.1 × (1908 − 954) = 27,760 J. Q_c = 20.8 × (792 − 300) = 10,230 J. W = 17,530 J. η = 17,530/27,760 = 0.632, matching Check 2.

## Summary

The Diesel cycle adds heat at constant pressure, giving η = 1 − [1/r^(γ−1)] × [(r_c^γ − 1)/(γ(r_c − 1))]. At fixed r it loses to Otto; it wins in practice through compression ratios near 20 and unthrottled part-load operation. You can now compute diesel temperatures, pressures, efficiency, and fuel use, and state fair comparisons. Forward: Topic 4 leaves pistons for the Rankine steam cycle that generates most electricity (node thermo-heat-engines).
