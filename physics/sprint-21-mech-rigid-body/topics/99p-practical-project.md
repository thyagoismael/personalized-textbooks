# Practical Project — PHYS-021 Intermediate-Axis Flip and a Tool's Inertia

This project is optional and exists only for interest and embodiment. It is not an assignment, it is not evaluated or graded, it does not unlock the next sprint, and nothing from it is fed back into later material unless you voluntarily choose to discuss it.

## Goal

Demonstrate the intermediate-axis instability — the Dzhanibekov effect — with a book or taped block tossed gently over a bed, then measure the moment of inertia of a real tool, such as a hammer, with a bifilar pendulum. You gain direct evidence that torque-free rotation about the middle principal axis is unstable, plus a practical method for finding how hard any irregular object is to rotate: useful for handles, rotors, and anything you build or repair.

## Physics used

A rigid body has three principal moments, I1 < I2 < I3. Euler's equations for torque-free motion show rotation about the smallest and largest axes is stable, while rotation about the intermediate axis is unstable: a tiny wobble grows until the body flips. Angular momentum and rotational energy stay constant throughout; the flip is a rearrangement, not a loss. For measurement, a bifilar pendulum suspends the object from two parallel strings of length l separated by d. Small torsional oscillations have period T = 2π√(I l/(m g (d/2)²)), so timing T yields I about the vertical axis through the centre of mass.

## Materials

- Hardcover book, or wooden offcuts taped into a block with unequal sides, roughly 20 × 14 × 4 cm (R$0–10)
- Bright tape or stickers marking the faces differently (R$3–8)
- Bed, sofa, or cushions as landing surface; phone with slow-motion video
- Two strings or fishing lines, support bar across two chairs, ruler, kitchen scale, stopwatch (R$0–10)
- The tool to measure: hammer, wrench, or similar, 0.3–1.0 kg

## Estimated cost and time

About R$0–25, likely nothing beyond tape. Allow 30 minutes for tossing and filming, 45 minutes for the bifilar rig and timing, and 20 minutes for calculations.

## Safety limits

Mechanical only: no electricity and no live mains. Toss the book low, over a bed, away from face, lamps, and phone; never toss the hammer. Keep the suspended tool below knee height over a soft surface, check knots before each run, and keep feet out from under the load. Eye protection if you cut wood for the block.

## Steps

1. Mark the block's faces in three colours by size. Identify the principal axes: through the largest faces (largest I), through the smallest faces (smallest I), and the intermediate axis.
2. Toss gently upward with spin about the largest-I axis, catch, and note the clean spin. Repeat about the smallest-I axis. Film both in slow motion.
3. Spin about the intermediate axis with the same gentle toss, adding a slight deliberate wobble. Film several attempts.
4. Compare films frame by frame: which coloured face ends facing you, and how the rotation axis migrates through the body.
5. Build the bifilar pendulum: two vertical strings about 0.60 m long, separated by d = 0.20 m, from a rigid bar. Hang the hammer horizontally, strings symmetric about its centre of mass, found first by balancing it on an edge.
6. Twist about 10°, release without pushing, and time 20 torsional oscillations, three trials. Compute I. As a check, repeat with a rectangular block whose I = m(a² + b²)/12 you can compute from its dimensions.

## What to observe and record

Record which axes spun stably, which flipped, flips per toss, and flight time. For the bifilar runs, record string length, separation, mass, centre-of-mass position, and every timing trial. Put the check block's measured I beside its theoretical value; that agreement tells you how far to trust the hammer number.

## Expected results

Largest- and smallest-axis spins should look steady, the same face returning toward you. Intermediate-axis tosses should flip mid-flight, often once in a 0.6–0.9 s toss, faces swapping orientation with no torque applied. The check block should agree within about 5–10% if strings are vertical and twists small. A 0.5 kg hammer, 0.32 m long, should give I roughly 0.004–0.010 kg·m² about a vertical axis through its centre of mass, with period near 1–2 s for the geometry above.

## Troubleshooting

No flip usually means the sides are too similar, making I2 close to its neighbours; exaggerate proportions, for example 24 × 12 × 3 cm, and add a slight wobble. Chaotic-looking tosses mean throwing too hard or off-axis; lower the toss and spin more purely. Varying bifilar periods mean strings are not parallel or sideways swinging mixes in; let that die out and re-level the bar. Check-block error above 15% usually means d was mismeasured, since I depends on d².

## Harder variation

Simulate Euler's equations in Python for your block's three moments, reproduce the flip, and find how flip period depends on initial wobble. Or measure the hammer's I about an axis through its grip end and verify the parallel-axis theorem against your centre-of-mass value.
