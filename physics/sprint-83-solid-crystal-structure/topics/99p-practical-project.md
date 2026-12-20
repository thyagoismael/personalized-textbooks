# Practical Project — PHYS-083 Packing, Crystals, and a Simulated Diffraction Pattern

Optional, for interest only: not an assignment, not evaluated or graded, does not unlock the next sprint, not fed back unless you discuss it.

## Goal

Connect the three faces of crystal structure with your hands and a spreadsheet: measure how efficiently spheres pack, grow a real crystal and measure its facet angles, and simulate the powder diffraction pattern of a cubic metal from Bragg's law and the systematic-absence rules. No X-rays are used or needed at any point.

## Physics used

Packing fractions: simple cubic π/6 ≈ 0.524, bcc π√3/8 ≈ 0.680, fcc/hcp π/(3√2) ≈ 0.740. Cubic spacings d_{hkl} = a/√(h^{2} + k^{2} + l^{2}); Bragg's law 2d sin θ = λ. Allowed reflections: fcc — h, k, l all even or all odd; bcc — h + k + l even; diamond — fcc rule plus (200)-type extinctions. Facet angles of a grown crystal reflect the angles between lattice planes, e.g. 54.74° between cubic (100) and (111), 70.53° between distinct {111} planes.

## Materials

About 50–200 identical spheres (marbles, ball bearings, or dried peas of uniform size), a rigid box or jar with a flat base, water and a measuring jug; table salt or alum (potassium alum, sold for pickling and water treatment) for crystal growing, a clean jar, thread, a spoon; ruler, protractor or phone angle app; computer or phone with a spreadsheet or Python. Battery-powered devices only.

## Estimated cost and time

Low cost — spheres and salt/alum are inexpensive household or hardware items; the rest is typically already at hand. Packing measurement: about 1 hour. Crystal growing: 20 minutes of setup, then days of waiting with brief daily checks. Simulation: 1 hour.

## Safety limits

**X-ray safety, explicit: do not attempt to generate X-rays at home.** No part of this project uses X-rays, and none should be improvised: do not open, modify, or power any X-ray tube, old television or monitor tube, or vacuum tube at high voltage in an attempt to produce X-rays. Home-made X-ray sources are a serious, invisible radiation hazard and are prohibited in this project; the diffraction part is a numerical simulation only, which is exactly how the pattern should be explored outside a licensed, shielded laboratory. Other limits: battery-powered devices only, no live mains wiring or mains-powered heating elements left unattended; dissolve salt or alum in warm (not boiling) water, handling hot water with ordinary kitchen care; do not eat or drink the crystal-growing solution or crystals, wash hands after handling alum, and keep solutions away from children and pets; marbles are a choking and slipping hazard — keep them contained and off the floor.

## Procedure

1. **Random versus ordered packing.** Fill the box with spheres poured in randomly, level the top, and measure the occupied volume (box base area × fill height, or by water displacement of the spheres plus the box volume). Compute the packing fraction: total sphere volume (count × (4/3)πr^{3}, with r measured from a row of ten spheres) divided by occupied volume. Random close packing should give about 0.60–0.64.
2. **Ordered packing.** Arrange a single close-packed layer (each sphere touching six neighbours), then stack further layers in the hollows, choosing ABC or ABAB stacking. Measure the packing fraction again; careful stacking approaches 0.74, clearly above the random value. Note where stacking faults — layers in the "wrong" hollow — occur, and how easily they form.
3. **Grow a crystal.** Dissolve salt or alum in warm water until no more dissolves, let it cool, and suspend a small seed crystal (or a roughened thread) in the clear saturated solution. Leave undisturbed for several days. Photograph the result and measure facet angles with a protractor on the photograph. Salt grows cubes ({100} facets, 90° angles); alum grows octahedra ({111} facets, with 70.53° between adjacent facet normals — measure the external angle carefully and convert).
4. **Simulate a powder pattern.** In a spreadsheet, for copper (fcc, a = 3.615 Å) and λ = 1.5406 Å, list all (hkl) with h^{2} + k^{2} + l^{2} up to 20, apply the fcc selection rule, compute d and 2θ for each allowed reflection, and plot intensity (use multiplicity as a crude intensity proxy) against 2θ. Repeat for iron (bcc, a = 2.866 Å) and silicon (diamond, a = 5.431 Å) with their rules.
5. Compare your simulated peak positions with the worked examples in Topic 6 (copper 43.3° and 50.4°; iron (110) at 44.7°; silicon (111) at 28.44°).

## Observe and record

Packing fractions for random and ordered arrangements, with uncertainties from sphere size variation; stacking sequence achieved and faults seen; crystal habit, facet angles, and growth time; simulated 2θ lists for the three materials and which reflections are absent in each.

## Expected results

Random packing ≈ 0.60–0.64; ordered close packing ≈ 0.70–0.74 (wall effects lower it in small boxes). Salt crystals show 90° cube facets; alum octahedra show the {111} geometry. Simulated patterns match Topic 6 values, with fcc missing (100) and (110), bcc missing (100) and (111), and silicon missing (200) — systematic absences made visible as gaps in your own table.

## Troubleshooting

Packing fraction above 0.74: sphere radius overestimated or box volume underestimated — remeasure r from a long row of spheres. Crystals will not grow: solution not saturated, or it cooled too fast and formed many small crystals instead of one — redissolve, cool slowly, add a seed, and disturb it less. Simulated peaks at wrong angles: check that θ in Bragg's law is measured from the plane, that the plotted angle is 2θ, and that a and λ are in the same units (both ångströms).

## Harder variation

Add structure-factor intensities to the simulation: compute |F_{hkl}|^{2} for NaCl with f(Cl^{−}) = 18 and f(Na^{+}) = 10, including the fall-off of f with sin θ/λ if you wish, and show the all-odd reflections weakened by the factor ((18 − 10)/(18 + 10))^{2} ≈ 0.082 relative to all-even ones. Then set f(Na^{+}) = 18 to simulate KCl and watch the pattern collapse to apparent simple cubic with half the lattice parameter.
