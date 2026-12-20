# Practical Project — PHYS-084 Estimating Band Gaps with Light-Emitting Diodes

Optional, for interest only: not an assignment, not evaluated or graded, does not unlock the next sprint, not fed back unless you discuss it.

## Goal

Estimate the band gap of several light-emitting diodes (LEDs) two independent ways — from the colour of the emitted light and from the forward voltage at which each diode begins to conduct — and compare the two estimates.

## Physics used

In an LED, electrons and holes recombine across the band gap, emitting photons of energy close to E_g: E_photon = hc/λ ≈ 1240 eV·nm/λ(nm). Electrically, appreciable forward current begins when the applied voltage supplies roughly the gap energy per electron, eV_F ≈ E_g, so V_F in volts is numerically close to E_g in electron-volts. Red, green, and blue LEDs use different semiconductor alloys with different gaps, roughly 1.9, 2.3, and 2.7 eV for typical devices.

## Materials

Battery pack or batteries totalling about 6–9 V (battery power only, no mains supply); red, green, and blue LEDs; a 470 Ω resistor (any value from 330 Ω to 1 kΩ works); a multimeter that measures voltage and current, or two multimeters; connecting wire or a solderless breadboard; a notebook. Optional: a diffraction grating or spectrometer application to estimate wavelength. All parts are inexpensive and commonly available; the experiment also works with LEDs salvaged from discarded low-voltage equipment.

## Estimated cost and time

Low cost, often nothing if parts are already on hand; 1–2 hours.

## Safety limits

Battery power only; never connect the circuit to mains electricity. Keep the resistor in series at all times to limit LED current to about 10 mA or less. Do not stare into a bright LED at close range. If a battery or component becomes warm, disconnect and check the wiring.

## Procedure

1. Identify each LED's anode (longer lead) and cathode (shorter lead, flat side of the rim). Note its colour and, if known, its nominal wavelength.
2. Connect in series: battery positive, resistor, LED anode, LED cathode, battery negative. Confirm the LED lights.
3. Measure the voltage directly across the LED, V_F, and the current through the circuit. Record both.
4. Repeat for each colour, keeping the same resistor and battery so currents are comparable. If possible, adjust the series resistance (for example 330 Ω, 470 Ω, 1 kΩ) and record V_F at two or three currents for one LED, to see how weakly V_F depends on current once conducting.
5. Estimate photon energy from colour: use nominal wavelengths if known, otherwise approximate red 630 nm, green 530 nm, blue 470 nm, and compute E = 1240/λ eV. If a grating is available, measure the wavelength instead.
6. Tabulate colour, λ, photon energy, V_F, and eV_F in eV. Compare the two gap estimates for each LED.

## Observe and record

The ordering of V_F with colour; how close eV_F lies to the photon energy; how V_F changes with current; any LED (for example white, which is usually a blue LED with a phosphor) that breaks the pattern.

## Expected results

V_F increases from red (about 1.8–2.0 V) through green (about 2.1–2.4 V) to blue (about 2.8–3.2 V), tracking photon energies of about 1.97, 2.34, and 2.64 eV for the nominal wavelengths above. Agreement within a few tenths of an electron-volt is typical: eV_F slightly exceeds the photon energy because of series resistance and the extra voltage needed to drive the chosen current, while emission can occur slightly below the nominal gap through band-tail states.

## Troubleshooting

LED does not light: check polarity first, then battery voltage (blue LEDs need more than about 3 V across the diode plus resistor drop), then resistor value. V_F nearly equal to battery voltage: the LED is probably reversed or open-circuit, so no current flows. V_F much lower than expected with a bright LED: the resistor may be bypassed; disconnect and rewire before the LED is damaged.

## Harder variation

Measure a full current–voltage curve for one LED by using several resistor values or a variable resistor, plot current against V_F, and extrapolate the steep rise back to zero current to estimate the turn-on voltage more sharply. Compare that intercept with the photon energy, and discuss why a diode's exponential current law, I ∝ exp(eV/k_BT), makes any single "turn-on voltage" definition approximate.
