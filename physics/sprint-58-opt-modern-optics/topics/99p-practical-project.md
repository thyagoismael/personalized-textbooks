# Practical Project — PHYS-058 Plastic Fibre Light Guide and LED Data Link

This project is optional, for interest and embodiment only. It is not an assignment, is not evaluated or graded, does not unlock the next sprint, and is not fed back unless you voluntarily choose to discuss it.

## Goal

Build a working optical link: a battery-powered red LED launches light into plastic optical fibre, a phototransistor detects it at the other end, and you send signals by switching the LED. Along the way, measure how coupling, fibre length, and bending affect received signal, and see total internal reflection guiding with your own eyes. No laser is used or needed.

## Physics used

Plastic fibre guides by total internal reflection, critical angle sin θ_c = n₂/n₁, with numerical aperture about 0.5, so an LED couples in easily, unlike single-mode glass fibre. Attenuation near 650 nm is about 0.15 dB/m; coupling losses at the ends dominate. Bending leaks light when rays fall below the critical angle. Detector signal tracks received power, so decibel arithmetic applies to real measurements.

## Materials

- Plastic optical fibre, 1 mm core, 3 to 5 m (R$ 25–60), or a clear acrylic rod / thick fishing line as a poorer substitute
- Red LED, 3 mm or 5 mm, high brightness (R$ 1–3); spare LEDs in other colours optional
- Phototransistor or photodiode, for example a 3 mm clear phototransistor (R$ 3–8); a light-dependent resistor works for slow signalling only
- Resistors: 47 Ω to 100 Ω for the LED, 10 kΩ for the detector (R$ 1–2)
- Battery pack: 2 × AA, 3 V, or a 3 V coin-cell holder with care about current; battery only
- Pushbutton or simple switch, hookup wire, tape, black heat-shrink or black tape for light-tight joints
- Multimeter, ruler or tape measure, phone with light-meter app optional, notebook

## Estimated cost and time

R$ 30–75 if fibre must be bought, near zero if parts are on hand. About 60 to 90 minutes: building, coupling alignment, bend and length measurements, signalling test.

## Safety limits

Battery power only, 3 V. No mains wiring, no opened chargers or power supplies, nothing connected to the wall. LED light only: do not substitute a laser pointer for the LED, and do not look into any laser beam or its reflection; this project is designed to avoid lasers entirely because LED light is safe to view at these powers while a collimated laser beam is a retinal hazard, Topic 3. Keep LED current within rating with the series resistor; a hot LED means the resistor is too small or missing. Cut fibre ends with a sharp blade away from fingers. Keep batteries away from short circuits; a shorted AA pack gets hot.

## Steps

1. Cut a clean, flat fibre end with a sharp blade in one stroke. A rough or angled end scatters light and ruins coupling. Inspect against light; recut if cloudy.
2. Wire the LED in series with the 47 Ω to 100 Ω resistor and pushbutton across the 3 V battery. With a 2.0 V LED, current is about (3.0 − 2.0)/47 ≈ 21 mA. Confirm it lights brightly.
3. Butt the fibre end against the LED dome, centred, and tape or heat-shrink the joint light-tight. The far end of the fibre should glow red. Darken the room and look at the fibre side: a good fibre leaks little sideways; bright spots mark damage or tight bends.
4. Wire the phototransistor in series with the 10 kΩ resistor across the battery, and measure voltage across the resistor with the multimeter. Couple the fibre output end to the phototransistor face, light-tight. Record voltage with LED on and off.
5. Send signals: tap Morse or timed pulses while a partner reads detector voltage. Modulate faster by hand and find where pulses blur.
6. Bend test: wrap the fibre around a bottle, a mug, then a pen, same turns each. Record voltage at each radius.
7. Length test: compare received voltage for about 0.5 m and the full length, coupling as identical as possible. Convert the ratio to decibels, treating voltage as proportional to power.

## What to observe and record

Record battery voltage, resistors, LED colour, fibre length, detector voltage on and off per configuration, bend radius against voltage, and fastest readable signalling rate. Note coupling quality each time a joint is remade; its variation is itself a result.

## Expected results

Fibre attenuation over 5 m is 0.75 dB, so about 84% of guided power survives the fibre; coupling at both ends loses most of the rest. Detector voltage changing tenfold or more between off and on, for example 0.05 V dark to 1.5 V lit, is a good result. Bends above about 5 cm radius cost little; a pen, radius about 5 mm, should cut signal by half or more, with visible leakage. Length loss should be of order 1 dB, easily swamped by coupling differences. Hand signalling at a few pulses per second is easy; the phototransistor responds in microseconds, so your finger sets the rate. The gap to gigahertz rates is modulation electronics, not fibre physics.

## Troubleshooting

No light at far end: badly cut end, misaligned LED joint, or kink. Recut flat, centre the LED, straighten. Voltage barely changes: joints not light-tight, detector backwards, or ambient saturation. Black-tape the joints, check polarity. Signal unstable when touched: fix joints rigidly. LED dim or hot: resistor too large or too small. Bright leak at one spot: fibre damaged; cut that section out.

## Harder variation

Drive the LED with a transistor from a phone headphone output through a resistor, sending audio as modulated light; recover sound at the detector, battery powered only. Or build a two-way link, red one way and green the other: bench wavelength-division multiplexing. Or rotate the LED against the fibre end and record signal against angle, estimating numerical aperture.
