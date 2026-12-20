# Topic 6 — Multi-Loop Circuits, Power, and Energy in Circuits

A solar panel, a battery, and a load meet at one junction in a small off-grid system. The panel pushes current in, the load takes current out, and the battery either charges or discharges depending on which is bigger. No series-parallel reduction describes that; the battery branch current can even reverse sign between noon and night. This topic solves such multi-loop circuits systematically, then does the accounting that matters for bills, batteries, and heat: power and energy, element by element, with a balance check that must close.

## Power: three forms, one quantity

**Electric power** P is the rate of energy transfer, in watts, 1 W = 1 J/s. For any element with voltage V across it and current I through it:

$$ P = VI $$

For a resistor, substitute Ohm's law to get the equivalent forms P = I²R and P = V²/R. Use whichever matches the quantities you know, and use a second form as a check. Sign convention: if current enters the positive-voltage terminal, the element absorbs power (load). If current leaves the positive terminal, it delivers power (source). Resistors always absorb; their I²R is always heat. Sources can do either, as the charged battery in Topic 5 showed.

Energy is power accumulated over time: E = Pt for constant power, or the integral of P dt in general. The practical unit is the kilowatt-hour: 1 kWh = 1000 W × 3600 s = 3.6 × 10⁶ J = 3.6 MJ. A 2000 W heater running 3.0 h uses 6.0 kWh. At an illustrative price of R$0.90 per kWh, that is R$5.40. Prices vary by distributor, tariff band, and taxes; the physics is the kWh, the economics is a multiplication you must redo with your real tariff. Separating the two is exactly the gross-versus-net discipline applied to electricity bills.

**Worked example 1 — what a load really costs.** A refrigerator draws an average of 120 W over a day (compressor cycling included). Daily energy: 0.120 kW × 24 h = 2.88 kWh. Monthly, 30 days: about 86 kWh. A 60 W incandescent lamp used 5 h/day uses 0.30 kWh/day, 9.0 kWh/month. An LED giving similar light at 9 W uses 1.35 kWh/month. The comparison that matters is energy, power × time, not power alone. A powerful device used briefly can cost less than a weak device left on always. Standby loads are the classic trap: 5 W, 24 h/day, is 3.6 kWh/month per device, forever.

## Solving multi-loop circuits: nodal analysis

The most reliable hand method is **nodal analysis**. Choose a reference node, ground, 0 V. Label the voltage at each other essential node. At each such node, write the junction rule: sum of currents leaving through each branch equals zero. Current through a branch containing a resistor R between node voltage V and a source ε (positive terminal toward the resistor) is (V − ε)/R, leaving the node. Solve the resulting linear equations. For one unknown node voltage, it is one equation. This method scales: circuit simulators use a grown-up version of exactly this.

**Worked example 2 — panel, battery, load.** Simplify: node X connects three branches to ground. Branch 1: a 12 V source in series with 2.0 Ω. Branch 2: a 6.0 V source in series with 3.0 Ω. Branch 3: a 6.0 Ω load resistor. Find V_X and all branch currents. Currents leaving X: (V_X − 12)/2.0 through branch 1, (V_X − 6.0)/3.0 through branch 2, V_X/6.0 through the load. Sum zero:

(V_X − 12)/2 + (V_X − 6)/3 + V_X/6 = 0. Multiply by 6: 3V_X − 36 + 2V_X − 12 + V_X = 0, so 6V_X = 48 and V_X = 8.0 V.

Branch currents leaving X: (8 − 12)/2 = −2.0 A, meaning 2.0 A enters X from the 12 V source. (8 − 6)/3 = 0.67 A leaves into the 6 V branch, charging that source. Load current: 8/6 = 1.33 A. Junction check: entering 2.0 A, leaving 0.67 + 1.33 = 2.0 A. Power check: 12 V source delivers εI = 12 × 2.0 = 24 W. Resistors dissipate: 2 Ω branch I²R = 4 × 2 = 8.0 W; 3 Ω branch (0.67)² × 3 ≈ 1.33 W; load V²/R = 64/6 ≈ 10.67 W. The 6 V source absorbs εI = 6.0 × 0.67 = 4.0 W as charging. Total absorbed: 8.0 + 1.33 + 10.67 + 4.0 = 24 W. Balance closes. If your balance does not close, stop and find the error; do not present the numbers.

Note what the solution says physically. The node sits at 8 V, above the 6 V source, so current is forced backward into it. In a real system that source had better be a rechargeable battery, not a primary cell or a device that objects. Circuit analysis predicts the insult; design must prevent it, with diodes, controllers, or matched voltages.

> **Misconception:** "Power is a property of a device, like its weight: a 100 W lamp always uses 100 W." No. The rating assumes rated voltage. Run that lamp, resistance roughly fixed when hot, at half voltage and P = V²/R gives one quarter of the power, 25 W. Power depends on operating conditions. The label tells you one point, not a constant of nature.

## Efficiency and where energy goes

**Efficiency** η (eta) is useful power out divided by total power in. Every real conversion loses some energy as heat. A motor drawing 500 W electrical and delivering 400 W mechanical has η = 80%; 100 W heats the motor. Chain efficiencies multiply: supply 90%, controller 95%, motor 80% gives 0.90 × 0.95 × 0.80 ≈ 68% overall. This multiplication is why long conversion chains are expensive and why direct use of electricity for heat, η near 100% at the element, can still be wasteful at system level if the electricity was generated thermally at 35% efficiency. Always state the boundary inside which efficiency is computed.

