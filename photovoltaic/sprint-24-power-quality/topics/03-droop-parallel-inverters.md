# Topic 3 — Droop Control and Parallel Inverters

One inverter forming a grid is a voltage source with opinions. Two inverters forming the same grid are a negotiation. If both try to hold exactly 220.0 V at exactly 60.00 Hz with no flexibility, tiny measurement differences make them fight: one pushes current into the other, circulating power flows that serve no load, and protection eventually ends the argument. Droop control is the standard peace treaty. Each unit lets its frequency fall slightly as its active output rises, and its voltage fall slightly as its reactive output rises. The shared frequency and the nearly shared voltage then encode how load is divided, with no communication link required.

## The two droop laws

For a grid-forming inverter the conventional laws are

$$ f = f_0 - m_p (P - P_0), \qquad V = V_0 - n_q (Q - Q_0) $$

where m_p is the frequency droop slope (Hz per kW) and n_q the voltage droop slope (V per kvar). The pairing — P with f, Q with V — is not arbitrary: in predominantly inductive networks, active power flow is governed mainly by angle difference (hence frequency in steady state) and reactive flow mainly by voltage magnitude difference, as Topic 1's ΔV ≈ (RP + XQ)/V already hints when X dominates. In resistive low-voltage networks the pairing weakens and can even swap character, which is why low-voltage microgrid controllers sometimes use rotated droop laws. Knowing which regime a network is in is part of specifying the controller.

Typical settings: frequency droop of 0.5–2 percent of nominal across the unit's active range for inverters (tighter than the 4–5 percent of diesel governors, because electronics are fast and precise), and voltage droop of a few percent across the reactive range. A 10 kW inverter with m_p = 0.06 Hz/kW drops 0.6 Hz from no load to full load — 1 percent of 60 Hz. Set f_0 = 60.3 Hz at P_0 = 0 and it delivers full power at 59.7 Hz, bracketing nominal symmetrically.

## Load sharing arithmetic

Parallel units settle at a common frequency, so each unit's output is read off its own droop line at that frequency. Consider unit A, 5 kW rated, m_p = 0.10 Hz/kW, and unit B, 10 kW rated, m_p = 0.05 Hz/kW, both with f_0 = 60.2 Hz at zero output. Slopes inversely proportional to rating is the matched condition. A 9 kW load requires (f_0 − f)(1/0.10 + 1/0.05) = 9, i.e. (f_0 − f) × 30 = 9, so f_0 − f = 0.30 Hz and f = 59.9 Hz. Unit A supplies 0.30/0.10 = 3 kW, unit B supplies 0.30/0.05 = 6 kW: proportional sharing, each at 60 percent of rating. Change B's slope to match A's 0.10 Hz/kW and the same load splits 4.5/4.5 kW, driving the small unit to 90 percent while the large idles at 45 percent — legal, but a thermal and reserve-planning mistake hiding in a settings file.

Setpoint mismatch is equally concrete. If A's f_0 is 0.1 Hz higher than B's, A takes extra load ΔP = 0.1/(m_A + m_B) in the two-unit case; with the slopes above, 0.1/0.15 ≈ 0.67 kW shifts from B to A at any total load. Frequency setpoints are load-sharing setpoints, whether the operator intends it or not.

## Reactive sharing and circulating current

Voltage droop shares reactive power less cleanly, because voltage is not uniform across a network: cable impedance between units means each sees a different local voltage, so Q sharing has inherent error unless n_q is large or compensation is added. The extreme case shows why droop exists. Two stiff voltage sources differing by just 2 V, connected through a total loop impedance of 0.20 Ω, exchange a circulating current of 2/0.20 = 10 A — at 220 V, about 2.2 kVA of pointless throughput, heating cables and consuming rating. Voltage droop softens each source: with n_q = 2.2 V/kvar (5 percent of 220 V over 5 kvar), a unit supplying 2.5 kvar sits 5.5 V below its no-load setpoint, and setpoint differences produce bounded, predictable Q offsets instead of fights.

Virtual impedance is the refined version: the controller subtracts a term proportional to output current from its voltage reference, emulating a series inductor (or resistor) that does not physically exist. It makes parallel units share more equally, damps resonances, and can make a resistive feeder look inductive to the control laws so that conventional P–f / Q–V droop behaves. The cost is voltage drop that must be budgeted: a virtual reactance of 0.5 Ω at 20 A is a 10 V internal drop the reference must accommodate.

## Grid-forming, grid-following, and transitions

A grid-following inverter is a controlled current source that needs an existing voltage waveform to synchronise to, via a phase-locked loop. A grid-forming inverter is a controlled voltage source that establishes magnitude and frequency, with droop or related laws deciding its output. Every island needs at least one forming source with enough headroom for the largest expected step; following units then add energy. Hybrid inverters switch roles: following while the utility grid is present, forming a backup island when it fails, a transition that must detect the outage, disconnect, and establish voltage fast enough that loads ride through or restart gracefully. Black start — energising a dead mini-grid from batteries alone, then synchronising diesel and PV — is forming control exercised in sequence, and it is tested, not assumed.

