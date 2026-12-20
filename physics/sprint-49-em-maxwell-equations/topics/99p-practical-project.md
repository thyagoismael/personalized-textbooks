# Practical Project — PHYS-049 Displacement Current Across a Capacitor Gap

This project is optional, for interest and embodiment only. It is not an assignment, is not evaluated or graded, does not unlock the next sprint, and is not fed back unless you voluntarily discuss it.

## Goal

Build a parallel-plate capacitor from kitchen foil, measure capacitance against plate area and separation, then use those numbers in a spreadsheet simulation showing displacement current in the gap exactly equals conduction current in the wires. That equality is Maxwell's correction to Ampère's law, and it is what allows electromagnetic waves to exist.

## Physics used

Maxwell's equations combine Gauss's laws for E and B, Faraday's law, and Ampère's law corrected by displacement current I = ε₀ dΦ E ÷ dt. For a charging capacitor, C = ε₀ A ÷ d, Q = C V, and wire current I = dQ ÷ dt. Between plates nothing conducts, but E = Q ÷ (ε₀ A) changes, giving displacement current ε₀ A dE ÷ dt = dQ ÷ dt = I. The currents match exactly, so B circles the gap as it circles the wire. Charge conservation demands this term; without it a charging capacitor breaks Ampère's law.

## Materials

- Aluminium foil, two sheets about 20 cm × 20 cm; cardboard or plastic spacers (R$ 0–5 from home)
- Books or a board to press plates flat, ruler, scissors, tape
- Multimeter with capacitance range if available (borrow before buying, R$ 30–60)
- Battery 1.5–9 V and 1–10 kΩ resistor (R$ 2–5)
- Spreadsheet on phone or computer, or paper and calculator
- Optional plastic film or wax paper as alternative dielectric

## Estimated cost and time

R$ 0–10 with household materials and a borrowed meter. About 60–90 minutes, half building and measuring, half simulating.

## Safety limits

Low-voltage battery only, absolutely no live mains — never connect foil plates to a wall socket for a bigger signal; the physics is identical at 9 V and mains would be lethal. Stored energy here is microjoules, but always include the resistor so the battery is never shorted through foil. Fold foil edges over; they cut like paper. Keep liquids away from battery and meter.

## Steps

1. Cut two foil plates 20 cm × 20 cm, fold edges smooth, tape a lead to each. Area A = 0.04 m².
2. Sandwich with one cardboard spacer; measure thickness d directly or by stacking ten sheets and dividing. Press under books and measure capacitance. Compare with C = ε₀ A ÷ d.
3. Repeat with two and three spacer layers, then with half-area plates, recording C each time. Test whether C follows A ÷ d.
4. Swap cardboard for plastic film of similar thickness and remeasure; the capacitance ratio estimates dielectric constant κ.
5. Simulate charging from 9 V through R = 10 kΩ using your measured C. Step time finely, update Q with I = (9 − Q ÷ C) ÷ R, and compute E between plates and displacement current ε₀ A dE ÷ dt each step.
6. Verify the two currents agree at every step and decay with time constant τ = R C.
7. Optional: charge the real capacitor through the resistor and watch meter voltage rise, comparing with τ.

## What to observe and record

Record plate dimensions, spacer thickness, measured and predicted C per geometry, and dielectric ratio. From the simulation record wire and displacement currents at several times plus τ. Note error sources honestly: air gaps, uneven pressure, fringing fields, lead capacitance, meter accuracy at picofarad scale.

## Expected results

For A = 0.04 m² and d = 1 mm, air alone predicts C = 8.85 × 10⁻¹² × 0.04 ÷ 0.001 ≈ 350 pF; cardboard with κ ≈ 2–4 should give about 0.7–1.4 nF. Halving area should halve C and tripling d should cut it to a third, within 20–30 percent for handmade geometry. In simulation with C = 1 nF and R = 10 kΩ, τ = 10 μs and initial current is 9 ÷ 10,000 = 0.9 mA; displacement current should match that 0.9 mA and track the exponential exactly, being algebraically the same quantity. Any mismatch means your time step is too coarse; shrink it and watch convergence, as real field simulations behave.

## Troubleshooting

Capacitance reads zero or unstable: many cheap meters cannot resolve below about 1 nF; increase area, reduce d, add dielectric, or stack foil layers in parallel. Readings change when touched: your body adds capacitance; use insulated leads, hands away. Short reading: plates touching through a spacer pinhole; add a layer. Simulation currents disagree: usually centimetres used instead of metres, or ε₀ forgotten. Real charging too fast to see: raise R to 1 MΩ, or let the simulation carry the dynamics.

## Harder variation

Drive the simulated capacitor sinusoidally at phone-audio frequencies and compute displacement current amplitude I = ω C V. Then ask what frequency makes gap current magnetically detectable with the phone magnetometer from the Ampère project — radio frequencies, which is precisely why Maxwell's term predicts waves rather than kitchen-table magnet effects. Or plot simulated C against d on log-log axes and find where the ideal A ÷ d law breaks as d approaches plate size, connecting to boundary conditions.
