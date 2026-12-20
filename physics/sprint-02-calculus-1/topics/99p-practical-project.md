# Practical Project — PHYS-002 Instantaneous Speed from Phone Video

This project is optional, for interest and embodiment only: a way to see a derivative as something measurable. It is not an assignment, is not evaluated or graded, does not unlock the next sprint, and is not fed back into your course unless you voluntarily discuss it.

## Goal

Film a ball rolling down a gentle ramp, extract its position at successive instants, and compute velocity as a derivative: first with finite differences, then by fitting a curve and differentiating it. You end with position, velocity, and acceleration graphs, and a direct feel for the limit definition — smaller time steps give noisier answers once measurement error takes over.

## Physics used

The derivative as rate of change and slope of a tangent line. Limits in action: average velocity over an interval approaching instantaneous velocity as the interval shrinks. Differentiation rules applied to a fitted quadratic x(t) = a t² + b t + c, giving v(t) = 2a t + b and constant acceleration 2a. Related rates when converting pixels in the video to metres on the ramp. Optimisation thinking when choosing the time step balancing truncation error against noise.

## Materials

- Phone, ideally with slow-motion video (120 or 240 fps; ordinary 30 fps works).
- Ramp: plank, shelf board, or PVC pipe halved lengthwise, propped on books. Free from home or shop.
- Ball: marble, tennis ball, or bearing ball, R$ 0–10.
- Tape measure or ruler; masking tape or chalk for marks every 20 cm, R$ 0–8.
- Spreadsheet or Python, free. Optional free video-analysis app, or pause and read timestamps frame by frame.

## Estimated cost and time

Cost: R$ 0–15 with household materials. Time: 30 minutes setting up, 20 minutes filming several runs, 1–2 hours extracting positions and computing derivatives.

## Safety limits

Battery-powered phone and gravity only; no mains electricity and no wiring. Keep the ramp low — a drop of 20–40 cm over a metre or two is plenty — and secure it so it cannot slide onto feet. A steel bearing ball is heavy: roll it, never throw it, keep it from toes and tile it could crack. Film in shade; mind the heat.

## Steps

1. Set the ramp at roughly 5–10° from horizontal. Mark distances every 20 cm and place a ruler in view for scale.
2. Position the phone side-on, perpendicular to the ramp, whole ramp in frame. Lock focus and exposure if possible. Film at least three runs, releasing the ball from rest without pushing.
3. Pick the best run. Record the ball's position at regular intervals — every frame in slow motion, every 2–3 frames at normal speed. Note the frame rate to convert steps to seconds.
4. Tabulate time t and position x. Compute average velocity Δx ÷ Δt between consecutive points, assigned to the midpoint time. Plot velocity against time.
5. Fit a quadratic x(t) = a t² + b t + c in a spreadsheet or Python, differentiate it, and overlay v(t) = 2a t + b on the finite-difference velocities.
6. Repeat the finite differences using every second point, then every fourth, and compare how the velocity curve changes with step size.

## What to observe and record

Ramp rise and run (or angle), frame rate, raw position table, fitted coefficients. Whether finite-difference velocities scatter around a straight line, as constant acceleration predicts. Where the ball wobbles or the ramp flexes, and whether those moments match outliers. Keep the original video as raw data.

## Expected results

At about 8° incline, a solid ball rolling without slipping accelerates near (5/7) g sin θ ≈ 0.98 m/s²: after 1.0 s it moves near 1.0 m/s and has travelled about 0.5 m. Fitted a should be near half the acceleration, 0.4–0.6 m/s², and b near zero if released from rest with t = 0 at release. Finite-difference velocities will zigzag around the smooth line by ±0.05–0.15 m/s, because a 2 mm position error divided by a 1/240 s step is a velocity error near 0.5 m/s. Larger steps visibly smooth the zigzag while slightly flattening real changes — the limit definition meeting measurement reality.

## Troubleshooting

Hard-to-read positions: dark ball on light ramp, diffuse light, tape marks behind the path rather than under it. Ball veering off: use the grooved PVC ramp or lower the angle. Acceleration far above prediction: check the true capture frame rate — slow-motion files are sometimes saved at 30 fps playback. If b is far from zero, your t = 0 is not the release instant; shift the time origin rather than forcing the fit.

## Harder variation

Differentiate twice to estimate acceleration and watch the noise explode; tame it with centred differences or a sliding smoothing window, and quantify how much smoothing you needed. Then film a ball tossed gently upward, fit the parabola, and find where the derivative is zero — the top of the flight — checking that up and down speeds at the same height match.