Stability limits remain. Droop gains too aggressive, filters too slow, or too many fast units on a weak network can oscillate: power swings between units at a few hertz, visible as flicker. The cure is tuning with the network impedance known, which is why droop settings are engineering data recorded in the design dossier, not factory defaults nobody wrote down.

> **Misconception:** Parallel inverters need a fast communication network to share load. Droop sharing needs no communication at all: frequency is a global signal every unit can measure locally. Communication improves accuracy and enables economic dispatch, but a design that collapses when a radio link drops has confused optimisation with stabilisation.

## Worked examples

**Example 1 — Matched sharing.** Units of 8 kW and 24 kW use 1 percent frequency droop (0.6 Hz over full range). Slopes: 0.6/8 = 0.075 Hz/kW and 0.6/24 = 0.025 Hz/kW. A 20 kW load: (f_0 − f)(1/0.075 + 1/0.025) = (f_0 − f)(13.3 + 40) = 20, so f_0 − f = 0.375 Hz. Outputs: 0.375/0.075 = 5 kW and 0.375/0.025 = 15 kW, each 62.5 percent loaded.

**Example 2 — Setpoint error.** Two identical 10 kW units, m_p = 0.06 Hz/kW each, but f_0 differs by 0.12 Hz. The load shift is ΔP = 0.12/(0.06 + 0.06) = 1.0 kW from the lower-setpoint unit to the higher, at any total load. At a 4 kW total load the split is 3 kW / 1 kW instead of 2/2.

**Example 3 — Circulating current.** Two forming inverters set to 221 V and 219 V connect through 0.10 Ω total loop impedance with no droop. Circulating current ≈ 2/0.10 = 20 A. If each unit is rated 25 A, 80 percent of rating is consumed serving no load. Adding voltage droop n_q = 2 V/kvar to each bounds the exchange: the 2 V mismatch now drives Q until droop drops absorb it, roughly ΔQ ≈ 2/(2 + 2) = 0.5 kvar circulating instead.

## Exercises

1. A 15 kW grid-forming inverter uses frequency droop of 1.5 percent over its range. Find m_p in Hz/kW. If f_0 = 60.45 Hz at zero output, at what frequency does it deliver 10 kW?
2. Units A (6 kW, m_p = 0.08 Hz/kW) and B (12 kW, m_p = 0.04 Hz/kW) share a load at common f_0 = 60.3 Hz. The load is 13.5 kW. Find the operating frequency and each output; check loading percentages.
3. Repeat Exercise 2 with B's slope mistakenly set to 0.08 Hz/kW. Find the split and each loading percentage.
4. Two forming units differ in voltage setpoint by 3 V across a 0.15 Ω loop. Find the circulating current with no droop. Each is rated 30 A; what fraction of rating is wasted?
5. A unit uses voltage droop n_q = 3 V/kvar with V_0 = 224 V at Q = 0. It supplies Q = 2 kvar inductive load support. Find its terminal voltage reference. A second unit with V_0 = 220 V and the same n_q supplies how much Q at that voltage?
6. Virtual impedance of 0.4 Ω (resistive) is programmed in a 220 V inverter delivering 18 A. Find the internal voltage drop magnitude and the extra reference headroom needed as a percentage of 220 V.

## Solutions

1. Full-range droop = 0.015 × 60 = 0.9 Hz over 15 kW, so m_p = 0.06 Hz/kW. At 10 kW, f = 60.45 − 0.06 × 10 = 59.85 Hz.
2. Combined sensitivity = 1/0.08 + 1/0.04 = 12.5 + 25 = 37.5 kW/Hz. f_0 − f = 13.5/37.5 = 0.36 Hz, f = 59.94 Hz. A: 0.36/0.08 = 4.5 kW (75 percent). B: 0.36/0.04 = 9 kW (75 percent). Matched.
3. Sensitivity = 12.5 + 12.5 = 25 kW/Hz; f_0 − f = 13.5/25 = 0.54 Hz. Each supplies 0.54/0.08 = 6.75 kW. A is at 112 percent — overloaded — while B is at 56 percent. A settings error, not a hardware fault.
4. I_circ = 3/0.15 = 20 A, which is 67 percent of the 30 A rating wasted as circulating current.
5. V = 224 − 3 × 2 = 218 V. Second unit: 218 = 220 − 3Q gives Q = 0.67 kvar. The higher setpoint carries three times the reactive load.
6. Drop = 0.4 × 18 = 7.2 V, about 3.3 percent of 220 V, which the voltage reference and modulation headroom must absorb.

## Essay prompts

1. Explain why P pairs with frequency and Q with voltage in inductive networks, what changes in resistive low-voltage networks, and how virtual impedance or rotated droop laws respond. Use the ΔV ≈ (RP + XQ)/V relation in your argument.
2. A mini-grid has three battery inverters from two manufacturers. Design the droop settings policy — slopes, setpoints, tolerances, documentation, and commissioning tests — so that sharing is proportional and a replacement unit cannot silently unbalance the system.
