# Evaluation — PV-009 Inverters and Power Electronics

Sprint UUID: 5674ca79-b54e-4bff-a6ae-b0f172ceff8a

Only this evaluation is fed back. Answer all questions, show working and assumptions, and quote the sprint UUID exactly with the submission. Allow roughly ninety minutes, without notes first; note any question where notes were needed afterwards. There are no solutions in this document.

## Calculation questions

1. A boost converter takes 96 V battery input to a 400 V DC bus. Find ideal duty cycle. A buck stage takes 400 V to 54 V charging; find its duty cycle.
2. MOSFET on-resistance 6 mΩ carries 45 A. Find voltage drop and conduction loss. Switching loss is 0.25 mJ per transition, two per cycle at 32 kHz; find switching loss for the device.
3. Full-bridge inverter, DC bus 380 V, output 220 V RMS. Find modulation index. Bus sags to 330 V; find new modulation index and comment on linearity.
4. Half-bridge and full-bridge on a 700 V bus: find maximum ideal sine output RMS voltage for each.
5. Three-phase inverter delivers 20 kW at 380 V line-to-line, power factor 0.98. Find line current. Compare with single-phase 220 V delivery of 20 kW at unity power factor.
6. Output filter L = 0.8 mH, C = 12 μF. Find cutoff frequency, inductor reactance at 60 Hz, voltage drop at 25 A, and capacitor reactive current at 220 V, 60 Hz.
7. Voltage harmonics: 3rd 2.8 percent, 5th 2.2 percent, 7th 1.4 percent, 11th 0.8 percent. Find THD and harmonic RMS voltage at 220 V fundamental.
8. Inverter efficiency 97 percent at 4 kW output, 92 percent at 400 W, idle draw 14 W. Find losses at both loads and daily idle energy if idling 10 hours.
9. Array 8.4 kW peak, inverter AC rating 7 kW. Find DC/AC ratio. Annual potential generation 12 600 kWh, clipping loss 2 percent; find clipped and delivered energy before other losses.
10. Derating: rated 8 kW to 40 °C, then 2.5 percent per °C. Available power at 50 °C and 58 °C enclosure air?
11. Hybrid battery usable 9 kWh, backup loads average 750 W, inverter efficiency 94 percent, array contributes average 1.2 kW during daylight outage. Find night runtime without sun and net battery power during daylight.
12. Island back-feed: 220 V island through transformer ratio 13.8 kV/220 V. Find medium-voltage line voltage. Active frequency shift 0.08 Hz per cycle from 60 Hz, trip at 60.5 Hz: cycles and time to trip, ignoring load effects.

## Essay questions

1. From switching converters to bridges to sine PWM: explain how efficient DC–AC conversion is achieved, where losses arise, and how modulation index and filtering determine waveform quality.
2. Compare string, microinverter, optimiser, battery, and hybrid topologies, including isolation, shading, failure modes, surge capability, and selection criteria.
3. Efficiency curves, weighted efficiency, idle draw, DC/AC ratio, clipping, and derating: build a sizing method for grid-tie and battery inverters with numbers.
4. Grid-following, grid-forming, hybrid backup, and anti-islanding: explain control roles, outage behaviour, detection methods, and why intentional islanding differs from unintentional.

## Self-report

1. Rate confidence from 1 to 5 for each topic: switching converters; bridges; sine PWM; filtering and harmonics; topologies; efficiency and sizing; grid/off-grid/hybrid; anti-islanding and protection.
2. Which single calculation in this evaluation felt least secure, and what would settle it?
3. Name one idea from this sprint that should be re-taught differently, and say how.
