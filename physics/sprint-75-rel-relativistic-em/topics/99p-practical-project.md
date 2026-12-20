# Practical Project — PHYS-075 Motional EMF and a Field-Boost Simulator

Optional, for interest only: not an assignment, not evaluated or graded, does not unlock the next sprint, not fed back unless you discuss it.

## Goal

Measure motional EMF — the electric field E′ = v × B that appears in a conductor moving through a magnetic field — and build a small simulator that transforms E and B between frames and checks the invariants.

## Physics used

In the rest frame of a conductor moving at v through B, charges feel E′ = v × B (low-speed limit of Topic 2). A coil of N turns and area A rotating or moving so flux changes gives EMF = N × rate of change of flux, the same physics in lab language. Invariants E·B and E² − c²B² are unchanged by any boost (Topic 3).

## Materials

Copper wire (enamelled or insulated), a strong permanent magnet, cardboard or plastic tube as coil former, multimeter with millivolt range, ruler, stopwatch or phone timer, computer or phone with Python or spreadsheet. Optional: small DC motor used as generator, 3–9 V battery pack and LED for a comparison circuit. Estimated cost: R$ 0–40 if wire and magnet must be bought.

## Estimated cost and time

R$ 0–40; 1–2 hours.

## Safety limits

Battery and hand-generated voltages only; no mains electricity in any part of this project. Keep the magnet away from cards and screens. If wire ends are stripped, mind sharp edges. Do not short a battery pack.

## Procedure

1. Wind 100–300 turns of wire on the tube. Measure the coil diameter and compute area A. Record N.
2. Connect the multimeter on its lowest AC or DC millivolt range. Move the magnet into and out of the coil at a steady, timed speed; record peak EMF and the time for insertion. Repeat at roughly double speed. EMF should roughly double.
3. Estimate B of the magnet near the coil from the EMF: EMF ≈ N × B × A/(Δt) for full insertion. Compare with a phone magnetometer reading if available, noting phone sensors saturate near strong magnets.
4. Alternative: spin the DC motor shaft by hand or with a falling string weight, measure generated voltage versus rotation rate, and confirm proportionality. This is E′ = v × B integrated around the windings.
5. Simulator: in Python or a spreadsheet, implement the Topic 2 transformation for boost along x. Input Ey, Bz, β; output E′y, B′z, and both invariants before and after.
6. Test the simulator on three cases: pure B = 1.0 T at β = 0.80; pure E = 1.0×10⁶ V/m at β = 0.60; a light wave E = 300 V/m, B = 1.0×10⁻⁶ T chased at β = 0.60. Confirm invariants match and the wave stays null.
7. Scan β from 0 to 0.99 for crossed fields E = 2.0×10⁵ V/m, B = 1.0×10⁻³ T and find where E′ crosses zero. Compare with the drift prediction β = E/(cB) = 0.667.

## Observe and record

EMF versus speed (table and ratio); estimated B; simulator outputs and invariant checks; the β where E′ vanishes.

## Expected results

EMF proportional to speed, millivolts to tenths of volts depending on turns and magnet. Simulator: pure B gives E′ = 4.0×10⁸ V/m, B′ = 1.67 T; pure E gives E′ = 1.25×10⁶ V/m, B′ = 2.5×10⁻³ T; the wave halves to E′ = 150 V/m with E′ = cB′ preserved. E′ crosses zero at β ≈ 0.667.

## Troubleshooting

No EMF reading: check meter range (millivolts, AC for magnet motion), coil continuity, and that the magnet actually changes flux — sliding it sideways outside the coil does little. Simulator invariants mismatch: sign error in B′z = γ(Bz − vEy/c²) is the usual culprit; recheck against Topic 2, Example 1.

## Harder variation

Add the moving-charge field of Topic 5 to the simulator: plot E(θ) at fixed r for β = 0, 0.6, 0.9, 0.99 and measure the transverse-to-longitudinal ratio, confirming it equals γ³. Then compute the synchrotron loss U₀ = 88.5E⁴/ρ keV for a few ring designs and find the energy where loss per turn reaches 1 percent of beam energy.
