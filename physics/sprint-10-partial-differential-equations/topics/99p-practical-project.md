# Practical Project — PHYS-010 Heat Spreading Along a Metal Bar

This project is optional and exists only for interest and embodiment: a chance to watch a partial differential equation happen in your hands. It is not an assignment, it is not evaluated or graded, it does not unlock the next sprint, and nothing from it is fed back unless you voluntarily choose to discuss it.

## Goal

Heat one end of a metal bar, record how temperature spreads along it, and compare the real profile against a finite-difference simulation of the heat equation that you build in a spreadsheet or a few lines of Python. You will see why a PDE needs initial and boundary conditions before it predicts anything.

## Physics used

The one-dimensional heat equation, ∂T/∂t = α ∂²T/∂x², where α is the metal's thermal diffusivity. Classification (this PDE is parabolic), initial conditions (bar starts at room temperature), boundary conditions (one end held near hot-water temperature, the rest losing heat to air), and separation-of-variables intuition: sharp temperature steps smooth out fastest. The simulation replaces derivatives with differences: each segment's new temperature is its old one plus a fraction r of the gap between its neighbours' average and itself.

## Materials

- Metal bar or thick rod, 40–60 cm: aluminium profile, copper pipe, or steel rebar offcut from a local shop (R$ 0–25 at a scrap yard)
- Three or four cheap digital probe thermometers, kitchen type (R$ 15–25 each; one works if you move it, four is far better)
- Pot or mug of hot water, electrical tape or zip ties, marker, ruler
- Phone for timing; computer with spreadsheet or Python

Alternative: an infrared thermometer if someone owns one, but wrap each measurement point in black tape first, since shiny metal reads badly.

## Estimated cost and time

R$ 0–60, mostly thermometers that stay useful later. About 30 minutes setup, 30 minutes recording, 45–60 minutes simulating. One afternoon.

## Safety limits

Battery devices only, no live mains anywhere in this project. The hazards are heat and water: keep water below about 80 °C, never boiling, treat the heated end as a burn risk throughout, keep the pot stable and away from the table edge, and dry your hands before touching phone or computer. No flame heating; controlled hot water is the boundary condition, and that control is the point.

## Steps

1. Mark points every 10 cm along the bar. Tape a probe flat against the metal at each point, tape over it, so it reads the bar and not the air.
2. Record room temperature and all starting readings. That is your initial condition; write it down first.
3. Rest one end of the bar in hot water, bar roughly horizontal, probes dry. Measure the water temperature.
4. Record all probes and the water every 30 seconds for five minutes, then every minute for twenty more.
5. Build the simulation: segments of 2 cm, all starting at room temperature, first segment held at water temperature, updated by the neighbour-averaging rule. Keep r below 0.5 or the simulation oscillates and explodes — that instability is itself a lesson.
6. Plot measured versus simulated temperature against position at three or four times. Adjust α until the curves roughly agree, and note the value.

## What to observe and record

The delay before each probe starts rising, the profile's shape (steep near the hot end early, flattening later), the slow creep at the far end, and whether the water itself cools. Keep a table of time, water temperature, and probe readings, plus one photo of the setup with the ruler visible.

## Expected results

Thermal diffusivity α is about 97 × 10⁻⁶ m²/s for aluminium, 111 × 10⁻⁶ for copper, and only about 12 × 10⁻⁶ for steel, so a steel bar responds roughly eight times slower. With water at 75 °C and room at 30 °C, an aluminium bar's probe 10 cm from the water should rise clearly within about a minute and reach roughly 55–65 °C after ten minutes, while the probe at 40 cm reaches only about 35–45 °C, held down by heat lost to the air. Your fitted α will likely come out below the textbook value because the simulation ignores surface losses. That gap is the ideal PDE meeting the physical system.

## Troubleshooting

If all probes rise together instantly, they are reading steam, not metal: re-tape them flat and shield them from vapour. If nothing rises, check probe contact and that the bar end is truly submerged. If the simulation zigzags wildly, halve the time step. Readings jittering by a degree are normal cheap-thermometer noise; average neighbours instead of chasing digits.

## Harder variation

Add the missing physics: a heat-loss term per segment, proportional to its excess temperature above room air, fit that coefficient as a second parameter, and check the far-end prediction. Or pull the bar out of the water at minute fifteen and predict the profile's relaxation before looking at the data.
