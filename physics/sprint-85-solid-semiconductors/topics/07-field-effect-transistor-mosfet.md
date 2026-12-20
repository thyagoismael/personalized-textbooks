# Topic 7 — The Field-Effect Transistor and CMOS

The **field-effect transistor** (FET) controls current with an electric field through an insulating layer, drawing essentially no steady gate current. Its dominant form, the **MOSFET**, is the most manufactured object in history: modern chips contain tens of billions, cumulative production is estimated in the sextillions. Conceived in the 1920s and made practical in 1960, it underlies digital logic, memory, and increasingly power conversion.

## Structure and the inversion channel

Consider an n-channel MOSFET: a p-type silicon body contains two n-type regions, **source** and **drain**, separated by a channel region covered by a thin insulating oxide (traditionally SiO_2, now often a high-permittivity dielectric over a thin SiO_2 interface) and a **gate** electrode above it. Source and body are usually tied together. With no gate voltage, source and drain are isolated by back-to-back junctions; no current flows. Apply a positive gate voltage: the field attracts electrons to the surface under the gate, first depleting holes, then **inverting** the surface — creating a thin n-type **inversion layer** connecting source to drain. The gate voltage at which strong inversion begins is the **threshold voltage** V_T (not to confuse with thermal voltage; context distinguishes them, and here V_{th} will denote threshold). Above threshold, the inversion layer is a conducting channel whose charge, hence conductance, the gate controls capacitively. The gate draws no DC current because the oxide insulates it; control is by field alone, which is why MOS logic consumes almost no static power.

Threshold voltage is set by body doping, oxide thickness, gate work function, and interface charge: about 0.3–0.5 V for core logic on a roughly 1 V supply, 1–3 V for power MOSFETs. Below threshold, **subthreshold current** still flows, falling ideally a decade per 60 mV at room temperature. That thermal wall blocks lower supplies: six decades of on/off ratio need at least about 360 mV of gate swing.

## Current–voltage characteristics

For small drain voltage V_{DS}, the channel acts as a resistor whose conductance grows with gate overdrive V_{GS} − V_{th}. As V_{DS} increases, the channel charge near the drain decreases (the local gate-to-channel voltage falls), and at V_{DS} = V_{GS} − V_{th} the channel **pinches off** at the drain end. Beyond that, current saturates, nearly independent of V_{DS}. The standard square-law model, adequate for long-channel devices and intuition, is

$$ I_D = (1/2) μ C_{ox} (W/L) (V_{GS} − V_{th})²   (saturation) $$

$$ I_D = μ C_{ox} (W/L) [(V_{GS} − V_{th}) V_{DS} − V_{DS}²/2]   (linear region) $$

where W and L are channel width and length, μ is carrier mobility in the channel (lower than bulk, roughly 300–500 cm²/(V·s) for electrons), and C_{ox} = ε_{ox}/t_{ox} is gate capacitance per unit area. For t_{ox} = 2 nm of SiO_2 (ε_{ox} = 3.9 ε_0), C_{ox} ≈ 1.7 × 10^{-6} F/cm². Designers choose W/L to set current: width is free, length is set by the process node. Transconductance in saturation is g_m = μ C_{ox} (W/L)(V_{GS} − V_{th}) = 2I_D/(V_{GS} − V_{th}); unlike the BJT's g_m = I_C/V_T, it depends on overdrive, and at the same current a MOSFET generally has lower g_m than a BJT unless operated at small overdrive, near subthreshold where it approaches the bipolar limit.

Short-channel devices depart from the square law: velocity saturation makes I_D roughly linear in overdrive, threshold shifts with drain voltage (drain-induced barrier lowering), and output resistance falls. The qualitative picture — gate-controlled channel, linear then saturating output curves, exponential subthreshold tail — survives, and is what circuit intuition needs. A p-channel MOSFET mirrors everything: n-type body, hole channel, negative voltages. Hole mobility is lower, so p-channel devices are made wider for equal current.

## CMOS logic and power

