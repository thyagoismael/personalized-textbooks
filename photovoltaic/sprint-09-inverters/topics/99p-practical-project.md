# Practical Project — PV-009 Inverters and Power Electronics

Optional, for interest only: not an assignment, not evaluated or graded, does not unlock the next sprint, and is not fed back unless discussed.

## Goal

Measure a small battery inverter's efficiency, idle consumption, and output behaviour under resistive loads, entirely at battery scale, and compare results with Topics 3 and 6. A spreadsheet simulation of SPWM is the alternative if no inverter is available.

## Physics used

Efficiency η = P_{out}/P_{in}; DC input power V × I; AC resistive load power V_{rms} × I_{rms}; modulation and filtering produce sine output whose RMS value the meter reports; idle draw is fixed loss.

## Materials

Small pure-sine or modified-sine inverter, 12 V input, 300–1000 W class; 12 V battery with fuse rated for inverter input; multimeter(s) able to measure DC current (clamp meter preferred) and AC voltage; resistive loads such as incandescent or halogen lamps totalling roughly 25, 60, 150, and 300 W within inverter rating; notebook. Simulation alternative: spreadsheet only.

## Estimated cost and time

About R$ 300–700 if inverter and battery must be bought; near zero if available. Simulation free. Time 1.5–2.5 hours.

## Safety limits

LOW-VOLTAGE/BATTERY ONLY on the input side; the inverter output is mains-voltage AC and must be treated as such: use only intact, factory-made loads with plugs, no exposed conductors, no household wiring, no connection to building circuits or grid, dry hands and surface, and keep loads away from flammables because lamps get hot. Fuse the battery lead. Never open the inverter. Stop if cables, battery, or inverter heat abnormally, smell, or alarm. Recharge the battery afterwards. Installation and grid connection belong with qualified professionals under NR-10.

## Procedure

1. Record inverter ratings, waveform type, battery rested voltage. Connect battery through fuse, inverter off, loads unplugged.
2. Switch inverter on with no load. Measure DC input voltage and current: idle power. Note any fan or search-mode pulsing.
3. Connect the smallest resistive load. Record DC voltage/current and AC voltage; compute input power, nominal load power corrected for measured AC voltage if lamp rating voltage is known, and efficiency.
4. Repeat with increasing loads up to at most 70 percent of inverter continuous rating, allowing a minute to stabilise at each step. Watch battery voltage sag.
5. Plot efficiency against output power. Compare idle power with full-load loss.
6. Simulation alternative: in a spreadsheet, generate SPWM pulses by comparing sine reference (60 Hz) with triangle carrier (2 kHz for visibility) at modulation indices 0.5, 0.8, and 1.1; compute moving-average output and its RMS and approximate distortion.

## What to observe and record

Idle current and power; DC and AC measurements per load; efficiency curve; battery voltage under load; fan behaviour, alarms, heating; waveform type effects if both inverter types are available (do not connect sensitive electronics to modified sine for this project).

## Expected results

Idle draw roughly 5–20 W for small inverters. Efficiency rises from poor values at tiny loads to roughly 85–93 percent at moderate loads for small units. Battery voltage sags noticeably at high current: 300 W output at 88 percent efficiency draws about 28 A from a 12 V battery.

## Troubleshooting

Inverter alarms immediately: battery discharged, cables undersized or loose, or load exceeds surge capability; reduce load and check connections with power off. Efficiency above 100 percent: lamp nominal power inaccurate or measurements not simultaneous; use measured AC voltage and current if a suitable meter is available. Rapid battery voltage fall: battery too small or aged; stop and recharge.

## Harder variation

Repeat efficiency measurements at two battery states of charge and quantify how input voltage shifts the curve. Keep loads resistive and within ratings, and recharge promptly afterwards.
