# Practical Project — PHYS-078 Mapping Curved Spacetime Numerically

Optional, for interest only: not an assignment, not evaluated or graded, does not unlock the next sprint, not fed back unless you discuss it.

## Goal

Build a small numerical laboratory for Schwarzschild geometry: compute clock rates, redshifts, light deflection, perihelion advance, and proper radial distances for real bodies, and plot how each effect scales. The output is a set of tables and graphs you can sanity-check against the numbers in the topics.

## Physics used

r_s = 2GM/c^{2}; hovering clock factor √(1 − r_s/r); surface redshift 1 + z = 1/√(1 − r_s/R); light deflection θ = 4GM/(bc^{2}); perihelion advance Δφ = 6πGM/(a(1 − e^{2})c^{2}); proper radial distance is the integral of dr/√(1 − r_s/r) between the chosen radii. Weak-field checks: clock-rate fraction GM/(Rc^{2}), height gain gh/c^{2}.

## Materials

Computer or phone with Python or a spreadsheet (R$ 0); notebook. Battery-powered device only; no other equipment.

## Estimated cost and time

R$ 0; 2–3 hours.

## Safety limits

None beyond ordinary screen use. No mains-powered apparatus is involved.

## Procedure

1. Tabulate r_s, r_s/R, surface clock factor, and surface redshift for Earth, the Sun, Jupiter, a white dwarf (1 solar mass, R = 6×10^{6} m), and a neutron star (1.4 solar masses, R = 12 km). Confirm the topic values: Earth r_s ≈ 8.9 mm, Sun ≈ 2.95 km, neutron-star z ≈ 0.24.
2. Plot the clock factor √(1 − r_s/r) against r/r_s from 1.01 to 100, using a logarithmic axis for r/r_s. Mark where the factor equals 0.5, 0.9, and 0.99, and check against the analytic values.
3. Numerically integrate proper radial distance from the neutron-star surface (12 km) to 24 km, 48 km, and 120 km, using small steps (for example Simpson's rule or a spreadsheet sum). Compare each with the coordinate difference and with the 13.8 km value for the first interval from Topic 4.
4. Compute perihelion advance per century for Mercury, Venus, Earth, and Mars from their a, e, and periods, and rank them. Then vary Mercury's a downward and find the a at which the advance reaches 1 degree per century, keeping e fixed.
5. Satellite clocks: for circular orbits at altitudes from 300 km to 40,000 km, compute the gravitational gain (GM/c^{2})(1/R_Earth − 1/r) and motional loss v^{2}/2c^{2} with v = √(GM/r), both in microseconds per day. Find the altitude where they cancel (about 3200 km) and verify the navigation-satellite net of about +38 microseconds per day at 20,200 km altitude.
6. Light deflection: tabulate θ in arcseconds for impact parameters from 1 to 100 solar radii, and find the impact parameter where θ = 1 milliarcsecond.

## Observe and record

Where each effect crosses from negligible to measurable; the cancellation altitude for satellite clocks; how proper distance excess grows near the neutron star; the ranking of planetary perihelion advances.

## Expected results

Clock factor 0.99 at r ≈ 50r_s; proper distance 12–24 km ≈ 13.8 km; Mercury 43, Venus about 8.6, Earth about 3.8, Mars about 1.4 arcseconds per century; clock cancellation near 3200 km altitude; θ = 1 milliarcsecond at about 8 astronomical units from the Sun.

## Troubleshooting

Clock factor above 1 or redshift negative: r_s and r units mixed (km versus m). Perihelion advance off by 206,265: radians not converted to arcseconds. Proper distance smaller than coordinate difference: integrand inverted. Satellite net negative at navigation altitude: gravitational and motional signs swapped.

## Harder variation

Integrate a light ray's path numerically in Schwarzschild geometry (orbit equation for u = 1/r with the relativistic term) for impact parameters near the photon sphere, and reproduce capture below about 2.6r_s and large deflections just above it. Compare the weak-field formula's failure as b approaches a few r_s.
