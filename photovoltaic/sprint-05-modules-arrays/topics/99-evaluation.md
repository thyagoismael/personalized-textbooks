# Evaluation — PV-005 Modules, Strings and Arrays

Sprint UUID: a61d7596-39f5-496d-b253-845944caddf0

Only this evaluation is fed back. Answer all questions, show working and assumptions, and quote the sprint UUID exactly. There are no solutions in this document. Allow roughly ninety minutes, without notes first.

## Calculation questions

1. Cells are 25.2% efficient, cell coverage of module area is 96%, cell-to-module factor 0.97. Estimate module efficiency and P_mp for module area 2.58 m².
2. String of 22 modules: V_mp = 42.5 V, I_mp = 13.4 A, V_oc = 49.7 V per module. Find string V_mp, V_oc and P_mp.
3. Module V_oc = 49.7 V, β = −0.29%/K, minimum cell temperature −12 °C, inverter maximum 1100 V. Find cold module V_oc and maximum string length.
4. Module V_mp = 42.5 V, coefficient −0.34%/K, maximum cell temperature 72 °C, MPPT minimum 250 V. Find hot V_mp and minimum string length; state a practical minimum with margin.
5. Six parallel strings, I_sc = 13.9 A, module maximum fuse rating 25 A. Find prospective reverse current into a faulted string and state the fuse requirement.
6. Fuse window: I_sc = 14.05 A, module maximum fuse 30 A. State the rating window.
7. One substring bypassed in a 20-module string (V_mp = 850 V, I_mp = 13.4 A, substring V_mp = 14.2 V, diode drop 0.6 V). Find string voltage, power and loss percentage.
8. Shadow touches one substring in each of 8 modules of that string. Estimate power loss percentage while shaded.
9. Weak module mismatch: string of 20, nineteen modules I_mp = 13.4 A at 43.5 V operating, one weak module at 40 V, string current 12.6 A. Find string power and compare with ideal sum 11,357 W.
10. Hot spot: shaded cell reverse voltage 16 V, string current 13.4 A, dissipation localised to 15 cm². Find power and heat flux; compare with one-sun flux 0.1 W/cm².
11. Array: 720 modules of 570 W, strings of 24, I_mp = 13.4 A per string. Find string count, array power and total current if all paralleled.
12. Inverter MPPT limits: 36 A operating, 45 A short-circuit. Strings I_mp = 13.4 A, I_sc = 13.9 A. Maximum strings per MPPT by each limit.

## Essay questions

1. Series versus parallel connection: ratings, curve construction, mismatch behaviour and layout rules for orientation and shading groups.
2. Bypass diodes and hot spots: reverse-bias mechanism, substring sacrifice, dual P–V peaks, diode failure modes and prevention layers.
3. Protection concepts: string fuses, blocking diodes, surge protection, earthing/insulation monitoring and arc faults — device, fault addressed, rating logic, qualification boundary.
4. String sizing by voltage windows: four bounds, temperature extremes, low-irradiance sag, current limits per MPPT and documentation.

## Self-report

1. Which topic was hardest, and what specifically remains unclear?
2. Rate confidence from 0 to 10 for each area: module construction; series strings; parallel strings; mismatch; shading and bypass diodes; hot spots; blocking diodes and protection; array voltage windows.
3. What should be revisited before the next sprint, and by what test would improvement be recognised?
