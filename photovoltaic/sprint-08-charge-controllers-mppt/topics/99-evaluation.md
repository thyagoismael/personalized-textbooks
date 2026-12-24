# Evaluation — PV-008 Charge Controllers and MPPT

Sprint UUID: 78d9aa79-cf6d-4f12-9dfc-dec20401e9ed

Only this evaluation is fed back. Answer all questions, show working and assumptions, and quote the sprint UUID exactly with the submission. Allow roughly ninety minutes, without notes first; note any question where notes were needed afterwards. There are no solutions in this document.

## Calculation questions

1. A module has V_{mp} = 33 V, I_{mp} = 10 A, I_{sc} = 10.7 A. Estimate power delivered by direct connection to a 24 V battery at 25.5 V (current about 10.6 A) and compare with maximum power. What percentage is discarded?
2. A string of 4 modules, each V_{oc} = 41 V at 25 °C, coefficient −0.30 percent/°C, site low −8 °C. Find cold string V_{oc} and state whether 150 V, 200 V, or 250 V controller input ratings are acceptable with margin.
3. Array maximum power point is 105 V, 14 A. Battery charging voltage 54 V, converter efficiency 97 percent. Find output power, charging current, and approximate duty cycle.
4. A 60 A MPPT controller charges 12 V, 24 V, and 48 V batteries at about 13.5 V, 27 V, and 54 V. Find maximum charging power in each case.
5. Modules: V_{mp} = 34 V, V_{oc} = 41 V at 25 °C; coefficients −0.40 percent/°C (V_{mp}) and −0.30 percent/°C (V_{oc}). Battery absorption 57.6 V, headroom 4 V, controller maximum input 150 V, hot cell 65 °C, cold cell −5 °C. Find allowed series string lengths.
6. Array short-circuit current totals 42 A. Apply the conventional 1.25 design factor. The controller input short-circuit rating is 50 A and output rating 60 A at 48 V. Check both, given array peak power 3.4 kW and charging voltage about 52 V.
7. Operating point V = 96 V, I = 12 A; measured dI/dV = −0.10 S. Compute I/V, state which side of the maximum-power point the array is on, and what the tracker should do.
8. A global sweep takes 0.8 s at average 55 percent of peak power every 8 minutes. Find fractional energy cost. Compare with losing 18 percent during 2.5 hours of shading in a 7-hour solar day if trapped on a local peak.
9. Array peak 4.8 kW, controller output limit 4.0 kW, manufacturer maximum oversizing ratio 1.35. Check the ratio and peak clipping percentage. Explain why annual clipped energy is far below the peak figure.
10. Charging current 55 A flows through cable loop resistance 18 mΩ between controller and battery. Find voltage drop and power loss. Controller regulates 57.6 V at its terminals; what voltage does the battery receive?
11. A 48 V, 250 Ah lead-acid bank uses tail-current termination at 1.5 percent of capacity and charge-current limit 0.15C. Find both currents. Daytime loads draw 20 A; what total controller output is needed to charge at the limit while supplying loads?
12. Loss chain factors: tracking/conversion 0.97, cable 0.98, battery round-trip 0.80, inverter 0.92. Find overall efficiency and AC energy from 15 kWh array energy. Repeat with battery factor 0.95.

## Essay questions

1. Compare PWM and MPPT controllers: operating principle, mismatch loss, array design freedom, cost, reliability, and the scales and climates where each wins. Include numbers.
2. Explain perturb-and-observe and incremental conductance, peak flatness, ramp confusion, local maxima under shading, and global sweeps.
3. Present complete controller sizing: cold V_{oc}, hot V_{mp}, input and output currents, oversizing limits, derating, and profile compatibility. Which checks are absolute and which are economic?
4. Charging profiles are configuration with lifetime consequences. Contrast lead-acid and LFP settings, termination, temperature handling, current limits, and closed-loop BMS control, including failure signatures.

## Self-report

1. Rate confidence from 1 to 5 for each topic: why controllers; PWM; MPPT conversion; tracking algorithms; ratings and sizing; charging profiles; oversizing and clipping; losses and integration.
2. Which single calculation in this evaluation felt least secure, and what would settle it?
3. Name one idea from this sprint that should be re-taught differently, and say how.
