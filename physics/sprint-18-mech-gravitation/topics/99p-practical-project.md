# Practical Project — PHYS-018 Fly Your Own Orbits in Simulation

This project is optional and exists only for interest and embodiment: a chance to launch satellites with a keyboard and watch Kepler's laws emerge from one inverse-square force. It is not an assignment, it is not evaluated or graded, it does not unlock the next sprint, and nothing from it is fed back unless you voluntarily choose to discuss it.

## Goal

Write an orbit simulator — a satellite under Newtonian gravity, stepped in time — and use it to find circular speed, trace ellipses, verify Kepler's laws, and locate escape velocity. Finish by predicting an International Space Station pass over your town and going outside to look.

## Physics used

Universal gravitation, field g versus altitude, gravitational potential energy, circular orbits v = √(GM/r), Kepler's laws, elliptical orbit energy, escape velocity v = √(2GM/r), and the geostationary orbit.

## Materials

- Computer or phone running Python, or a spreadsheet with enough rows (R$ 0)
- Plotting: matplotlib if available, or spreadsheet scatter plot of x against y
- Phone with a satellite-tracking app or website access for ISS pass predictions, and a clear view of the sky
- Notebook for the experiment log: initial conditions, periods, energies

## Estimated cost and time

R$ 0. About 45 minutes writing and testing the simulator, 45 minutes of orbit experiments, and one evening trip outside for the ISS pass, whenever the next good one falls.

## Safety limits

Battery devices only; no live mains, and nothing here leaves the ground except your gaze. For the ISS observation, pick a safe, familiar spot away from traffic, tell someone where you are if you go out after dark, and do not stare at the Sun hunting for satellites — passes worth watching happen at dawn or dusk.

## Steps

1. Set up units: Earth mass 5.97 × 10²⁴ kg, G = 6.67 × 10⁻¹¹, start the satellite at r = 6,770 km from Earth's centre (about 400 km altitude, ISS-like) with tangential velocity. Step acceleration a = −GM/r² toward Earth, updating velocity and position with small time steps, or reuse Runge–Kutta from PHYS-012.
2. Find circular speed by trial: adjust tangential velocity until the orbit neither spirals in nor stretches out. Compare with √(GM/r).
3. Reduce velocity by 10, 20, and 30 percent and plot each orbit. Measure period, nearest and farthest distances, and check the path is an ellipse with Earth at a focus.
4. Test Kepler's second law: mark positions at equal time intervals along one ellipse and compute the swept triangular areas near perigee and apogee.
5. Test the third law: run circular orbits at three radii, record periods, and check T²/r³ is constant. Then find the radius where period equals 24 hours.
6. Raise velocity in steps until the satellite never returns. Record that threshold and compare with √2 times circular speed.
7. Look up the next bright ISS pass over your town, note its time, direction, and maximum elevation, then go out five minutes early and watch it cross.

## What to observe and record

Initial radius and velocity for every run, orbit shape, period, perigee and apogee, total energy (kinetic plus potential) over time as a check on your integrator, and the ISS pass details against what you actually saw. If energy drifts, your time step is too large; record the step size that fixes it.

## Expected results

At 400 km altitude, circular speed is about 7.67 km/s and the period about 92.5 minutes, matching the ISS. Cutting velocity 20 percent gives a clear ellipse with perigee dropping toward the atmosphere; cutting much more crashes the satellite into Earth, which your plot will show unambiguously. Equal-area checks should agree within a few percent, limited by your area approximation. T²/r³ should come out near 9.9 × 10⁻¹⁴ s²/m³ for every orbit. The 24-hour orbit sits at r ≈ 42,164 km from Earth's centre, about 35,786 km altitude, moving at 3.07 km/s: geostationary, derived by you. Escape velocity at ISS altitude is √2 × 7.67 ≈ 10.85 km/s; just below it, a huge ellipse; just above, departure forever. The ISS crosses as a steady bright point, far faster than any aircraft.

## Troubleshooting

Orbits spiralling or energy growing means the time step is too coarse for the closest approach; halve it, or switch to Runge–Kutta. A circular orbit that slowly precesses into a rosette is numerical error, not new physics. Satellite instantly flying off usually means units mixed: kilometres in one place, metres in another. No ISS seen: check the pass time zone, cloud cover, and that you faced the right direction; bright passes repeat every few weeks.

## Harder variation

Add the Moon as a second gravitating body and try to send your satellite around it and back, discovering how sensitive the trajectory is to launch velocity — the seed of chaos from a later sprint. Or compute tides: evaluate the Moon's gravitational pull difference across Earth's diameter in your simulator and connect that small differential to ocean bulges.
