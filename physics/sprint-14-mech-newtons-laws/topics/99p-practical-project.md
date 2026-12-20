# Practical Project — PHYS-014 Friction Sled and Atwood Machine

This project is optional and exists only for interest and embodiment: a chance to feel Newton's laws as numbers — how hard surfaces grip, and how a hanging weight accelerates a system. It is not an assignment, it is not evaluated or graded, it does not unlock the next sprint, and nothing from it is fed back unless you voluntarily choose to discuss it.

## Goal

Pull a sled across surfaces with a luggage scale to measure friction coefficients, then rig it to a hanging mass over a pulley and check the acceleration against Newton's second law. The friction numbers are directly useful shop knowledge.

## Physics used

Inertia, second law in components, third-law pairs at rope and pulley, free-body diagrams, weight, normal force, tension, static versus kinetic friction (f = μN), and equilibrium when pull balances friction.

## Materials

- A wooden block or small crate as the sled, with a hook or eye screw (R$ 0–15 from shop offcuts)
- Luggage scale or spring scale reading to at least 20 kg (R$ 20–35; a kitchen scale plus known masses is the fallback)
- Known masses: water bottles (1 litre = 1 kg), gym plates, or weighed sand bags (R$ 0–10)
- A pulley — clothesline pulley, or a spool on a nail — plus string or thin rope (R$ 5–15)
- Surfaces to test: concrete floor, wood board, ceramic tile, sandpaper sheet
- Phone stopwatch or slow-motion video, tape measure, marker

## Estimated cost and time

R$ 25–50 if the scale and pulley must be bought; both stay useful. About 30 minutes building, 45 minutes of friction pulls, 30 minutes of Atwood runs.

## Safety limits

No electricity at all beyond the scale's battery; no live mains. Keep hanging masses below about 5 kg, low to the ground, with feet clear of the drop zone, and use string rated well above the load so nothing snaps and whips. Pull the sled away from your body, never toward your shins. Test surfaces away from stairs and doorways where a sliding sled could trip someone.

## Steps

1. Weigh the sled empty and loaded. Draw its free-body diagram before touching the scale: weight, normal force, pull, friction.
2. On the first surface, pull horizontally with the scale, increasing force slowly. Record the peak reading at the instant the sled breaks free: that is maximum static friction.
3. Keep pulling at slow constant speed and record the steady reading: kinetic friction. Repeat five times each, then compute μs and μk as friction force divided by weight.
4. Repeat on each surface, and again with double the load on one surface, checking whether friction doubles with normal force as the model claims.
5. Rig the pulley at a table edge: sled on the table, string over the pulley, hanging mass chosen so the system accelerates gently. Predict acceleration from a = (m hanging × g − μk × m sled × g) / (m hanging + m sled).
6. Release from rest, time the sled over a measured distance, compute a = 2d/t², and compare with prediction. Repeat with two other hanging masses.

## What to observe and record

Peak and steady scale readings per pull, loads, surfaces, distances and times for Atwood runs, and anything odd: jerky stick–slip motion, the sled veering, string rubbing the table edge. Keep raw readings, not just averages.

## Expected results

Typical coefficients: wood on wood μs ≈ 0.4–0.6, μk ≈ 0.3–0.5; wood on concrete μs ≈ 0.5–0.7; wood on glazed tile μs ≈ 0.3–0.45; rubber on concrete can exceed 0.8. A 10 kg sled on concrete should need roughly 50–70 N (5–7 kg on the scale) to break free and somewhat less to keep moving. Doubling the load should roughly double both forces while μ stays put, within about 15 percent. For the Atwood run, a 2 kg hanging mass pulling a 4 kg sled with μk = 0.3 predicts a ≈ (19.6 − 11.8) / 6 ≈ 1.3 m/s², covering 1 m in about 1.24 s. Measured acceleration landing within 10–20 percent of prediction, consistently low, usually indicts pulley friction and string mass.

## Troubleshooting

Scale readings swinging wildly mean you are accelerating the sled; pull slower and steadier, or film the scale in slow motion and read the peak from video. Sled tipping instead of sliding means the pull point is too high; attach the string low. Atwood acceleration far below prediction: check the string is horizontal, the pulley spins freely, and μk came from the same surface. System refusing to move means static friction wins; the inequality itself is a result, so record the threshold mass.

## Harder variation

Measure friction without a scale: tilt a board slowly until the sled slips, and use μs = tan θ at the slip angle, then compare with your pull values. Then drop light and dense balls of equal size and film the light one approaching terminal velocity.
