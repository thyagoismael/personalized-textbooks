# Practical Project — PHYS-068 Simulating Rabi Oscillations and Measuring LED Behaviour

This project is optional, for interest and embodiment only. It is not an assignment, is not evaluated or graded, does not unlock the next sprint, and is not fed back unless you voluntarily choose to discuss it.

## Goal

Simulate a driven two-level system and watch Rabi flopping, detuning, and decay change the population curves; then measure how a real LED's brightness and colour respond to drive current, connecting stimulated and spontaneous emission rates to a device you can hold. The simulation is the core; the LED part is a low-voltage bench check.

## Physics used

On resonance, upper-state probability is P(t) = sin²(Ωt/2), with Rabi frequency Ω set by coupling strength. Detuning Δ caps transfer at Ω²/(Ω² + Δ²) and quickens oscillation to √(Ω² + Δ²). Adding spontaneous decay at rate A damps the flopping toward a steady state. In an LED, injected carriers recombine across the band gap; photon energy is set by the gap, brightness by recombination rate, and efficiency by the quantum yield — radiative rate divided by total rate.

## Materials

- Computer or phone with a spreadsheet, or Python if available (R$ 0)
- Optional bench part: one LED (red or green), 220 Ω resistor, 3 V battery pack (two AA cells) or USB power bank with resistor, multimeter if available (R$ 5–20 total)
- Optional: phone camera to photograph LED brightness at fixed exposure

## Estimated cost and time

R$ 0 for simulation only; R$ 5–20 with the LED part. About 60–90 minutes: 40 minutes simulation, 20–30 minutes LED measurements, remainder recording and comparing.

## Safety limits

Battery power only, 3 V from AA cells or a power bank. No mains wiring, no opened chargers, no wall sockets in the circuit. Always include the 220 Ω resistor in series with the LED; never connect an LED directly across a battery. Eye safety: do not stare into the LED at close range and never use a laser pointer for this project; view the LED from at least 30 cm, briefly. Stop if the resistor or LED becomes hot to the touch.

## Steps

1. In a spreadsheet, make a time column from 0 to 4 μs in steps of 0.02 μs. Set Ω/(2π) = 1.0 MHz. Compute P_upper = sin²(Ωt/2) and plot it. Mark π and π/2 pulse times on the plot.
2. Add detuning cases Δ = Ω and Δ = 3Ω using P(t) = [Ω²/(Ω² + Δ²)] sin²(√(Ω² + Δ²) t/2). Plot all three curves together.
3. Add decay approximately: multiply the resonant curve's oscillation by exp(−A t) with A = 2.0×10⁵ /s and add a baseline rising toward 0.5, or simply plot exp(−A t) alongside to see the damping envelope. Note how many flops survive.
4. Vary Ω: double and halve it. Record how π-pulse time and detuning sensitivity change.
5. LED part: connect battery, resistor, and LED in series, correct polarity (longer leg toward positive). Observe brightness. If a multimeter is available, measure voltage across the LED and across the resistor; compute current I = V_resistor/220 Ω.
6. Repeat with a second battery configuration only if voltage stays at or below 4.5 V and the resistor remains in series, or add a second resistor in series to halve current. Record brightness change, ideally with fixed-exposure photos.
7. Note the LED colour and estimate photon energy from E ≈ 1240/λ eV with λ in nm (red near 630 nm gives about 1.97 eV). Compare with measured LED voltage: the two numbers should be close, because each electron crossing the junction gives up roughly the band-gap energy.

## What to observe and record

Simulation: π-pulse time, maximum transfer for each detuning, oscillation periods, number of visible flops before damping. LED: colour, voltage across LED, current, relative brightness at each current, and whether colour shifts noticeably with current. Record numbers in a table, not impressions.

## Expected results

Simulation with Ω/(2π) = 1.0 MHz: π pulse at 0.50 μs, π/2 at 0.25 μs, full period 1.0 μs. Detuning Δ = Ω caps transfer at 0.50 with period near 0.71 μs; Δ = 3Ω caps at 0.10 with period near 0.32 μs. With A = 2.0×10⁵ /s, damping time 5.0 μs allows about five flops. LED: red LED voltage near 1.8–2.2 V, current with 3 V supply and 220 Ω near (3.0 − 2.0)/220 ≈ 4.5 mA, clearly visible brightness; halving current roughly halves brightness with little colour change.

## Troubleshooting

Spreadsheet curve flat or jagged: check radians versus degrees in the sine function and reduce the time step. LED dark: check polarity, resistor in series, battery charge. LED very dim: current may be under 1 mA; verify resistor value. Voltage across LED far from photon-energy estimate: confirm colour wavelength and meter range; some white LEDs contain a blue die plus phosphor and read near 3 V.

## Harder variation

Simulate the full optical Bloch equations numerically, including decay to the lower state and dephasing, and map steady-state upper population versus detuning for three drive strengths to see power broadening directly. Or measure LED brightness versus current over a decade with fixed-exposure photos and test linearity, discussing where quantum yield changes. Either extension stays within the same safety limits.
