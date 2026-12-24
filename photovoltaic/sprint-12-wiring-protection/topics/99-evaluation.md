# Evaluation — PV-012 Wiring, Protection and Grounding

Sprint UUID: d28cab32-7ac5-48c9-967d-29300c60c0d8

Only this evaluation is fed back for grading. Answer all questions, show working, units, and assumptions. There are no solutions in this document. Submit the answers with the sprint UUID quoted exactly as above. Allow roughly ninety minutes, without notes for the first attempt; a calculator is expected. Where a question gives a teaching value, use that value rather than a remembered product specification. Safety-related questions are awareness-level: state what a qualified professional must do, and do not describe live-mains work procedures.

## Calculation questions

1. A PVC cable (70 °C) table ampacity 36 A at 30 °C ambient is installed at 48 °C ambient with grouping factor 0.80. Estimate allowable current.
2. DC run 35 m one-way, 6 mm² copper (ρ_hot 0.021), 12 A, string voltage 420 V. Find drop, percent, and peak loss.
3. Find conductor area for drop at most 3.0 V: DC loop, L = 50 m one-way, I = 20 A, ρ_hot = 0.021.
4. Modules I_sc = 13 A, max series fuse 25 A. For 2, 3, and 6 parallel strings, determine string-fuse requirement by backfeed criterion (factor 1.25).
5. String cold V_oc = 980 V. State minimum DC voltage rating required for string fuse, disconnect, and SPD U_c, and why each is checked at cold open-circuit.
6. A 25 A C-curve breaker (magnetic 5–10 × rated) protects a 220 V circuit with fault-loop impedance 1.4 Ω. Assess guaranteed instantaneous tripping.
7. SPD U_p = 1.4 kV, lead loop 0.6 m, surge di/dt = 0.9 kA/μs. Estimate let-through voltage at equipment.
8. TT system: R_A = 90 Ω, R_B = 6 Ω, phase voltage 220 V, RCD 30 mA. Find earth-fault current and check R_A × I_Δn ≤ 50 V.
9. Estimate earth rod resistance: soil 200 Ω·m, rod 2.4 m long, 0.016 m diameter.
10. Partial lightning current 24 kA rises in 10 μs along 9 m down conductor (1 μH/m). Estimate inductive voltage.
11. A connector contact resistance is 35 mΩ at 13 A. Find dissipation and drop; compare drop with 400 V string voltage as a percentage.
12. Battery cable termination carries 100 A; dissipation budget 4 W. Find maximum contact resistance and dissipation if resistance degrades to 3 mΩ.

## Essay questions

1. Cable sizing has thermal and voltage-drop criteria. Explain both, their correction factors and formulas, and how the governing criterion is chosen for array DC, battery, and AC export runs. Include numbers.
2. Protection coordination across fuses, breakers, RCDs, and SPDs in a photovoltaic system with battery: ratings that must match, fault sources in each location, and failure modes of mismatches. Awareness level with NR-10 boundary stated.
3. Earthing, bonding, lightning awareness, and surge protection as one system: TN/TT differences, electrode resistance, separation versus bonding, SPD coordination and lead length.
4. Connections fail more than components. Develop contact-resistance heating, matched connectors, crimp/torque discipline, and thermal inspection into a specification and maintenance plan.

## Self-report

1. Rate confidence 1–5 for each topic of this sprint and name the calculation least trusted without the standard or datasheet at hand.
2. State one rating pair never again to be treated as interchangeable, and the physical reason.
3. Write one inspection recognisable as missing from a photograph of an installation, and what failure it prevents.
