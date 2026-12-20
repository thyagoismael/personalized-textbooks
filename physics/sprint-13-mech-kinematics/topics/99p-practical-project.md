# Practical Project — PHYS-013 Film a Falling Ball, Measure g

This project is optional and exists only for interest and embodiment: a chance to turn your phone into a physics instrument and pull a fundamental constant out of a video. It is not an assignment, it is not evaluated or graded, it does not unlock the next sprint, and nothing from it is fed back unless you voluntarily choose to discuss it.

## Goal

Film a ball in free fall against a measured background in slow motion, extract its position frame by frame, and fit the motion to get the acceleration due to local gravity. Then check that a launched ball's horizontal and vertical motions are independent.

## Physics used

Position, displacement, and average velocity; instantaneous velocity and acceleration as derivatives, estimated from finite differences between frames; constant-acceleration motion, y = y₀ + v₀t + ½at²; free fall; vector kinematics in two dimensions; projectile motion with independent components; and relative motion if you film from a moving phone in the harder variation.

## Materials

- Phone with slow-motion video, ideally 240 frames per second (R$ 0)
- A dense ball that falls cleanly: tennis ball, rubber ball, or a metal nut taped inside a small container (R$ 0–15)
- Tape measure and masking tape to mark a vertical scale on a wall, every 20 cm over about 2.5 m (R$ 5–10 if tape is lacking)
- A table or shelf edge to launch the ball horizontally for the projectile part, plus a cushion or box of cloth to catch it
- Computer or phone spreadsheet for the fit; free video apps can step frame by frame

## Estimated cost and time

R$ 0–15. About 20 minutes marking the scale and framing the shot, 20 minutes filming drops and launches, and 45 minutes extracting positions and fitting.

## Safety limits

Battery devices only; no live mains. Drops are from about 2–2.5 m, ball landing on cushion or soft ground, nobody underneath, nothing breakable in the landing zone. Do not stand on chairs or tables to gain height; reach up and release, or drop beside a stairwell while standing safely on a landing.

## Steps

1. Tape the vertical scale to a wall, marks every 20 cm, labelled. Position the phone on a stack of books or a tripod, side-on, so the whole fall and scale fill the frame with minimal distortion.
2. Hold the ball at the top mark, release from rest without pushing, and film in slow motion. Repeat five times; keep the cleanest two or three takes.
3. Step through a take frame by frame. Every few frames, record time (frame number divided by frame rate) and the ball centre's height against the scale.
4. Fit y = y₀ + v₀t + ½at² to the points in a spreadsheet. The fitted a is your measured g; v₀ should come out near zero.
5. Compute velocity between successive points and plot it against time. The slope should be constant and equal to the same g, a second route to the number.
6. Roll the ball off a table edge horizontally, film it, and extract x and y separately. Fit x against t (expect a straight line) and y against t (expect the same parabola as free fall). Predict the landing point from table height and horizontal speed, then check where it actually lands.

## What to observe and record

Frame rate, release height, the position–time table for each take, fitted coefficients, and landing distance for launches. Note any take where the ball was pushed, spun, or drifted toward the camera, and exclude it openly. Reading error is your main uncertainty.

## Expected results

A fall of 2.0 m takes √(2 × 2.0 / 9.8) ≈ 0.64 s, which at 240 frames per second is about 153 frames — plenty of points. Expect fitted g between about 9.3 and 10.3 m/s² on a first attempt, tightening toward 9.78 m/s² (the value near the equator at that latitude and altitude is slightly below 9.81) as your position reading improves. The velocity plot should be straight within reading noise. For the launch, a ball leaving a 0.9 m table at 2 m/s should land about 0.86 m out, after 0.43 s, and its vertical fit should return the same g as the drop.

## Troubleshooting

Blurry ball positions mean more light and a shorter exposure: film outdoors in shade or near a bright window, since slow motion starves the sensor. A fitted v₀ far from zero means you pushed the ball or started timing late. Curved velocity plots suggest the ball fell toward or away from the camera, shrinking its apparent scale. If g comes out near 4.9, you forgot the factor ½: the quadratic coefficient is ½a, not a.

## Harder variation

Film the same drop from a phone moving horizontally at steady speed — walking pace past the wall works — and verify that the ball traces a parabola in your moving frame while falling straight in the wall's frame: relative motion made visible.
