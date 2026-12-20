# Practical Project — PHYS-053 Measure Sunlight's Poynting Flux with a Water Calorimeter

This project is optional, for interest and embodiment only. It is not an assignment, is not evaluated or graded, does not unlock the next sprint, and is not fed back unless you voluntarily choose to discuss it.

## Goal

Build a solar calorimeter: a blackened can of known water mass and sun-facing area, insulated behind. From temperature rise over a timed interval, compute absorbed power and the Poynting flux S of sunlight over your town, then estimate field amplitudes and radiation pressure, and pair it with a dipole radiation-pattern sketch. The skill is energy accounting for solar heaters and panel sizing.

## Physics used

Field energy density is u = ½ ε₀ E² + B² ÷ (2 μ₀); energy flows as Poynting vector S = (E × B) ÷ μ₀, with S = c u for a plane wave. Midday sun near the equator delivers roughly 800–1100 W/m². Absorbed power P = α S A heats water as P = m c ΔT ÷ Δt, c = 4186 J/(kg·K), minus losses. Radiation pressure on a perfect absorber is p = S ÷ c, doubled for a reflector. A dipole radiates the same S in a donut pattern, zero along its axis.

## Materials

- Empty metal can, 350–500 mL, outside matte black paint or black tape (R$ 0–10)
- Scale or measuring cup, thermometer to 0.5 °C or better; cooking thermometer ideal (R$ 10–25)
- Cardboard or styrofoam insulation, clear plastic film cover against convection
- Ruler, phone timer, notebook; optional second unblackened control can
- Phone or computer for an optional dipole pattern sketch or free simulation

## Estimated cost and time

R$ 0–30. Thirty minutes to build, then 30–60 minutes of exposure with readings every 5 minutes.

## Safety limits

No electrical hazard and no mains anything; the source is the Sun. Never look directly at the Sun, and never use mirrors or lenses to concentrate sunlight onto the can, skin, or eyes — plain sun only, which still makes the black can uncomfortable to hold. Wait in shade between readings, wear a hat, drink water; equatorial midday heat is the real risk.

## Steps

1. Measure can diameter and height. Choose one orientation facing the Sun squarely and compute projected area A: diameter × height for the side, or the circular top. Keep it fixed.
2. Blacken the sun face, insulate the rest, add measured water, say 0.300 kg, fit the film cover, record shade starting temperature.
3. Aim the black face perpendicular to the rays. Record temperature every 5 minutes for at least 30 minutes, stirring gently before readings without shading the can long.
4. Run the unblackened control can alongside if you have one, same water mass and schedule.
5. Plot temperature against time; take ΔT ÷ Δt from the early near-linear slope, before losses grow.
6. Compute P = m c ΔT ÷ Δt and S absorbed = P ÷ A; divide by absorptivity α ≈ 0.9 to estimate incident S.
7. From S compute E RMS via S = c ε₀ E RMS², B RMS = E RMS ÷ c, u = S ÷ c, and p = S ÷ c. Compare p with atmospheric pressure.
8. Sketch a half-wave dipole pattern, marking where S is maximum and zero, and note how your calorimeter absorbs what an antenna launches or receives.

## What to observe and record

Record date, time, cloud, dimensions, A, water mass, and full temperature tables for both cans. Record computed P, S, E RMS, B RMS, u, and p with units. Note where the curve plateaus as losses catch up.

## Expected results

With A = 0.010 m², m = 0.300 kg, S ≈ 1000 W/m², α ≈ 0.9, absorbed power is about 9 W, giving ΔT ÷ Δt ≈ 9 ÷ 1256 ≈ 0.0072 K/s, roughly 0.43 °C per minute or 13 °C in 30 minutes before losses. Realistically expect 6–10 °C and inferred S of 500–900 W/m² uncorrected. The control can should warm far less. From S = 1000 W/m²: E RMS ≈ 610 V/m, B RMS ≈ 2.0 μT, u ≈ 3.3 μJ/m³, p ≈ 3.3 μPa, some thirty billion times below atmospheric pressure — exactly the momentum the sprint derives.

## Troubleshooting

Barely warming: can not square to the Sun, shiny surface reflecting flux, too much water, or unnoticed thin cloud; re-aim, re-blacken, retry near midday. Faster than predicted: area underestimated, mass overestimated, or thermometer touching hot metal rather than sitting in water. Early plateau: losses dominate; improve insulation and cover, use only the early slope. Control warming almost as much: ambient air heating both; shade sides better and compare the difference. Jumpy readings: stir and let the thermometer equilibrate.

## Harder variation

Repeat at several times of day and test S against solar elevation for a cosine law through the atmosphere. Add a foil-faced reflective can: it should warm least, while its radiation pressure would be double the black can's — absorption and momentum transfer trade off. Finally size a real system: collector area at your measured S and 50 percent efficiency to heat 100 litres by 20 °C in four hours, and what that means for a house near the equator.
