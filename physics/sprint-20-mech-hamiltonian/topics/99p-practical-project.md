# Practical Project — PHYS-020 Phase-Space Atlas of a Pendulum

This project is optional and exists only for interest and embodiment. It is not an assignment, it is not evaluated or graded, it does not unlock the next sprint, and nothing from it is fed back into later material unless you voluntarily choose to discuss it.

## Goal

Produce a printed phase-space atlas of the simple pendulum: one page showing libration orbits, the separatrix, and full rotations, each curve labelled by energy. Then check a real swing against it by extracting angle and angular velocity from slow-motion video. The sheet is a desk reference, and the method — turning a trajectory into a curve in (θ, p) space — transfers to oscillators, orbits, and statistical mechanics.

## Physics used

For a pendulum of length L and mass m, canonical momentum is p = mL²θ̇ and the Hamiltonian is H = p²/(2mL²) − mgL cos θ. Hamilton's equations give θ̇ = ∂H/∂p and ṗ = −∂H/∂θ. Since H is conserved, each trajectory is a constant-H contour. Below the separatrix energy E = +mgL the pendulum librates; above it, θ grows without bound and it rotates. Liouville's theorem says a cloud of nearby initial conditions preserves its phase-space area even as it stretches into a thin filament, which you will test numerically.

## Materials

- Computer with Python and matplotlib (R$0)
- One real pendulum, 0.40–0.60 m, compact mass 50–200 g (R$0–15)
- Protractor backdrop, tape measure, phone with slow-motion video
- Printer access for one A4 page, or graph paper and coloured pens (R$0–5)

## Estimated cost and time

About R$0–20, mostly nothing if you reuse the PHYS-019 pendulum. Allow 60 minutes for the atlas, 30 minutes to film and extract data, and 20 minutes to print and annotate.

## Safety limits

The simulation is risk-free. The real pendulum is mechanical only: no electricity, no live mains, small mass below head height, support clamped. Keep the real pendulum librating and let the simulation handle full rotations; never swing a loose mass on string overhead. Keep the phone out of the swing plane.

## Steps

1. Choose L = 0.50 m, m = 0.10 kg. In Python, plot contours of H(θ, p) for E/(mgL) = −0.9, −0.5, 0, 0.5, 0.9, 1.0, 1.2, and 2.0, with θ from −π to π.
2. Mark the stable fixed point (0, 0), the unstable points (±π, 0), and bold the separatrix. Add arrows: rightward in the upper half-plane, leftward in the lower.
3. Integrate Hamilton's equations for one libration and one rotation; confirm each trajectory lies on its energy contour and report energy drift over 60 s.
4. Test Liouville's theorem: start 200 points in a small disc near the separatrix, integrate 10–20 s, and estimate the cloud's area before and after by convex hull or grid count. Plot the stretched filament.
5. Film the real pendulum released from about 60°. Read θ from frames at regular intervals, estimate θ̇ by finite differences, compute p, and plot the points on the printed atlas.
6. Repeat after the swing decays to about 20°, and note how the points drift between contours as friction removes energy.

## What to observe and record

Record contour energies, measured period at large and small amplitude, and integrator energy drift. For the Liouville test, record initial and final cloud area and save the filament plot. For filmed swings, record release angle, frame rate, and how cleanly points sit on one contour. Friction should move the state steadily inward, spiralling toward the origin.

## Expected results

The separatrix passes through (±π, 0) and reaches maximum |p| at θ = 0, where p = ±2mL√(gL) ≈ ±0.22 kg·m²/s for the values above. A 0.50 m pendulum has small-angle period near 1.42 s, about 1.51 s at 60°. Energy drift with a 0.002 s Runge–Kutta step should stay below 0.01% over 60 s. Cloud area should be preserved within roughly 10–20% by a crude hull estimate, despite the filament shape. Measured points should hug one contour for several swings, then spiral slowly inward.

## Troubleshooting

Distorted contours usually mean p used mL instead of mL², or degrees instead of radians. A missing separatrix means your energy list skipped E = +mgL exactly. Noisy θ̇ calls for smoothing θ over three frames before differencing. A steadily growing cloud area means the integrator is adding energy; reduce the step before blaming Liouville.

## Harder variation

Build the atlas for a double-well potential, V(x) = −x²/2 + x⁴/4, and identify its separatrix and fixed points unaided. Or add weak periodic driving and plot a stroboscopic section — one point per drive period — to watch smooth contours dissolve into a chaotic sea near the separatrix.
