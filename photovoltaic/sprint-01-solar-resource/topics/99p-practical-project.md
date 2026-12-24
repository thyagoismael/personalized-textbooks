# Practical Project — PV-001 Solar Resource and Sun Geometry

Optional, for interest only: not an assignment, not evaluated or graded, does not unlock the next sprint, and is not fed back unless discussed.

## Goal

Measure the Sun's altitude and azimuth through a day with a shadow stick, compare them with the formulas of Topics 2 and 4, and estimate irradiance variation with a small photovoltaic cell used as a light sensor.

## Physics used

Shadow length L = h/tan α; shadow direction opposite solar azimuth; sin α = sin φ sin δ + cos φ cos δ cos ω; hour angle advances 15° per hour from solar noon; a small cell's short-circuit current is approximately proportional to irradiance in its plane.

## Materials

A straight stick or rod about 0.5 m long fixed vertically on a flat board; ruler or tape; protractor or printed angle scale; compass (with magnetic declination noted if known); notebook; optional small solar cell or mini panel (a few volts), multimeter, and a low-value resistor. Estimated cost: R$0–30 if a board and ruler are at hand; a small cell and basic multimeter, if bought, roughly R$40–120. Time: about 30 minutes of setup plus five-minute observations each hour across one day, and 30 minutes of analysis.

## Estimated cost and time

R$0–120 depending on instruments already available; one day of intermittent observation.

## Safety limits

Low-voltage and battery-free work only: the small cell produces at most a few volts and tens of milliamps; no mains electricity, no connection to household wiring, no roof work, no climbing to reach a sunnier spot. Work from ground level or a balcony floor. Never look directly at the Sun to align anything; use shadows only. Stop if surfaces are hot enough to burn skin and handle the cell by its edges.

## Procedure

1. Fix the stick vertically on the board (check with a plumb line or spirit level) and mark its base. Level the board approximately and orient one edge toward true north as well as available references allow; record how north was determined.
2. Each hour from mid-morning to mid-afternoon, mark the shadow tip, and record clock time, shadow length and shadow direction relative to the north edge.
3. From each length compute altitude α = atan(h/L). From direction, solar azimuth = shadow azimuth − 180° (normalised to 0–360°).
4. Find solar noon as the time of shortest shadow; compare with clock noon and compute the longitude/equation-of-time offset implied.
5. Using latitude (from a map, to the nearest degree), date declination from the Topic 2 formula, and hour angle from solar time, predict α for each observation and tabulate predicted against measured.
6. Optional: lay the small cell flat beside the board, measure its short-circuit current with the multimeter each hour (brief connections only), and record current against computed cos θ_z. Repeat with the cell tilted toward the equator at about latitude angle and compare.

## What to observe and record

Times, shadow lengths and directions, computed altitude/azimuth, predicted altitude, cell current if measured, cloud conditions at each observation, and how north and level were established.

## Expected results

Altitude peaks at solar noon near 90° − |φ − δ| within a few degrees; measured and predicted altitudes agree within about 2–3° if the board is level and north is accurate; shadow azimuth rotates from west of north/south in the morning to the opposite side in the afternoon (hemisphere-dependent); cell current roughly tracks cos θ_z for the flat cell and is higher and flatter through midday for the tilted cell. Solar noon differs from clock noon by the longitude offset, up to tens of minutes.

## Troubleshooting

Shadow tip fuzzy: mark the centre of the penumbra; it widens with stick height. Altitudes systematically high or low: check stick verticality and board level. Azimuths rotated by a constant: magnetic declination or a misidentified north reference. Cell current near zero: check meter range and lead polarity; current saturating the meter: use a higher range. Cloud during an observation: record it and treat that point as diffuse-dominated, not as a geometry failure.

## Harder variation

Repeat near a solstice and an equinox and plot both sun paths as altitude against azimuth; then survey one real obstruction (a wall or tree) by its subtended altitude at several azimuths, overlay it on the sun-path plot, and estimate which hours it shades in each season.
