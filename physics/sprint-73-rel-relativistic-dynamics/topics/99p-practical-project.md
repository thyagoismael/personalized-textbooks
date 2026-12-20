# Practical Project — PHYS-073 Relativistic Dynamics Simulator and Collision Calculator

Optional, for interest only: not an assignment, not evaluated or graded, does not unlock the next sprint, not fed back unless you discuss it.

## Goal

Build a small simulator/calculator that, for any particle and speed, returns γ, momentum, kinetic and total energy, and that analyses two-particle collisions: invariant mass, centre-of-momentum energy, and threshold beam energy for creating a chosen particle. Verify it against the worked examples in this sprint.

## Physics used

p = γmv, E = γmc², K = (γ − 1)mc², E² = (pc)² + (mc²)², β = pc/E. Invariant mass (Mc²)² = E_total² − (p_total c)². Fixed-target threshold from (Mc²)² = 2(mc²)² + 2E mc² for equal masses. Magnetic bending p = qBr, with p in GeV/c = 0.300 × B in tesla × r in metres.

## Materials

Computer or phone with Python or a spreadsheet (R$ 0); notebook for checks. No hardware, no voltages, nothing to buy.

## Estimated cost and time

R$ 0; 2–3 hours including verification.

## Safety limits

None beyond ordinary screen use. This is a simulation project: do not attempt to build any real accelerator, high-voltage supply, or vacuum tube device.

## Procedure

1. Implement functions gamma(beta), momentum, kinetic energy, and total energy, taking rest energy mc² in MeV as input. Test: electron at β = 0.8 must give γ = 1.667, p = 0.681 MeV/c, K = 0.341 MeV.
2. Tabulate or plot p/(mc) and K/(mc²) against β from 0 to 0.999. Mark where K = mc² (β = 0.866) and where Newtonian K is wrong by 10 percent and by a factor of two.
3. Add a collision module: input two particles (rest energies, total energies, angle between momenta), output total E, total p, invariant mass Mc², and kinetic energy available in the centre-of-momentum frame. Test: two 2.00 GeV protons head-on give Mc² = 4.00 GeV; one on a stationary proton gives 2.35 GeV.
4. Add a threshold calculator for fixed-target and collider geometry. Test: antiproton production threshold kinetic energy 5.63 GeV fixed-target; pion production 280 MeV.
5. Add a bending calculator p = qBr. Test: 7 TeV/c protons at 8.3 T give r ≈ 2810 m; 230 MeV therapy protons at 1.5 T give r ≈ 1.55 m.
6. Explore: how does available centre-of-momentum energy scale with beam energy in each geometry? Confirm the square-root penalty numerically over two decades of beam energy.

## Observe and record

Where Newtonian formulas diverge from relativistic ones; how invariant mass depends on collision angle; threshold energies versus product rest masses; bending radius versus momentum. Record the verification tests and any discrepancies found.

## Expected results

All test values above reproduced to rounding. Plots show momentum and kinetic energy diverging as β → 1 while β saturates. Collider geometry yields far more invariant mass than fixed target at equal beam energy, growing linearly rather than as a square root.

## Troubleshooting

β above 1 or K above pc: algebra or unit error, check MeV versus GeV. Invariant mass below the sum of rest masses for a physical system: sign error in E_total² − (p_total c)² or angle convention. Threshold below product rest energy: the fixed-target formula was probably applied to collider geometry or vice versa.

## Harder variation

Add decay kinematics: a particle of given mass decaying at rest into two products of given masses, returning product energies and momenta; verify with pion to two photons (67.5 MeV each) and charged pion to muon plus neutrino (muon total energy 109.8 MeV). Then boost the decay products to a moving parent frame and histogram photon energies for a γ = 2 neutral pion, checking the 18.1 to 252 MeV range from Topic 4.
