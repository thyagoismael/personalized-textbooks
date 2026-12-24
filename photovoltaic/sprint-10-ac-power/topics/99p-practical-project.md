# Practical Project — PV-010 AC Power: Single and Three Phase

Optional, for interest only: not an assignment, not evaluated or graded, does not unlock the next sprint, and is not fed back unless discussed.

## Goal

Build a spreadsheet phasor model of single-phase and three-phase loads — real, reactive, and apparent power, power-factor correction, neutral current under imbalance and triplen harmonics, and broken-neutral voltage division — and, optionally, verify resistive/inductive load behaviour at low voltage from a small battery inverter.

## Physics used

P = VI cos φ, Q = VI sin φ, S = VI, S² = P² + Q²; three-phase P = √3 V_L I_L cos φ; neutral current as phasor sum with triplen harmonics adding arithmetically; capacitor correction Q_c = P(tan φ1 − tan φ2).

## Materials

Spreadsheet software only for the main project. Optional hardware verification: small battery inverter (12 V input), fused 12 V battery, resistive lamp load, small inductive load only if factory-made and within inverter rating (for example a small fan), plug-in power meter rated for the load, multimeter. No household wiring work.

## Estimated cost and time

Spreadsheet version free, 2–3 hours. Optional hardware verification uses equipment from the PV-009 project if available; otherwise skip it. No purchases required.

## Safety limits

LOW-VOLTAGE/BATTERY ONLY for any hardware part; inverter output is mains-voltage AC: factory-made loads with plugs only, no exposed conductors, no connection to building circuits or grid, dry conditions, fused battery lead, stop on heating or alarms. The spreadsheet model involves no electrical hazard and is the complete project by itself. Fixed wiring, panel work, and grid connection belong with qualified professionals under NR-10.

## Procedure

1. Single-phase sheet: inputs V, P, power factor; compute I, Q, S, phase angle. Sweep power factor 0.6–1.0 at fixed P and tabulate current and cable I²R loss for a stated loop resistance.
2. Correction sheet: given P, initial and target power factor, compute Q_c, currents before/after, and loss reduction. Add a light-load case showing overcorrection with fixed capacitors.
3. Three-phase sheet: balanced load power, line current, and per-phase quantities for 127/220 V and 220/380 V systems. Then unbalance phase currents and compute neutral current by phasor components (real/imaginary parts at 0°, −120°, 120°).
4. Harmonics sheet: add third-harmonic current per phase; compute phase RMS and neutral current; find the third-harmonic percentage at which neutral exceeds phase current.
5. Broken-neutral sheet: two resistive loads rated 127 V on two phases in series across 220 V; sweep load ratio and record voltage on the smaller load.
6. Optional hardware check: measure lamp load watts, volts, amps, and power factor with the plug-in meter on inverter supply; compare with spreadsheet resistive prediction. Repeat with the small fan if available and note power factor below 1.

## What to observe and record

Tables and charts of current versus power factor, correction kvar, neutral current versus imbalance and third-harmonic percentage, broken-neutral voltage versus load ratio; optional measured load values versus model.

## Expected results

Current rises as 1/PF and cable loss as 1/PF². Correction to 0.95 captures most benefit; correction to unity needs disproportionate kvar. Neutral current equals phasor excess under imbalance and reaches three times per-phase third-harmonic current. Smaller broken-neutral load voltage approaches 220 V as load ratio grows.

## Troubleshooting

Spreadsheet phasor errors: check angle signs and degree/radian settings; verify balanced case gives zero neutral. Hardware meter readings implausible on modified-sine inverter: some meters assume sine waveform; record the limitation rather than forcing agreement.

## Harder variation

Add feeder impedance and export: model voltage rise ΔV ≈ (PR + QX)/V for a rooftop system exporting through stated R and X, with volt-var reactive absorption, and find export limit for a stated voltage ceiling.
