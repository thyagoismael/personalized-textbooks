# Practical Project — PHYS-050 Polarisation and Malus's Law with a Phone Screen

This project is optional, for interest and embodiment only. It is not an assignment, is not evaluated or graded, does not unlock the next sprint, and is not fed back unless you voluntarily discuss it.

## Goal

Use an LCD screen as a polarised light source and polarised sunglasses as analyser. Rotate the glasses, measure transmitted intensity with a phone light sensor, and test Malus's law I = I₀ cos² θ. You will also confirm screen light is already polarised, unlike sunlight or an LED flashlight — the same effect that makes polarised sunglasses cut glare on water and roads around town.

## Physics used

In an electromagnetic wave E and B oscillate perpendicular to each other and to travel, with E = c B and intensity given by the Poynting magnitude S = E B ÷ μ₀. Unpolarised light has E in all transverse directions; a polariser passes one component, halving intensity. A second polariser at angle θ passes E cos θ, so intensity follows I = I₀ cos² θ. LCD screens emit linearly polarised light because the display uses polarising films. Glancing reflection partially polarises light, favouring horizontal E, which is why polarised sunglasses suppress road and water glare.

## Materials

- Phone, tablet, or laptop LCD showing plain white at fixed brightness
- Polarised sunglasses (R$ 20–50 if buying; verify by rotating them before the screen — tinted glasses that never go dark are not polarised)
- Second phone with lux-meter app, or the same phone's light sensor if geometry allows
- Paper protractor, tape, cardboard stand, darkened room
- Optional LED flashlight and white paper as unpolarised comparison

## Estimated cost and time

R$ 0 if sunglasses and phones are in the house. About 45–60 minutes including darkening the room.

## Safety limits

No lasers needed or wanted — screen and LED flashlight only, never laser pointers, and never stare into any bright source at close range. No live mains work: chargers stay as manufactured, nothing opened or rewired. Sunglasses here are not protection for welding, grinding, or looking at the Sun; never look at the Sun through any part of this setup. Keep screen brightness moderate.

## Steps

1. Darken the room. Show full-screen white, fix brightness manually, disable auto-brightness on source and measuring phone.
2. Qualitative test: view the screen through the sunglasses, rotating slowly; note brightest and near-black angles. Repeat with flashlight light reflected off white paper, where rotation should change little.
3. Fix the measuring phone facing the screen about 20 cm away, immovable. Record lux with no lens in the path.
4. Mount one sunglass lens covering the sensor, protractor behind it, θ = 0 at maximum transmission.
5. Record lux at 0, 15, 30, 45, 60, 75, and 90 degrees, geometry unchanged. Subtract background lux measured with the screen covered.
6. Repeat sweeping the other direction, then at a second brightness.
7. Compare I ÷ I₀ with cos² θ in a table or plot. Then shine the flashlight off water or glossy tile at a glancing angle and rotate the lens to find the glare minimum.

## What to observe and record

Record raw lux, background, corrected intensity, angle, and I ÷ I₀ beside cos² θ. Note residual light at the crossed position; it measures polariser quality and stray light. Record the glare-minimum lens orientation and what it implies about reflected light's polarisation. Lux apps saturate and round, so ratios are the trustworthy quantity.

## Expected results

If I₀ is 400 lux after background subtraction, Malus's law predicts about 373 lux at 15 degrees, 300 at 30, 200 at 45, 100 at 60, 27 at 75, and near zero at 90. Real sunglasses should land within about 10 percent of these ratios except near 90 degrees, where imperfect polarisers and stray light leave a floor of 1–5 percent of I₀. Flashlight light through the lens should show almost no angle dependence beyond the fixed halving. Glare should minimise with the lens in its normal wearing orientation, confirming glancing reflection favours horizontally polarised E — the commercial reason these sunglasses exist.

## Troubleshooting

No blackout: sunglasses merely tinted, an OLED screen whose circular polariser behaves differently, or room light swamping the signal; try a laptop LCD in a darker room. Readings jump: auto-brightness still on, sensor partly shadowed by the frame, or slow app averaging — wait two seconds per point and shield stray light with cardboard. Ratios above cos² θ at large angles: background under-subtracted; remeasure it with screen covered. Maximum not at marked zero: lens axis offset from frame; redefine zero at observed maximum.

## Harder variation

Cross two lenses to darkness, then insert a third at 45 degrees between them: light returns, near one eighth of original intensity, because each polariser projects E onto a new axis — cos² θ applied twice, the three-polariser paradox. Measure it. Then stretch clear plastic wrap between crossed polarisers and watch colours from birefringence, linking polarisation to stress analysis in engineering and to rainbow patterns on phone screens through sunglasses.
