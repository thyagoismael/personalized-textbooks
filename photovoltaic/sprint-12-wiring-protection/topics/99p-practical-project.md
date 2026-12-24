# Practical Project — PV-012 Cable Voltage-Drop Measurement on a Battery Circuit

Optional, for interest only: not an assignment, not evaluated or graded, does not unlock the next sprint, and is not fed back unless discussed.

## Goal

Measure voltage drop and infer resistance of low-voltage cables and connections under controlled battery load, verifying ΔV = I·R_loop and P_loss = I²R_loop, and observing how conductor length, cross-section, and a deliberately poor (but safe, low-voltage) connection affect drop and heating.

## Physics used

Loop resistance R_loop = 2ρL/A for a two-conductor run; voltage drop ΔV = I·R_loop; loss P = I²R_loop; contact resistance adds localised drop and heating P = I²R_c. Copper resistivity about 0.0175 Ω·mm²/m at 20 °C.

## Materials

A 12 V battery (small sealed lead-acid or vehicle-type battery handled per its safety instructions) or 12 V battery pack; resistive load drawing 2–6 A at 12 V (for example a 12 V lamp of 35–60 W in a suitable holder, or power resistors rated well above dissipation); two cable sets of known length and cross-section (for example 2 m and 6 m of 1.5 mm², and if available 2.5 mm² or 4 mm²); an inline fuse holder with a fuse rated modestly above load current (for example 10 A) fitted close to the battery; multimeter; insulated clips or proper terminals; notebook. No mains electricity, no inverter, no fixed installation wiring.

## Estimated cost and time

R$30–R$100 if cable, fuse holder, and load must be bought; less if a battery and lamp already exist. Time: about 1 hour.

## Safety limits

BATTERY / LOW-VOLTAGE ONLY, at most 12–24 V DC. A battery can deliver very large short-circuit current: the inline fuse near the battery terminal is mandatory, terminals must never be shorted, and tools or jewellery must not bridge terminals. Keep load current at or below 6 A and cable dissipation modest; if any cable, clip, or connection becomes hot, disconnect and investigate. No live mains, no roof work, no opening of batteries, no charging during measurement. Lead-acid batteries: keep upright, ventilated, away from sparks, and follow manufacturer instructions; wash hands after handling terminals. This project does not qualify anyone for installation work, which belongs to qualified professionals under NR-10.

## Procedure

1. Record cable lengths (one-way) and cross-sections. Predict R_loop = 2 × 0.0175 × L/A for each set and predicted drop at the expected load current.
2. Connect battery positive through the inline fuse, then cable set, then load, then return cable to battery negative. Measure battery terminal voltage under load, load voltage, and current (meter in series, or clamp meter if available). Voltage drop in cables plus connections is the difference between terminal and load voltages.
3. Compute measured loop resistance R_meas = ΔV/I and compare with prediction. Attribute excess to contact resistance at clips and terminals.
4. Repeat with the longer cable set, and with the larger cross-section if available, keeping the same load. Confirm drop scales with length and inversely with area.
5. With the short cable set, introduce one extra clip connection in series and re-measure; compute its added resistance from the extra drop. Note any perceptible warming of that clip after a minute at load, checking cautiously without gripping a possibly hot part.
6. Compute loss power for each configuration and express drop as a percentage of 12 V; then compute what the same absolute drop would be as a percentage of 48 V and 400 V, connecting the result to system-voltage choice.

## Observe and record

Predicted versus measured resistance for each cable set; current, terminal voltage, load voltage; added resistance of the extra connection; any heating; meter resolution and lead-resistance effects.

## Expected results

Example: 6 m one-way of 1.5 mm² has R_loop ≈ 2 × 0.0175 × 6/1.5 = 0.14 Ω; at 4 A, drop ≈ 0.56 V (about 4.7 percent of 12 V) and loss ≈ 2.2 W. The 2 m set drops about a third as much. Measured resistance typically exceeds prediction by milliohms to tens of milliohms from clips and terminals. The extra clip adds measurable drop; a poor clip can dominate a short cable's resistance, demonstrating why connections are components.

## Troubleshooting

No current: check fuse, polarity of lamp (usually polarity-insensitive) or resistor, clip contact, battery charge. Drop far above prediction: thin or long meter leads included in measurement points, corroded clips, cable cross-section smaller than labelled (some cheap cable is undersized or copper-clad aluminium — itself a finding worth recording). Current drifting: lamp filament resistance changes with temperature, or battery voltage sagging under load; record simultaneous values. Fuse blows: load current above fuse rating or a short; find the cause before replacing, and never fit a larger fuse to stop blowing.

## Harder variation

Measure drop at two different load currents and confirm linearity (ΔV proportional to I), then estimate conductor temperature rise from resistance increase using 0.393 percent per kelvin if resolution permits. Alternatively, compare a properly crimped terminal against a twisted-wire joint at the same low-voltage current and quantify the resistance difference. Keep every safety limit above unchanged.
