# 8. Transformers and AC power distribution

On a pole near any Brazilian street there is a gray can: a distribution transformer, taking perhaps 13.8 kV from the feeder and delivering 220/127 V to houses. That can is why AC won. Voltage can be raised for transmission, where high voltage means low current and low losses, then lowered for safe use — with a passive device, no moving parts, efficiency above 95%. This topic derives the turns ratio, current ratio, and the transmission arithmetic that justifies the entire grid architecture.

## 8.1 How a transformer works

A **transformer** is two coils wound on a common iron core. The **primary** winding (N_p turns) connects to the source; the **secondary** winding (N_s turns) connects to the load. AC current in the primary creates alternating magnetic flux in the core. The same flux links every turn of both windings. By Faraday's law, voltage induced per turn is the same for both windings, so total voltage scales with turns:

$$ V_s/V_p = N_s/N_p $$

This is the **turns ratio** relation. Step-down: N_s < N_p, V_s < V_p. Step-up: the reverse. It works only with changing flux, hence only with AC (or pulsed DC in switch-mode supplies, which chop DC into high-frequency AC, transform, and rectify back — the phone charger in your pocket is a transformer operating near 100 kHz, which is why it is small: higher frequency needs less iron).

Worked example. Primary 220 V, N_p = 1000 turns, want 24 V secondary: N_s = 1000 × 24/220 ≈ 109 turns. A 220 V to 12 V transformer has ratio 220/12 ≈ 18.3; a 13.8 kV to 220 V distribution transformer has ratio 13800/220 ≈ 62.7.

## 8.2 Current ratio and power conservation

An ideal transformer conserves power: V_p I_p = V_s I_s (real power in equals real power out; efficiency corrections below). Therefore current ratio is inverse to voltage ratio:

$$ I_s/I_p = N_p/N_s = V_p/V_s $$

Step voltage down by 18.3 and available current steps up by 18.3. There is no free power; there is a trade of voltage for current, like gears trading speed for torque.

Worked example. 220 V to 12 V transformer supplying a 12 V load drawing 2 A: load power 24 W. Ideal primary current I_p = 24/220 ≈ 0.109 A. Check via ratio: I_p = I_s × 12/220 = 2 × 0.0545 ≈ 0.109 A. Consistent. A fuse on the primary side is sized near 0.109 A (with margin for inrush), not 2 A; sizing by secondary current on the primary side leaves the transformer unprotected.

Real transformers have losses: copper losses (I²R in windings) and iron losses (hysteresis and eddy currents in the core, present whenever energized, even at no load). **Efficiency** η = P_out/P_in is typically 95–99% for distribution units, lower for small cheap ones. At η = 95%, delivering 950 W requires 1,000 W in; 50 W heats the transformer. Ratings are in VA (Topic 6): a 5 kVA transformer at power factor 0.8 delivers 4 kW real. **Magnetizing current**: even unloaded, the primary draws a small lagging current to establish core flux — one reason unloaded transformers worsen power factor and are disconnected when idle in industrial plants.

Saturation is the hard limit: core flux is set by applied voltage and frequency (V ∝ f × flux). Apply 220 V to a primary designed for 127 V, or run a 60 Hz transformer at much lower frequency at full voltage, and the core saturates each half-cycle: inductance collapses, current spikes destructively. Voltage rating and frequency rating are a pair.

## 8.3 Why transmission uses high voltage

Line loss is I²R_line. For fixed transmitted power P = VI (take power factor 1 for clarity), current is I = P/V, so loss = P²R_line/V². Double the voltage, quarter the loss. Raise voltage tenfold, loss falls a hundredfold. This inverse-square is the economic foundation of the grid.

