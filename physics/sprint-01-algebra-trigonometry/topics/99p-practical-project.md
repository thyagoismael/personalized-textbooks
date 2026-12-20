# Practical Project — PHYS-001 Measuring Tall Things with a Homemade Clinometer

This project is optional, for interest and embodiment only: a way to feel the trigonometry in your hands. It is not an assignment, is not evaluated or graded, does not unlock the next sprint, and is not fed back into your course unless you voluntarily discuss it.

## Goal

Build a clinometer (angle-measuring tool) and measure the height of three tall objects around town you cannot reach with a tape: a tree, a utility pole viewed from a safe distance, a water tank, or the roof ridge of a local shop. Produce a notebook page with a scaled sketch, raw numbers, and a height estimate with an honest uncertainty range for each.

## Physics used

Right-triangle trigonometry: height above your eye = distance × tan θ. Sine, cosine, and the unit circle as cross-checks on the same triangle. Similar triangles, which is why a shadow measurement works independently. Two-dimensional vectors when resolving a sloped distance into horizontal and vertical parts. Error propagation: near θ = 45°, a small angle error Δθ (in radians) changes the height by roughly distance × Δθ.

## Materials

- Plastic protractor from a papelaria, about R$ 3–6, or a printed one glued to cardboard, free.
- Drinking straw or empty pen tube as sighting tube, R$ 0–2.
- String (30 cm) and a small weight: nut, key, or fishing sinker, R$ 0–3, likely free at the shop.
- Tape measure, 5 m or longer; borrow from the shop, otherwise R$ 15–25.
- Notebook, pencil, phone as calculator and camera.
- Optional: metre stick or broom handle of known length for the shadow method.

## Estimated cost and time

Cost: R$ 0–10 borrowing the tape; at most about R$ 30 buying everything. Time: 30 minutes building, 1–2 hours measuring three objects, 30 minutes calculating and sketching. Work mornings or late afternoons.

## Safety limits

No electricity at all; nothing uses mains power or even a battery. Stay on the ground — never climb the tree, pole, or roof to check your answer, and never stand in the street for a better angle; measure from sidewalk or yard. Keep well away from overhead power lines and never raise a long pole or tape near them. Hat, sunscreen if you have it, and water: heat is the real hazard near the equator.

## Steps

1. Tape the straw along the protractor's flat edge. Tie the string through the centre hole and hang the weight. Sighting upward at angle θ, the string hangs vertical across the scale; convert the reading to elevation above horizontal (usually 90° minus the reading — verify against a known horizontal sight line).
2. Calibrate: sight a point at exactly eye height and confirm 0°. Then sight the top of a door you can tape directly, from a taped distance, and check the computed height against the tape. Fix any constant offset now.
3. For each object, tape the horizontal distance from where you stand to its base. Correct for any ground slope.
4. Sight the top and record three angle readings, not just the average. Compute height = eye height + distance × tan θ for each.
5. Cross-check one object by shadows, measured at the same moment: height = stick height × (object shadow ÷ stick shadow).
6. Draw each triangle to scale and measure the drawn height with a ruler as a third, graphical check.

## What to observe and record

Date, time, object, distance, eye height, all three angle readings, computed heights. Note string swing in wind. Photograph each setup. For shadows, record both lengths and the time; the sun moves noticeably in fifteen minutes.

## Expected results

A tree 12 m away sighted at θ = 38°: height above eye = 12 × tan 38° ≈ 9.4 m, plus eye height about 1.6 m gives roughly 11 m. Expect a single-storey roof ridge near 4–5 m, a utility pole near 9–11 m, a mature tree anywhere from 6 to 14 m. Readings scattering by ±1° change the height by roughly ±0.3 m at 12 m distance. The shadow method should agree within 5–10 percent; larger disagreement suggests sloped ground or shadow on a wall.

## Troubleshooting

Absurd heights usually mean the wrong scale or a forgotten 90° conversion; redo the door calibration. Wildly scattering readings: shield the string from wind with your body, let the weight settle, steady the straw against a fence post. If the base is unreachable behind a fence, measure to a point in line with the base and add the offset, or measure angles from two positions on the same line and solve the two equations for distance and height — a system of equations straight from this sprint.

## Harder variation

Measure one object from two distances and solve without taping to the base, as surveyors do across a road or river. Report the height as a range by recomputing with θ raised and lowered by your observed scatter, for example 10.7–11.3 m, instead of a pretend-exact number. Finally, measure a roof's pitch from the street and compute the roofing material a repair would need from the building's footprint.
