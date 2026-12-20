# Practical Project — PHYS-022 Turntable Centrifugal and Coriolis Bench

This project is optional and exists only for interest and embodiment. It is not an assignment, it is not evaluated or graded, it does not unlock the next sprint, and nothing from it is fed back into later material unless you voluntarily choose to discuss it.

## Goal

Build a hand-spun turntable and measure two fictitious forces directly: pendulum tilt in the rotating frame, and sideways deflection of a ball rolling across the disc. It turns the Coriolis term into something you can watch bend a trajectory that is straight in the room's frame.

## Physics used

In a frame rotating with angular velocity ω, a mass at radius r feels centrifugal acceleration ω²r outward, so a hanging pendulum tilts until tan θ = ω²r/g. A mass moving at velocity v in the rotating frame also feels Coriolis acceleration −2ω × v; a ball rolled straight across the disc in the inertial frame traces a curved path in disc coordinates. The Euler force appears only while ω changes, felt as a tangential tug during spin-up or braking. Earth is the same physics at ω = 7.3 × 10⁻⁵ rad/s, far too slow for this bench — which is why weather systems need hundreds of kilometres to show the effect.

## Materials

- Lazy-Susan or salvaged turntable bearing, or a board rotating on a central bolt with washers (R$10–35; ask at a local shop first)
- Round or square board, 40–50 cm across, plywood or MDF offcut (R$0–20)
- Chalk or marker to draw a grid and centre line (R$2–5)
- Small pendulum: 15 cm string, nut mass, light stand fixed to the board (R$0–5)
- Smooth ball: marble, ball bearing, or weighted table-tennis ball (R$2–10)
- Phone for slow-motion and overhead video, stopwatch, ruler, protractor

## Estimated cost and time

About R$15–60 depending on the bearing; near zero if the shop yields bearing and offcut. Allow 60 minutes to build and level, 45 minutes for tilt measurements, and 45 minutes for ball trials and video analysis.

## Safety limits

Hand power only: no motor, no electricity, no live mains. Keep rotation below about 2 revolutions per second, secure the pendulum stand and loose items so nothing flies off, and keep faces back from the disc edge. Clamp or weight the base so the bench cannot walk off the table. Eye protection when cutting or drilling; mind plywood splinters.

## Steps

1. Mount the board on the bearing, level it with card shims, and draw circles every 5 cm plus one bold diameter. Confirm it spins freely for at least 10 s from a gentle push.
2. Fix the pendulum stand so the mass hangs at r = 0.15 m, free to tilt radially, with a paper scale behind it marking vertical.
3. Spin steadily, count revolutions in 10 s to get ω, and photograph the tilt level with the mass. Repeat at three or four speeds, and at r = 0.10 m and 0.20 m if the stand allows.
4. Plot measured tan θ against ω²r/g; points should fall on a line of slope 1.
5. For Coriolis, spin steadily and roll the ball from rim toward centre along the bold diameter, aiming in the room's frame. Film from directly above with the phone fixed to a shelf, not rotating with the disc.
6. Repeat with opposite spin, and once with the table still. Sketch the ball's path relative to the rotating grid and estimate sideways deflection at the centre.

## What to observe and record

Record rotation rate, tilt, and radius per run; ball crossing time, spin direction, and centre-line deflection for three trials each way. Note table slowdown, since falling ω mixes in the Euler force. Save the overhead videos.

## Expected results

At 1 revolution per second, ω ≈ 6.28 rad/s, so at r = 0.15 m centrifugal acceleration is ω²r ≈ 5.9 m/s² and tilt should be about 31°. At half that speed expect roughly 8.5°, since tilt grows with ω². Agreement within about 15% is realistic given speed decay. The ball crossing 0.20 m at roughly 0.5 m/s takes about 0.4 s; Coriolis acceleration near 2ωv ≈ 6 m/s² at full spin should deflect it 3–8 cm at the centre, reversing sign with spin direction and near zero with the table still.

## Troubleshooting

A swinging pendulum means spin-up was too abrupt; go gradually, let transients die, and use a heavier mass. Tilt systematically below prediction means ω decayed between counting and photographing; count revolutions from the same video. A ball curving with the table still means the board is unlevel; shim until a resting ball stays put. A ball gripping and rotating with the disc calls for a smoother, heavier ball and cleaner surface.

## Harder variation

Mount the phone on the disc running a sensor app, and verify radial acceleration matches ω²r while the tangential channel spikes only during spin-up, isolating the Euler force. Or float a shallow water tray on the disc and check the surface profile follows z = ω²r²/(2g).
