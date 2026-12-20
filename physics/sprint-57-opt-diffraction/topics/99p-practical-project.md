# Practical Project — PHYS-057 CD Grating Spectrometer and Slit Measurement

This project is optional, for interest and embodiment only. It is not an assignment, is not evaluated or graded, does not unlock the next sprint, and is not fed back unless you voluntarily choose to discuss it.

## Goal

Build a cardboard CD-grating spectrometer that separates lamp spectra into lines or bands, calibrate it roughly with known colours, then measure a hair or slit width from its single-slit-style diffraction pattern using a laser pointer. Finish able to predict angles before you look, then check.

## Physics used

Grating maxima obey d sin θ = m λ. CD track spacing d ≈ 1.6 μm, so green λ = 532 nm gives first order near 19°, red λ = 650 nm near 24°. Single-slit minima obey a sin θ = m λ, central width W = 2 L λ ÷ a. Narrower obstacle, wider pattern. Resolution improves with illuminated grooves N and order m, R = m N, but slit width and alignment usually limit a cardboard build first.

## Materials

- Old CD or DVD, scissors, cardboard box or tube, black paper or paint (R$ 0–10)
- Foil or two straight card edges for entrance slit, tape, ruler, protractor (R$ 0–5)
- Phone camera, street lamp, LED lamp, fluorescent or sodium lamp if safely observable from distance
- Red laser pointer, battery powered, known wavelength if printed, often 650 nm (R$ 15–35 if bought; skip if unavailable)
- Hair taped across card frame, white wall or paper screen, tape measure

## Estimated cost and time

R$ 0–15 if CD, cardboard, and phone already exist; laser pointer extra. About 60 to 90 minutes: build, observe lamps, measure hair pattern.

## Safety limits

Battery only for laser pointer. No mains wiring, nothing opened or modified. Eye safety is absolute: never point laser at eyes, people, animals, vehicles, or reflective surfaces that can send beam back; never look into laser or stare at bright lamps through optics. Terminate beam on matte wall, keep beam below eye height, one person controls pointer. Never point any optics at the Sun. Lamps observed as manufactured, from normal distance, no opening fixtures.

## Steps

1. Cut entrance slit about 1 mm wide and 10 mm tall in cardboard. Line box interior black. Mount CD fragment opposite slit at about 45°, reflective side facing slit and viewing hole or phone camera position.
2. In dim room, aim slit at LED lamp. Move phone or eye position until rainbow band appears. Photograph spectrum. Repeat with fluorescent, sodium street lamp from safe distance, and phone flashlight. Label each: continuum, bands, or sharp lines.
3. Measure geometry: estimate incidence and viewing angles with protractor. Predict first-order angle for green 532 nm and red 650 nm with d = 1.6 μm. Compare ordering: red farther from zero order than green.
4. Narrow entrance slit with foil edges. Note lines sharpen, brightness falls. Widen slit, reverse. Record trade-off.
5. Hair measurement: tape single hair vertically across card frame. In dark room, shine laser through hair onto wall L = 1.5 m to 2.5 m away. Mark central maximum and first dark minima positions on paper taped to wall. Measure W, distance between first minima.
6. Compute hair thickness a = 2 L λ ÷ W. Repeat with second hair or known slit if available. Compare with typical hair 50 μm to 100 μm.

## What to observe and record

Record lamp type, spectrum sketch or photo, slit width estimate, angles, and which colours appear where. For hair: L, λ assumed, W in mm, computed a in μm, repeat trials. Note pattern orientation: hair vertical gives horizontal pattern spread.

## Expected results

CD first order: blue 450 nm near sin θ = 0.281, θ ≈ 16.3° from normal in simplified geometry; green 532 nm near 19.4°; red 650 nm near 24.0°. Real reflection geometry shifts absolute angles, colour ordering and spacing remain. LED gives broad continuum with blue peak and yellow-green hump. Sodium lamp gives dominant yellow near 589 nm, doublet usually merged in cardboard build. Fluorescent gives sharp mercury lines, green near 546 nm prominent, on phosphor continuum. Hair a = 70 μm, λ = 650 nm, L = 2.0 m: W = 2 × 2.0 × 650 × 10^-9 ÷ 70 × 10^-6 ≈ 37 mm. Easily measured with ruler. Thinner hair, wider W.

## Troubleshooting

No spectrum: CD angle wrong, slit too wide washing colours, room too bright. Darken, rotate CD slowly, narrow slit. Only white glare: you are seeing zero order; move viewing position away from mirror reflection direction. Lines blurry: slit wide, CD fragment bent, phone focus hunting; lock focus if possible, flatten fragment, narrow slit. Hair pattern invisible: beam misses hair, wall too close, room bright; align on card first, darken, increase L. Laser safety overrides curiosity at every step.

## Harder variation

Calibrate spectrometer with known lines: mercury green 546 nm and sodium 589 nm if sources available, fit pixel position to wavelength, then estimate unknown LED peak wavelength. Or compare CD d = 1.6 μm with DVD d = 0.74 μm: predict DVD first-order red angle near 61°, second order absent, verify ordering and missing order. Or measure slit width series, 0.05 mm to 0.30 mm foil slits, plot W versus 1 ÷ a, check straight line through origin with slope 2 L λ.