Energy storage accounting uses the same ledger. Charging a battery at 14 V and 10 A for 5 h inputs 14 × 10 × 5 = 700 Wh. If round-trip efficiency is 80%, you recover about 560 Wh later. The missing 140 Wh became heat and side reactions. No accounting trick recovers it.

## Calculation exercises

1. A resistor has 24 V across it and carries 3.0 A. Find P by VI, then find R and check P by I²R and V²/R.
2. A heater rated 2200 W at 220 V is connected to 127 V. Assuming resistance stays at its hot value, find its resistance and the power at 127 V.
3. An appliance uses 1.5 kWh per day. How many joules is that per day? At R$0.90/kWh, what is the 30-day cost?
4. Node X connects: 10 V source via 5.0 Ω, and a 5.0 Ω load to ground. Find V_X, both currents, and verify power balance. (This is a source with internal resistance in disguise; compare Topic 3.)
5. Node X connects three branches to ground: 15 V via 3.0 Ω, 9.0 V via 3.0 Ω, and a 6.0 Ω load. Find V_X and each branch current with direction. State which source, if any, is being charged.
6. A motor draws 8.0 A at 24 V and delivers 150 W mechanical. Find electrical input power, efficiency, and heat dissipated.
7. A battery bank must supply a 100 W load for 10 h. Inverter efficiency 85%, battery usable fraction 50% of nameplate energy. What nameplate energy in Wh is required? At 12 V nominal, what Ah rating is that?
8. Two sources, 12 V via 1.0 Ω and 12 V via 3.0 Ω, feed a common node with a 6.0 Ω load to ground. Find V_X and the current from each source. Why does the lower-resistance branch carry more, and what happens if the source voltages differ slightly in a real parallel battery bank?

## Essay prompts

1. Your electricity bill doubles in a month when you bought no new appliance. Using P = VI and E = Pt, list physically distinct explanations and how you would test each with a meter and a notebook.
2. Explain nodal analysis to someone who knows Ohm's law and the junction rule but has never solved a multi-loop circuit. Why is choosing node voltages smarter than guessing every branch current?
3. "Electric heating is 100% efficient, so it cannot be wasteful." Attack this with system boundaries: generation, transmission, and the alternative of a heat pump. Where is the claim true?

## Solutions

1. P = 24 × 3.0 = 72 W. R = 24/3.0 = 8.0 Ω. I²R = 9.0 × 8.0 = 72 W. V²/R = 576/8.0 = 72 W.
2. R = V²/P = 220²/2200 = 22 Ω. At 127 V: P = 127²/22 ≈ 733 W. Ratio (127/220)² ≈ 0.333, and 2200 × 0.333 ≈ 733 W.
3. 1.5 kWh = 1.5 × 3.6 MJ = 5.4 MJ per day. Monthly energy 45 kWh, cost 45 × 0.90 = R$40.50.
4. (V_X − 10)/5 + V_X/5 = 0 gives V_X = 5.0 V. Source branch current into X: (10 − 5)/5 = 1.0 A. Load current 1.0 A. Power: source delivers 10 W; 5 Ω series resistor dissipates 5.0 W; load dissipates 5.0 W. Balance closes. Maximum power transfer, R = r, as in Topic 3.
5. (V_X − 15)/3 + (V_X − 9)/3 + V_X/6 = 0. Multiply 6: 2V_X − 30 + 2V_X − 18 + V_X = 0, 5V_X = 48, V_X = 9.6 V. Currents leaving X: (9.6 − 15)/3 = −1.8 A (1.8 A enters from 15 V source); (9.6 − 9)/3 = 0.20 A leaves into the 9 V source, charging it; load 9.6/6 = 1.6 A. Entering 1.8, leaving 0.20 + 1.6 = 1.8. Balanced.
6. Input P = 24 × 8.0 = 192 W. Efficiency 150/192 ≈ 78%. Heat 42 W.
7. Load energy 100 × 10 = 1000 Wh. Battery must deliver 1000/0.85 ≈ 1176 Wh. Nameplate at 50% usable: about 2353 Wh. At 12 V: 2353/12 ≈ 196 Ah. Round up in practice; ageing and cold eat margin.
8. (V_X − 12)/1 + (V_X − 12)/3 + V_X/6 = 0. Multiply 6: 6V_X − 72 + 2V_X − 24 + V_X = 0, 9V_X = 96, V_X ≈ 10.67 V. Currents into X: (12 − 10.67)/1 = 1.33 A and (12 − 10.67)/3 ≈ 0.44 A. Load: 10.67/6 ≈ 1.78 A; 1.33 + 0.44 = 1.78. Lower branch resistance means less drop for the same current, so that branch supplies more. If real battery voltages differ, the higher one can drive charging current into the lower one even with no load, wasting energy and heating cables; parallel banks need matched batteries and short, equal cables.

## Summary

Power is P = VI, with I²R and V²/R for resistors; energy is power × time, billed in kWh where 1 kWh = 3.6 MJ. Nodal analysis — node voltages plus the junction rule — solves multi-loop circuits, including branches where current reverses and a source is charged. Every solution ends with a power balance that must close. You can now analyse source-battery-load junctions, cost an appliance's energy, and size a battery bank with efficiency and usable-fraction corrections. Forward: Topic 7 adds a capacitor, so currents and voltages change with time (node em-circuits-dc).
