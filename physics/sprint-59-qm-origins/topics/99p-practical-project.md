# Practical Project — PHYS-059 Measuring Planck's Constant with LEDs

This project is optional, for interest and embodiment only. It is not an assignment, is not evaluated or graded, does not unlock the next sprint, and is not fed back unless you voluntarily choose to discuss it.

## Goal

Measure Planck's constant from the turn-on voltage of LEDs of several colours, then cross-check with a small solar cell under coloured light. An LED emits photons of energy near h f when electrons cross its junction, losing energy e V. The voltage at which light just appears therefore satisfies e V ≈ h f, the photoelectric equation run in reverse. Plotting V against f for several colours gives a straight line whose slope is h/e.

## Physics used

Photon energy E = h f = h c/λ, with h c = 1240 eV nm. In an LED, an electron falling across the junction voltage V releases energy e V, part emerging as one photon. Real devices lose some energy as heat and series resistance, so measured turn-on voltage sits slightly above h f/e, typically by 0.1 to 0.4 V. The slope across colours is more trustworthy than any single point, the same lesson as Millikan's photoelectric line. A solar cell is the forward direction: photons above its band gap, silicon 1.12 eV, create electron-hole pairs; open-circuit voltage per cell saturates near 0.5 to 0.6 V regardless of photon energy above the gap, because excess energy becomes heat.

## Materials

- LEDs: red about 650 nm, amber 590 nm, green 525 nm, blue 470 nm, violet 405 nm if available (R$ 1–3 each)
- 9 V battery or 4 AA cells in a holder, battery power only (R$ 15–35)
- Potentiometer 1 kilohm or assorted resistors 100 ohm to 10 kilohm, breadboard or twisted-wire joints, tape (R$ 10–25)
- Multimeter measuring DC volts to 0.01 V and current to 0.01 mA (already owned, or R$ 40–80)
- Dark room or cardboard tube to see faint emission; optional small solar cell or garden-light panel (R$ 10–30) and coloured transparent plastic or the same LEDs as light sources
- Notebook, graph paper or spreadsheet

## Estimated cost and time

R$ 20–70 if you own a multimeter and battery; R$ 60–150 buying everything. About 60–90 minutes: wiring, five LED measurements, graph, solar-cell check.

## Safety limits

Battery power only. NO mains electricity, no wall adapters opened or modified, no charging circuits. Voltages stay below 12 V DC. Current-limit every LED with a resistor of at least 220 ohm in series before connecting the battery; an unprotected LED on 9 V destroys itself and can pop. Eye safety: never stare into a lit LED at close range, especially blue and violet; view from the side or through the cardboard tube at arm's length, and stop if you see afterimages. Heat safety: resistors and LEDs should stay near room temperature at these currents; if anything feels hot, disconnect and find the wiring error before continuing. No lasers, no ultraviolet lamps, no looking at the Sun through any filter for the solar-cell part; use LED light or shade-level daylight on the panel only.

## Steps

1. Wire battery, potentiometer as variable resistor, fixed 220 ohm resistor, and one LED in series. Put the multimeter across the LED to read its voltage. Check LED polarity: longer leg is usually the anode, positive side.
2. Darken the room. Start with maximum resistance. Decrease slowly until the LED just barely glows, visible through the tube. Record LED voltage V_on. Repeat three times per colour, approaching from below each time, and average.
3. Alternatively, set a fixed small current, for example 0.10 mA measured by the multimeter in series, and record voltage at that current for each colour. This criterion is more repeatable than judging faint glow. Use one criterion for all colours and state which.
4. Record each LED's nominal wavelength from its packaging or supplier listing. Compute f = c/λ and photon energy 1240/λ(nm) in eV.
5. Plot V_on against f. Fit a straight line. Slope = h/e, so h = slope × e. Also plot V_on against 1/λ; slope there is h c/e.
6. Solar-cell check: connect the multimeter across the small panel. Illuminate with each LED at fixed distance in the dark, then with room light. Record open-circuit voltage per colour. Note that blue light does not give proportionally higher voltage than red, even though its photons carry more energy.

## What to observe and record

For each LED: colour, nominal wavelength, three V_on readings, average, criterion used, and computed photon energy. Record battery voltage and series resistance. For the solar cell: voltage per light colour at fixed distance, and under room light. Note any LED whose voltage breaks the trend and possible reasons, wrong nominal wavelength, white phosphor LED mistaken for a colour, or heating.

## Expected results

Photon energies: red 650 nm, 1.91 eV; amber 590 nm, 2.10 eV; green 525 nm, 2.36 eV; blue 470 nm, 2.64 eV; violet 405 nm, 3.06 eV. Expect V_on near these values plus roughly 0.1 to 0.4 V: red near 1.9 to 2.2 V, blue near 2.7 to 3.1 V. A line through five points should give slope h/e = 4.14 × 10^-15 V s, hence h within about 10 to 25 percent of 6.626 × 10^-34 J s with careful criterion and honest wavelengths. Single-point estimates h ≈ e V_on/f run high, because of the extra voltage losses; the slope corrects most of that. Solar cell: open-circuit voltage roughly 0.4 to 0.6 V for a single silicon cell under any of these colours at similar brightness, saturating rather than tracking photon energy. That saturation is band-gap bookkeeping made visible.

## Troubleshooting

No glow at any setting: LED reversed, battery flat, or potentiometer wired across its ends instead of as variable resistor; test the LED briefly with battery and 470 ohm resistor only. Voltage reads battery voltage: LED open-circuit or reversed, so no current flows and the full supply appears across it. All colours give similar V_on: you are measuring at too high a current, where series resistance dominates; reduce to the faintest visible glow or 0.05 to 0.10 mA. Green point far off the line: many green LEDs are actually blue dies with phosphor, or nominal wavelength is marketing; exclude it, say why, and fit the rest. Readings drift: LED heating at high current; work quickly at low current and let it cool between trials.

## Harder variation

Measure a real photoelectric threshold with the solar cell and filters, or estimate h from the solar cell's response edge using LEDs of decreasing wavelength near silicon's 1107 nm limit with infrared LEDs at 850 and 940 nm, which still produce voltage, against a 1300 nm source if available, which should not. Or repeat the LED measurement at two currents and extrapolate voltage to zero current per colour, improving the slope. Compare your h with the value from Topic 3's stopping-potential data and state which systematic errors each method carries. That comparison, not the third decimal, is the physics.
