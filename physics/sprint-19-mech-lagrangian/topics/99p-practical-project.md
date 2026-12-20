# Practical Project — PHYS-019 Double Pendulum From One Lagrangian

This project is optional and exists only for interest and embodiment. It is not an assignment, it is not evaluated or graded, it does not unlock the next sprint, and nothing from it is fed back into later material unless you voluntarily choose to discuss it.

## Goal

Build a small double pendulum from two light strips and two masses, film it in slow motion, and compare it with a Python simulation whose equations come from a single Lagrangian. The product is a reusable simulator: change lengths, masses, and starting angles, and it predicts a real object on your table. Two angles, θ1 and θ2, describe the whole system, with no constraint forces to track.

## Physics used

For point masses m1 and m2 on massless rods of lengths L1 and L2, the Lagrangian is L = T − V. Applying the Euler–Lagrange equation to θ1 and θ2 gives two coupled second-order equations. Neither angle is cyclic, so neither conjugate momentum is conserved, but total energy E = T + V is, because L has no explicit time dependence. At small angles the system has two normal modes; at large angles it turns chaotic, previewing PHYS-024. Removing the second mass gives the single pendulum, period T ≈ 2π√(L/g) at small amplitude, growing measurably at large amplitude.

## Materials

- Two wood, aluminium, or stiff plastic strips, 25–40 cm, from offcuts at a local shop (R$0–10)
- Two equal masses of 50–150 g: large nuts, stacked washers, or fishing sinkers (R$5–15)
- Two small bolts with lock nuts as low-friction pivots (R$2–5)
- Clamp, shelf edge, or door frame as support; hand-drawn protractor backdrop (R$0–3)
- Phone with slow-motion video, tape measure, kitchen scale if available
- Computer with Python and matplotlib

## Estimated cost and time

About R$0–30 if the shop supplies offcuts and hardware. Allow 45 minutes to build, 30 minutes to film, and 60–90 minutes for the simulation, split across two evenings if preferred.

## Safety limits

Purely mechanical: no electricity at all, and no live mains. Keep masses small and below head height, clamp the support so it cannot topple, and keep fingers clear of pivot pinch points. Wear eye protection if you drill or cut the strips, cut away from your body, and film from the side so a swing cannot strike the phone.

## Steps

1. Drill a pivot hole near one end of each strip. Fix m1 at the end of strip 1, attach strip 2 there with a loose bolt so it rotates freely, and fix m2 at its far end. Measure L1 and L2 from pivot to mass centre; weigh both masses.
2. Validate the simple case first: lock or remove strip 2, release from 10°, 60°, and 120°, and time 20 swings each.
3. Derive the two equations of motion from L on paper, noting where the coupling terms in cos(θ1 − θ2) come from.
4. Implement them in Python as four first-order equations for θ1, θ2, and their angular velocities, integrated with Runge–Kutta steps of 0.001–0.005 s. Plot both angles against time and print total energy at start and end.
5. Release the real double pendulum from a documented start, for example θ1 = 90°, θ2 = 0°, both at rest, against the protractor backdrop. Film in slow motion.
6. Run the simulation from the same start and compare the first 2–3 seconds. Then run two simulations differing by 0.5° in θ1 and watch when they diverge.

## What to observe and record

Record lengths, masses, starting angles, and release quality for every trial. Note single-pendulum period versus amplitude, how long film and simulation agree, whether strip 2 ever loops over the top, and simulated energy drift over 30 s. Save one angle-versus-time plot and one film still per release.

## Expected results

A 0.30 m single pendulum has small-angle period near 1.10 s, about 1.17 s at 60° amplitude and 1.40 s at 120°, within a few percent. Simulated energy should stay constant to better than 0.1% over 30 s with a 0.002 s step; larger drift means a coding or step-size error. Real and simulated double pendulums should track for the first few swings, then separate through friction, imperfect release, and sensitivity. Two simulations 0.5° apart from a high-energy start typically diverge completely within 5–15 s.

## Troubleshooting

Out-of-plane twisting means pivots are not parallel or masses are off-centre; add washers to align everything in one plane. Motion dying in seconds means stiff pivots; loosen them and use heavier masses. An exploding simulation usually means a sign error in V or degrees used where radians belong. Immediate disagreement with film points to the release: a small push matters more than any parameter error.

## Harder variation

Add a third strip and mass, derive the three-angle Lagrangian, and test how quickly predictability collapses. Or let the first pivot slide on a horizontal rail, giving a cart–pendulum with a cyclic coordinate, and verify numerically that its conjugate momentum stays constant.
