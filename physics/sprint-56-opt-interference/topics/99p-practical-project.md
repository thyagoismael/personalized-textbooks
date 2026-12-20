# Practical Project — PHYS-056 Double-Slit Wavelength and Thin-Film Thickness

This project is optional, for interest and embodiment only. It is not an assignment, is not evaluated or graded, does not unlock the next sprint, and is not fed back unless you voluntarily choose to discuss it. Do it because measuring a wavelength with foil, a ruler, and an LED is a different kind of knowing than reading the formula.

## Goal

Build a double slit from foil, measure fringe spacing from a battery LED, and compute the LED wavelength with an error budget. Then observe thin-film colours in a soap film and estimate film thickness from the colour reflected. Two measurements, one principle: path difference in units of λ.

## Physics used

Double-slit bright fringes satisfy d sin θ = mλ, giving spacing Δy = λL ÷ d on a screen at distance L, so λ = dΔy ÷ L. Measuring many spacings and dividing cuts ruler error. Thin films with one phase flip reflect constructively when 2n_f t = (m + 1/2)λ, so a known reflected colour estimates thickness t. Coherence requires a small source: a pinhole before the slits for spatial coherence, and small path differences for the LED bandwidth.

## Materials

- Aluminium foil, two craft knives or razor blades, cutting mat, metal ruler (R$ 0–15 if not at home)
- Battery LED torch or LED with coin cell and resistor, red preferred (R$ 5–20)
- Cardboard, black paper or cloth for baffling, tape, white card as screen
- Pin for pinhole, soap solution with a little glycerine if available, wire loop or straw frame
- Tape measure, notebook, phone camera with fixed exposure if available
- Optional: cheap diffraction grating or slit slide from an optics kit, to compare d

## Estimated cost and time

R$ 0–35 using household items. About 60 to 90 minutes: 30 minutes building and aligning slits, 20 minutes measuring, 20 minutes soap films and calculations.

## Safety limits

Battery power only: LED torch or coin cell as manufactured. No live mains wiring, nothing opened or modified, no mains lamps with exposed parts. LED or flashlight preferred over any laser. If a laser pointer is the only source available, keep the beam below eye level, terminate it on a matte card, never stare into the beam or its specular reflection, and never aim it at people, animals, mirrors, or windows. Laser eye damage is fast and painless at first. Cut foil on a mat, blades away from fingers, and dispose of blade scraps wrapped. Keep soap solution away from the LED battery contacts.

## Steps

1. Tape foil flat over a 2 cm hole in cardboard. With two blades held together, or one blade against a straight edge twice, cut two parallel slits about 5 mm long. Aim for separation d near 0.2 to 0.4 mm. Measure d as well as you can with a ruler and magnifier, or photograph beside a ruler scale.
2. Pierce a pinhole in foil over a second card. Place LED, pinhole, double slit, and screen in line in a dim room, screen L = 1.0 to 1.5 m from slits. Baffle stray light with cardboard.
3. Adjust alignment until vertical fringes appear. Darken the room further if minima look grey; note visibility before and after.
4. Mark fringe positions on the screen card, or photograph with a ruler in frame at fixed exposure. Measure distance across 10 spacings, divide by 10 for Δy.
5. Compute λ = dΔy ÷ L. Repeat at a second L and check λ agrees. Build the error budget: ruler error on Δy, uncertainty in d, tape error in L. State which dominates.
6. Cover one slit and confirm fringes vanish. Widen the source by removing the pinhole card and confirm fringes wash out. Restore and note the coherence lesson in one sentence each.
7. Dip the wire loop in soap solution, hold vertically before a dark background lit by the LED or daylight from the side. Watch colour bands move as the film drains and black patches form at the top.
8. Pick a region reflecting a clear colour, estimate its λ, assume n_f = 1.33 and lowest visible order, and solve t from 2n_f t = (m + 1/2)λ. Record the assumed m and the resulting t range.

## What to observe and record

Record d, L, raw 10-spacing distance, Δy, computed λ both times, and the error budget. Note fringe visibility qualitatively, effect of covering one slit, and effect of removing the pinhole. For the film, record colours seen, where black formed, estimated λ and t, and how colours shifted when you tilted your viewpoint.

## Expected results

For a red LED near 630 nm, d = 0.30 mm, L = 1.20 m: Δy = 630 × 10⁻⁹ × 1.20 ÷ 0.30 × 10⁻³ = 2.5 mm. Ten spacings span 25 mm, measurable to about 0.5 mm, giving Δy to 2%. Slit separation d is usually the weak point: 0.30 ± 0.05 mm gives λ to about 17%, so expect 630 nm within roughly ±100 nm unless d is known better. That honest spread is the result. Soap film reflecting green near 530 nm at m = 1 gives t = 1.5 × 530 ÷ (2 × 1.33) = 299 nm. Black regions are far thinner, tens of nanometres. Colours blue-shift on tilting.

## Troubleshooting

No fringes: source too large, add or shrink pinhole; slits not parallel or foil torn, recut; room too bright, darken and baffle; LED too far off-axis, realign for symmetric illumination. Grey minima: background light first, then unequal slit illumination. Fringes too fine to measure: increase L or recut slits closer together. Soap film bursts instantly: add glycerine, reduce draughts, dip slowly. Colours absent: film too thick at first, wait for drainage, or lighting angle wrong, move light and eye so reflection reaches you.

## Harder variation

Replace the LED with white light through the pinhole and identify the white central fringe and coloured first orders; estimate red and blue wavelengths from their first-order positions. Or prop two glass plates with a hair, illuminate with the LED, count wedge fringes, and measure hair thickness from fringe count times λ ÷ 2, comparing with a micrometer if available.
