# Practical Project — PV-011 Small Transformer Bench at Low Voltage

Optional, for interest only: not an assignment, not evaluated or graded, does not unlock the next sprint, and is not fed back unless discussed.

## Goal

Measure turns ratio, magnetising behaviour, and voltage regulation of a small transformer using only a low-voltage alternating supply, and compare the results with Topics 1 and 2. The primary is never connected to mains electricity in this project.

## Physics used

Turns ratio V_1/V_2 = N_1/N_2 at no load; current ratio inverse to turns ratio; regulation from winding resistance and leakage reactance; iron loss present at no load, copper loss scaling with load current squared; flux density proportional to V/f, so a low-voltage test at rated frequency is magnetically gentle and safe.

## Materials

A small dual-winding transformer intended for low-voltage use (for example a 12 V–12 V or 24 V–12 V unit, a few VA to a few tens of VA); a low-voltage AC source such as a plug-in AC adapter outputting 9–12 V AC (adapter plugged in by its manufacturer design, only its low-voltage output handled) or a function generator with suitable output; multimeter with AC voltage and current ranges; resistive loads (power resistors 10 Ω–220 Ω, rated at least twice the expected dissipation, or a small 12 V lamp); connecting leads with insulated clips; notebook or spreadsheet. No mains wiring, no opened adapters, no distribution equipment.

## Estimated cost and time

R$40–R$120 if parts must be bought (transformer, resistors, leads); near zero if a suitable transformer and meter already exist. Time: 1–2 hours including recording and plotting.

## Safety limits

LOW-VOLTAGE ONLY. The transformer primary in this project is fed at most 24 V AC from an isolated low-voltage source. Never connect any winding to mains (127/220 V) electricity, never open a plug-in adapter, and never work on fixed installations; such work belongs to qualified professionals under NR-10. Battery or isolated low-voltage adapter output only. Keep secondary current within the transformer's VA rating divided by secondary voltage; keep resistor dissipation below half its rating; if anything becomes hot to the touch, smells, or buzzes loudly, disconnect the low-voltage source and investigate. No roof work, no live mains, no exceptions.

## Procedure

1. With everything disconnected, measure and record winding resistances with the multimeter. Estimate which winding has more turns from resistance and wire thickness, then verify by voltage ratio.
2. Connect the low-voltage AC source (for example 12 V AC) to one winding. Measure source voltage V_1 and open-circuit voltage V_2 of the other winding. Compute the ratio V_1/V_2. Reverse the connection (feed the other winding at the same low voltage) and confirm the inverse ratio, staying within voltage ratings of both windings.
3. Load the secondary with resistors in steps (for example 220 Ω, 100 Ω, 47 Ω, 22 Ω at about 12 V, checking dissipation P = V²/R against resistor rating first). At each step record V_1, V_2, and secondary current I_2 (measured or V_2/R). Compute regulation relative to no-load V_2 and output power.
4. Estimate primary current at the heaviest load and compare with I_2 divided by turns ratio; the excess is magnetising current plus loss supply.
5. Plot V_2 against I_2. The slope approximates the magnitude of equivalent series impedance referred to the secondary; compare with winding resistances measured in step 1 referred through the square of the turns ratio.
6. Optional, if the meter measures AC current at low values: measure no-load primary current and compute no-load apparent power V_1·I_0; discuss why real iron loss is smaller than this apparent power (power factor at no load is low).

## Observe and record

Winding resistances; no-load voltages both directions; loaded V_2 and I_2 table; regulation percentage at each load; estimated equivalent impedance; any heating, buzz, or waveform suspicion; meter resolution limits.

## Expected results

Voltage ratio constant within a few percent between directions (inverse). V_2 falls a few percent to perhaps 10–15 percent from no load to rated load for a small transformer (small units have higher percentage impedance than distribution units). Primary current exceeds the ideal reflected value, especially at light load, because magnetising current is a larger fraction in small cores. Resistors warm noticeably at watt-level dissipation; the transformer should stay near ambient at these loads.

## Troubleshooting

No secondary voltage: check source is AC, not DC — a DC adapter output will produce no sustained secondary voltage and may heat the winding; disconnect immediately if so. Ratio far from expectation: windings misidentified or centre-tapped winding used partially. Excess voltage drop: load current beyond rating, thin leads, or poor clip contact adding series resistance — itself a lesson in connection resistance. Meter reads unstably at low AC current: use voltage across a known resistor instead.

## Harder variation

Repeat the load sweep at a reduced source voltage (for example 6 V AC) and confirm ratio and percentage regulation are broadly unchanged while absolute losses fall; then estimate efficiency at one load point from measured input and output real power if a suitable low-voltage wattmeter is available. Keep every limit above unchanged.