**CMOS** (complementary MOS) logic pairs n- and p-channel transistors so that in either logic state, one network is off and no steady current flows from supply to ground. An inverter is one p-channel device pulling the output up and one n-channel pulling it down; gates such as NAND and NOR stack and parallel devices accordingly. Power is consumed mainly when outputs switch, charging load capacitance C_L through the supply voltage V_{DD}: energy per transition is of order C_L V_{DD}², and dynamic power is

$$ P = α C V_{DD}² f $$

where f is clock frequency and α the fraction of capacitance switching per cycle. The V_{DD}² factor drove supply voltages from 5 V down to about 0.7–1.0 V in modern logic: halving voltage quarters dynamic power. The price is speed and noise margin, and leakage: subthreshold and gate-tunnelling currents in billions of nominally off transistors now rival dynamic power in many chips, which is why idle blocks are power-gated and why high-permittivity gate dielectrics replaced pure SiO_2 (physically thicker for the same capacitance, so far less tunnelling).

Dennard scaling — shrinking dimensions and oxide together — once made each generation faster, denser, and no hotter per unit area. It ended around the mid-2000s when voltages stopped falling, because threshold could not follow without leakage exploding. Gains since come from architecture, multiple cores, FinFET and gate-all-around geometries, and materials. Node names such as "3 nm" are generation labels, not measured features; gate pitches are tens of nanometres.

Power MOSFETs are the same device optimized differently: vertical structures with many parallel cells, thick drift regions to block hundreds or thousands of volts, on-resistance in milliohms, and gate charge as the key switching figure. Silicon carbide MOSFETs now serve high-voltage conversion where silicon's losses would be excessive, thanks to a critical field about ten times silicon's, allowing thinner drift regions and far lower resistance at the same voltage rating.

> **Misconception:** A MOSFET gate needs no power because it draws no current. It draws no steady current, but every switching event charges and discharges gate capacitance, and at gigahertz rates across billions of gates that charging is the dominant power cost — hence P = αCV²f. A second error is picturing the channel as a bulk region of opposite doping. The inversion layer is a surface sheet, a few nanometres thick, induced by the gate field and vanishing when the field is removed; the body underneath remains p-type throughout.

## Worked examples

**Example 1 — Saturation current and transconductance.** An n-channel device has μ_n = 400 cm²/(V·s), C_{ox} = 1.7 × 10^{-6} F/cm², W/L = 10, V_{th} = 0.4 V, V_{GS} = 0.9 V. Overdrive is 0.5 V. I_D = (1/2)(400)(1.7 × 10^{-6})(10)(0.5)² = (1/2)(400)(1.7 × 10^{-6})(10)(0.25) = 8.5 × 10^{-4} A, about 0.85 mA. Transconductance g_m = 2I_D/overdrive = 2 × 0.85 mA/0.5 V = 3.4 mS. A BJT at the same current would have g_m = 0.85 mA/25.85 mV ≈ 33 mS, roughly ten times larger — the analogue designer's reason for still valuing bipolars.

**Example 2 — CMOS dynamic power.** A chip block has total switched capacitance, after activity factor, αC = 1 nF, runs at V_{DD} = 1.0 V and f = 3 GHz. P = αC V² f = 10^{-9} × 1 × 3 × 10^{9} = 3 W. Dropping V_{DD} to 0.8 V (with frequency reduced accordingly, say to 2.4 GHz) gives P = 10^{-9} × 0.64 × 2.4 × 10^{9} ≈ 1.5 W — half the power for 20 percent less speed. This trade, repeated across a chip, is why modern processors offer many voltage–frequency operating points and spend most time in low ones.

**Example 3 — Subthreshold leakage.** A transistor has threshold 0.35 V, subthreshold slope 70 mV/decade (worse than the 60 mV ideal), and current at threshold of 1 μA per micrometre of width. At V_{GS} = 0, it is 0.35 V below threshold, i.e. 5 decades down: leakage ≈ 10^{-5} μA/μm = 10 pA/μm. With total transistor width on a chip of order 10^{7} μm (billions of devices), aggregate leakage is of order 0.1 A, or 0.1 W at 1 V — significant, and exponentially worse if threshold is lowered by 70 mV, which multiplies leakage tenfold. That arithmetic is the leakage wall in miniature.