Worked example. Transmit 100 kW over a line with total resistance 10 Ω. At 220 V: I = 100000/220 ≈ 455 A; loss = 455² × 10 ≈ 2.07 × 10⁶ W — twenty times the power being sent. Absurd; the line would be a heater, not a conductor. At 13.8 kV: I = 100000/13800 ≈ 7.25 A; loss = 7.25² × 10 ≈ 525 W, about 0.5% of transmitted power. Same wire, same power, factor 62.7 in voltage, factor about 3,900 in loss. Real systems go further: 69 kV, 230 kV, 500 kV and above for bulk transmission (Itaipu's output travels at hundreds of kilovolts), stepping down in stages: transmission, subtransmission, 13.8 kV distribution, then the pole transformer to 220/127 V.

Costs of high voltage are real: insulation, clearances, corona loss, expensive switchgear, danger. The chosen voltage at each stage balances I²R loss against insulation cost. That optimization, done honestly with numbers, is power engineering.

Three-phase distribution, which you will meet in later nodes, extends this: three voltages 120° apart deliver constant total power with less conductor material, and give 220 V phase-to-phase with 127 V phase-to-neutral (220/√3 ≈ 127) — exactly the pair of voltages in Brazilian homes. The 127/220 pair is not arbitrary; it is √3 geometry.

> **Misconception:** "A transformer creates power, or a step-up transformer lets a small source drive a big load." No. Power out never exceeds power in; step-up trades current for voltage. A 12 V, 1 A source (12 W) stepped up to 220 V can supply at most about 0.055 A at 220 V ideally, less in practice. Inverters and transformers obey conservation of energy without exception; claims otherwise are fraud, however they are dressed.

Isolation is a second, quieter function. Primary and secondary are coupled magnetically, not electrically, so a properly built transformer breaks the direct conductive path to the mains. Bench isolation transformers, medical equipment supplies, and many control circuits rely on this for safety. Isolation is not magic: insulation can fail, capacitance between windings passes some high-frequency noise, and the secondary can still deliver lethal current between its own terminals. It removes one specific hazard — reference to earth through the mains — and must be treated as exactly that, no more.

## Summary

V_s/V_p = N_s/N_p; I_s/I_p = N_p/N_s; ideal power conserved, real efficiency 95–99% for distribution units, ratings in VA. Transmission loss scales as 1/V², which is why grids step voltage up for distance and down for use. 127 V and 220 V are related by √3 from three-phase geometry.

**What you can now do:** compute turns, voltage, and current ratios; size primary fusing from secondary load; quantify transmission loss versus voltage; explain the staged voltage levels from power plant to outlet and why each exists.

**Used later in:** three-phase power, motors, power electronics (switch-mode supplies, inverters), and any node on energy systems or electrical installations.

## Calculation exercises

1. Transformer: N_p = 1000, primary 220 V, secondary 24 V. Find N_s and the turns ratio N_p/N_s.
2. 220 V to 12 V transformer, load 12 V, 2 A. Find load power and ideal primary current.
3. Distribution transformer 13.8 kV to 220 V. Find turns ratio. If secondary delivers 100 A at 220 V (single-phase equivalent), find ideal primary current.
4. Transmit 100 kW over 10 Ω line resistance at 220 V and at 13.8 kV. Find current and loss in each case.
5. Secondary: N_s = 90 turns, 9 V; primary 127 V. Find N_p.
6. Transformer efficiency 95%, output 950 W. Find input power and loss. If input is 220 V at power factor near 1, find primary current.
7. 220 V to 110 V transformer, load 110 W resistive. Find secondary and primary currents (ideal).
8. Voltage is raised by factor 10 for transmission, same power and line. By what factor do current and line loss change?

## Solutions

1. N_s = 1000 × 24/220 ≈ **109 turns**. Ratio N_p/N_s = 220/24 ≈ **9.17**.
2. P = 12 × 2 = **24 W**. I_p = 24/220 ≈ **0.109 A**.
3. Ratio 13800/220 ≈ **62.7**. Secondary power 220 × 100 = 22 kW. I_p = 22000/13800 ≈ **1.59 A**. High voltage, small current, as designed.
4. At 220 V: I ≈ **455 A**, loss ≈ **2.07 MW** (impossible). At 13.8 kV: I ≈ **7.25 A**, loss ≈ **525 W**. Voltage up 62.7×, loss down about 3,900×.
5. N_p = N_s × V_p/V_s = 90 × 127/9 = **1,270 turns**.
6. P_in = 950/0.95 = **1,000 W**; loss **50 W**. I_p ≈ 1000/220 ≈ **4.55 A**.
7. I_s = 110/110 = **1.0 A**. I_p = 110/220 = **0.50 A**. Voltage halved, current doubled, power same.
8. Current falls by factor **10**; loss I²R falls by factor **100**. The inverse-square law in one line.

## Essay prompts

1. Explain to a shopkeeper why the pole transformer exists and why electricity is not simply sent to houses at 220 V from the power plant. Use the loss numbers from this topic in words.
2. A device claims to step 12 V up to 220 V and power a 2,000 W shower from a car battery for hours. Refute or qualify the claim with power and energy arithmetic. What battery current would be required, and for how long could a typical 60 Ah battery sustain it?
3. Why are phone chargers small and light compared with old transformer-based chargers of the same power? Answer using frequency, core size, and the turns-ratio relation.
