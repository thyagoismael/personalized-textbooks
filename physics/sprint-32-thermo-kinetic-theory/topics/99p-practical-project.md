# Practical Project — PHYS-032 A Gas of Bouncing Particles, Simulated and Squeezed

This project is optional interest and embodiment only. It is not an assignment, is not evaluated or graded, does not unlock the next sprint, and is not fed back into your course unless you voluntarily discuss it.

## Goal

Simulate a gas of particles bouncing in a box in Python and measure pressure emerging from collisions, then squeeze real air in a syringe and test Boyle's law.

## Physics used

Kinetic theory says pressure is momentum delivered to walls by molecular collisions, temperature measures average molecular kinetic energy, and speeds follow the Maxwell–Boltzmann distribution rather than one common value. For air near 35 °C the root-mean-square molecular speed is about 515 m/s, yet diffusion is slow because the mean free path is only about 70 nanometres and molecules collide billions of times per second.

## Materials

- Computer or phone with Python; no extra libraries are required
- Large plastic syringe without a needle, 20–60 mL, from a pharmacy (R$3–10), plus its cap or a rubber stopper
- Kitchen scale, books or a water bottle as weights, ruler
- Optional: balloon, perfume or alcohol for a diffusion observation, notebook

## Estimated cost and time

R$0–10. About 90 minutes: 50 for the simulation, 30 for the syringe, 10 to compare.

## Safety limits

No needle, ever; buy a needle-free syringe and discard any needle separately and safely if one is included. Compressed air in a syringe is low pressure, but still point it away from eyes and never seal and heat it. No live mains work; this is battery devices and hand pressure only. If you use perfume or alcohol for diffusion, keep it away from flames and eyes, use a drop only, and ventilate the room.

## Steps

1. Simulation setup: place 100 point particles in a square box with random positions and velocities drawn from a bell-shaped distribution. Move them in small time steps and reflect velocity components at walls.
2. Measure pressure: accumulate the momentum delivered to one wall over a time interval, divide by wall length and time. Compare with the ideal-gas prediction from particle number, average kinetic energy, and box area.
3. Histogram the speeds after many steps and compare the shape with the Maxwell–Boltzmann curve. Check that the mean square speed, not the mean speed, tracks the temperature you set.
4. Double the particle number at the same temperature, then double the temperature at the same number, and record how measured pressure changes each time.
5. Syringe: draw in 40 mL of air, cap the tip firmly, and compress slowly to 30, 25, and 20 mL, holding each volume while a partner or a stack of books supplies force, or read force from a bathroom scale under the plunger. Record volume and extra force; pressure is atmospheric plus force over plunger area.
6. Plot pressure against 1/V. A straight line through the origin confirms Boyle's law at constant temperature. Compress fast once and feel the barrel warm slightly; wait and watch the volume creep as it cools.
7. Diffusion check: release one drop of perfume in a still room corner and time when it is first smelled 3 m away. Compare with the seconds a 500 m/s molecule would need if it travelled straight.

## What to observe and record

Record simulated pressure versus prediction for each change, the speed histogram shape, and the syringe volumes, forces, and computed pressures.

## Expected results

Simulated pressure should track the ideal-gas value within a few percent once averaged over enough collisions, with visible fluctuations when particle number is small. Doubling particle number or absolute temperature should each roughly double pressure. The speed histogram should peak below the root-mean-square speed, with a long fast tail. For the syringe, halving volume from 40 to 20 mL should roughly double absolute pressure, meaning about one extra atmosphere, which on a plunger of area 5 cm² needs roughly 50 N of extra force, like holding 5 kg. Perfume typically takes minutes, not milliseconds, to cross a room by diffusion alone.

## Troubleshooting

If simulated pressure is wildly noisy, average longer or add particles; pressure is a statistical quantity. If particles gain energy over time, your time step is too large or wall reflection is buggy; check that speed magnitude is preserved at each bounce. If syringe readings drift, the cap leaks or the air is still warm from compression; wait 30 seconds per point. If friction dominates force readings, lubricate the plunger seal with a drop of water and take readings while moving slowly both ways.

## Harder variation

Add particle–particle collisions to the simulation and watch an initially artificial speed distribution relax into Maxwell–Boltzmann form. Or estimate the mean free path and diffusion coefficient for air from kinetic theory and compare with your perfume timing. A practical extension: model a bicycle tyre or pressure cooker qualitatively, predicting pressure rise from a hot equatorial afternoon, without ever heating a sealed vessel yourself.
