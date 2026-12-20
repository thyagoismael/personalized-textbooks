# Practical Project — PHYS-093 Break a Simulation, Then Fix It

Optional, for interest only: not an assignment, not evaluated or graded, does not unlock the next sprint, not fed back unless you discuss it.

## Goal

Integrate a harmonic oscillator and a diffusing temperature profile with deliberately poor choices, watch each failure mode appear, then repair it and verify convergence quantitatively.

## Physics used

Oscillator x′′ = −x: explicit Euler multiplies amplitude by √(1 + h²) per step; Verlet bounds energy error. Heat equation ∂u/∂t = α ∂²u/∂x²: FTCS stable only for r = αΔt/Δx² ≤ 1/2; checkerboard mode amplifies by (1 − 4r) per step.

## Materials

A battery-powered computer or phone with Python (standard library is enough; a plotting library is convenient but optional) and a notebook. No mains-powered equipment, no purchases.

## Estimated cost and time

No cost; 1–2 hours.

## Safety limits

None beyond ordinary screen use. Work on battery power if away from a desk; save code frequently.

## Procedure

1. Oscillator, explicit Euler, h = 0.1, x = 1, v = 0, 628 steps. Record amplitude and energy at the end; compare with the predicted growth factor (1 + h²) raised to half the step count.
2. Repeat with symplectic Euler (velocity first) and velocity Verlet at the same h. Compare final energies and phase-space behaviour (print x, v every 63 steps, or plot v against x).
3. Heat profile: 41 grid points, u = sin(πx), zero boundaries, α = 0.1. Run FTCS at r = 0.4 to t = 0.1 and compare the centre value with the exact 0.90602.
4. Repeat at r = 0.6 and print the maximum absolute value every 5 steps. Watch grid-scale zigzag grow; compare growth with |1 − 4r| per step.
5. Convergence study: r = 0.4 on 11, 21, 41, 81 points to t = 0.1. Tabulate maximum error against the exact solution and check the error ratio per refinement.
6. Optional: upwind-adect a Gaussian pulse at C = 0.5 and C = 0.95; compare peak heights and relate to numerical diffusion (aΔx/2)(1 − C).

## Observe and record

Final energies per integrator; centre temperature versus exact; blow-up growth rate; error table and observed order; pulse peak heights.

## Expected results

Euler energy grows from 0.5 to roughly 259 after 628 steps at h = 0.1; symplectic Euler and Verlet stay near 0.5. FTCS at r = 0.4 gives centre value about 0.90595 on 41 points; at r = 0.6 the solution explodes in checkerboard oscillations. Errors fall by about a factor of four per refinement once the grid is fine enough.

## Troubleshooting

Oscillator not growing: check both updates use old values (simultaneous assignment). Heat scheme stable at r = 0.6: check the update uses only old neighbour values, not in-place updated ones. Errors not quartering: check Δt scales with Δx² at fixed r and the comparison time is identical.

## Harder variation

Implement RK4 for the oscillator and measure energy drift over 100,000 steps against Verlet at the same h; then implement Crank–Nicolson or an implicit heat step and run stably at r = 5, noting any oscillations with rough initial data.