## Exercises

1. A MOSFET has μC_{ox} = 200 μA/V², W/L = 20, V_{th} = 0.5 V. Find I_D in saturation at V_{GS} = 1.0 V and at V_{GS} = 1.5 V. Find g_m in each case.
2. The same device has V_{GS} = 1.0 V. Find I_D at V_{DS} = 0.1 V (linear region) and the channel resistance there.
3. Gate oxide thickness halves while everything else stays fixed. How do C_{ox}, saturation current at fixed voltages, and gate tunnelling tendency change? Why did the industry switch to high-permittivity dielectrics instead?
4. A CMOS gate drives C_L = 20 fF at V_{DD} = 0.9 V, switching at 2 GHz with activity 0.2. Find its dynamic power. How many such gates dissipate 1 W?
5. Subthreshold slope is 65 mV/decade. How much gate-voltage reduction cuts leakage by a factor of 1000? If threshold is 0.4 V, what on/off ratio does a 0.9 V supply imply, roughly, from subthreshold physics alone?
6. A power MOSFET has on-resistance 10 mΩ and carries 30 A. Find conduction loss. Its gate charge is 100 nC, driven at 10 V, switching at 100 kHz; estimate gate-drive power.

### Solutions

1. I_D = (1/2)(200 × 10^{-6})(20)(V_{GS} − 0.5)². At V_{GS} = 1.0 V, overdrive 0.5 V: I_D = (1/2)(4 × 10^{-3})(0.25) = 0.5 mA. At 1.5 V, overdrive 1.0 V: I_D = 2.0 mA. g_m = 2I_D/overdrive: 2.0 mS and 4.0 mS respectively. Current quadruples when overdrive doubles — square law.
2. I_D = μC_{ox}(W/L)[(0.5)(0.1) − 0.005] = (4 × 10^{-3})(0.045) = 0.18 mA. Resistance ≈ V_{DS}/I_D = 0.1/1.8 × 10^{-4} ≈ 560 Ω. In the linear region the MOSFET is a gate-controlled resistor, the basis of analogue switches and variable-gain stages.
3. C_{ox} doubles, so I_D at fixed voltages doubles (square-law model) and g_m doubles. But tunnelling through oxide grows exponentially as it thins; below about 1.2 nm SiO_2 leaks unacceptably. High-permittivity materials (ε_r ≈ 20–25 for hafnium oxide versus 3.9 for SiO_2) give the same C_{ox} with a physically thicker film, suppressing tunnelling by orders of magnitude.
4. P = αCV²f = 0.2 × 20 × 10^{-15} × 0.81 × 2 × 10^{9} = 6.5 × 10^{-6} W, about 6.5 μW per gate. One watt supports roughly 1.5 × 10^{5} such gates switching this way; real chips have billions of transistors but far lower average activity, plus clock gating.
5. Three decades need 3 × 65 = 195 mV. A 0.9 V swing with threshold 0.4 V leaves 0.4 V of subthreshold range below threshold before the gate reaches zero — about 6 decades, an on/off ratio of order 10^{6} from this mechanism alone. Lower supplies compress this ratio, which is why leakage and speed trade so sharply.
6. Conduction loss = I²R = 900 × 0.010 = 9 W. Gate-drive power ≈ Q_g V f = 100 × 10^{-9} × 10 × 10^{5} = 0.1 W. Conduction dominates here; at higher frequency or lighter load, gate charge and switching losses take over, guiding device selection.

## Essay prompts

1. The MOSFET won digital electronics despite lower transconductance per current than the BJT. Explain from gate insulation, CMOS static power, scalability, and the P = αCV²f relation, and identify where the BJT's advantages still matter.
2. Dennard scaling ended, yet transistor counts kept rising. Explain what broke (threshold, leakage, the 60 mV/decade wall), and how FinFETs, high-permittivity dielectrics, and architecture responded. What would a post-CMOS switch need to beat?
