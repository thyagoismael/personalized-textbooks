# Topic 5 — Row Spacing and Self-Shading

Tilted rows shade the rows behind them when the sun is low. Row spacing design chooses the pitch — distance between corresponding points of adjacent rows — so that shading is absent during stated hours on stated dates, or so that the accepted shading loss is quantified. Spacing is where tilt, latitude, land area and energy meet: wider spacing wastes area, narrower spacing wastes energy, and the optimum depends on whether area or modules are the scarce resource.

The geometry is a right triangle. A row of sloped width W tilted at angle beta has top-edge height h = W × sin(beta) above its base, and horizontal footprint W × cos(beta). The shadow cast by the top edge, when the sun's profile angle (the sun's elevation projected into the vertical plane perpendicular to the rows) is alpha, extends horizontally by h / tan(alpha) from below the top edge. To avoid shading the next row's base, pitch P must satisfy:

P = W × cos(beta) + W × sin(beta) / tan(alpha)

Take W = 2.2 m (a row one module tall in landscape, roughly), beta = 20°. Footprint = 2.2 × 0.940 = 2.07 m; height = 2.2 × 0.342 = 0.75 m. Design for no shading at profile angle 25° (a mid-morning winter condition at mid-latitude, illustratively): shadow run = 0.75 / tan(25°) = 0.75 / 0.466 = 1.61 m. Pitch = 2.07 + 1.61 = 3.68 m. Ground coverage ratio = footprint/pitch... more precisely module sloped width projected: coverage = W × cos(beta) / P = 2.07/3.68 = 0.56, or module area per ground area = W/P = 2.2/3.68 = 0.60. Definitions vary; state which is used. Earlier topics used module area divided by roof/land area, here 0.60 before access paths and setbacks, consistent with the 0.4–0.5 practical figures after those allowances.

Choosing the design condition is an economic decision disguised as geometry. Demanding no shading at 09:00 on the winter solstice — the lowest sun of the year — forces very wide pitch to protect a few low-energy hours. Accepting shading before 10:00 in midwinter loses perhaps 1–3% annual energy and saves substantial area. The standard approach states a shading window, for example no row shading between 09:00 and 15:00 solar time on the winter solstice, computes pitch from the profile angle at 09:00 on that date, and accepts losses outside the window as small. Profile angle combines solar elevation and azimuth relative to the row direction; at 09:00 the sun is well east of the row normal, which raises the profile angle and shortens shadows compared with noon elevation alone. Using noon elevation for a morning condition overestimates required pitch.

Partial shading loss is worse than the shaded area fraction suggests, for the electrical reasons from earlier sprints: a shadow strip across the bottom of a row can disable substrings through bypass diodes, costing a third of a module's output for a few percent of area shaded, depending on module internal layout and orientation (portrait versus landscape changes which substrings the shadow crosses). Landscape orientation often tolerates bottom-edge row shading better because substrings run horizontally. Module-level electronics reduce the penalty but do not repeal geometry. The design therefore treats row shading as an energy loss to be budgeted (PV-015, Topic 2 shading factor), not merely an area fraction.

Area-limited versus module-limited optimisation follows. On a large ground site with cheap land, wide pitch and optimal tilt maximise energy per module. On a constrained flat roof, narrower pitch with lower tilt fits more modules; total energy can rise even as per-module yield falls, as Topic 4 showed. The objective function must be stated: maximise kWh per module, per square metre, per real invested, or meet a stated load within stated area. Different objectives give different pitches, all "correct".

East–west row layouts are the extreme of area optimisation: rows tilted alternately east and west in a shallow sawtooth, pitch barely more than footprint, coverage ratio up to about 0.8–0.9, per-module yield perhaps 10–15% below equator-facing optimal, but total energy per roof area often higher, wind load lower, and daily profile flatter. For area-limited flat roofs this is frequently the best design, and its self-shading is brief because tilts are shallow (typically 10–15°).

Drainage, access and maintenance complete spacing design. Rows need gaps for a person to reach modules, clean them and replace one without dismantling neighbours; flat-roof rows must not dam water flow to drains; ground rows need vegetation control beneath. A pitch computed purely from shadow geometry that leaves no access will be regretted at the first module failure. Practical pitch is the maximum of shading pitch, access pitch and drainage requirements.

Shading loss estimation can be refined beyond the protected-window rule by hourly simulation: sun position, row geometry and module electrical layout produce an annual shading factor for each candidate pitch. The simulation typically shows loss rising slowly as pitch narrows, then sharply once shading reaches into late morning winter hours, because substring disabling multiplies area loss. That knee in the curve is the economic pitch for area-limited roofs. Simulation also reveals asymmetry: morning shading from rows interacts with eastern obstructions, so the worst hour may not be the symmetric design hour. Owners need not run simulations; they should expect the designer to state the shading window or simulated loss behind the layout, rather than presenting pitch as a habit. A layout drawing with pitch, tilt, protected window and estimated shading factor is a design; rows placed by eye are a guess with modules attached.

> **Misconception:** "Space rows so they never shade each other." Never is unaffordable: at sunrise the sun is on the horizon and shadows are infinite. Spacing design protects a stated window of valuable hours and budgets the small loss outside it. Demanding zero shading at all times wastes area protecting negligible energy; ignoring shading entirely lets a shadow strip disable substrings through the best winter hours. The design states its window.

## Worked examples

**Example 1 — Pitch calculation.** W = 2.3 m, beta = 25°, design profile angle 28°. Footprint = 2.3 × cos25° = 2.08 m. Height = 2.3 × sin25° = 0.97 m. Shadow run = 0.97 / tan28° = 0.97 / 0.532 = 1.83 m. Pitch = 3.91 m. Module-area coverage = W/P = 2.3/3.91 = 0.59 before access allowances.

**Example 2 — Lower tilt, tighter pitch.** Same row at beta = 12°: footprint = 2.3 × 0.978 = 2.25 m; height = 2.3 × 0.208 = 0.48 m; shadow run at 28° = 0.90 m; pitch = 3.15 m; coverage = 2.3/3.15 = 0.73. Per-module yield falls perhaps 4%, modules per area rise 0.73/0.59 = 24%. On an area-limited roof, total energy rises about 19%.

**Example 3 — Shading window cost.** Pitch set for no shading after 10:00 winter solstice instead of 09:00. Profile angle at 10:00 is higher, say 34° versus 26° at 09:00 (illustrative). Shadow run scales with 1/tan(alpha): tan26° = 0.488, tan34° = 0.675, ratio 0.72. Shadow run shrinks 28%; for the Example 1 geometry pitch falls from about 4.07 m to 3.52 m. The price is one shaded morning hour on the darkest days, a small annual loss.

## Exercises

1. W = 2.0 m, beta = 20°, profile angle 30°. Find footprint, height, shadow run, pitch, and module-area coverage W/P.
2. Repeat Exercise 1 at beta = 30°. Compare pitch and coverage.
3. A flat roof 20 m deep (north–south) fits rows at pitch 3.6 m with 1 m setbacks each end. How many rows? At pitch 3.0 m?
4. Shadow strip shades the bottom 10% of a row's modules for 2 winter hours. Explain why energy loss can exceed 10% of those hours' production, and what layout choice mitigates it.
5. East–west sawtooth: coverage 0.85, per-module yield 88% of optimal. Equator-facing rows: coverage 0.55, yield 100%. Energy per roof area, relative?
6. Profile angle design: winter 09:00 alpha = 24°, noon alpha = 38° (illustrative). For height 0.9 m, shadow runs at both times. Why is noon not the governing case for pitch?

## Solutions

1. Footprint = 2.0 × 0.940 = 1.88 m. Height = 2.0 × 0.342 = 0.68 m. Shadow run = 0.68 / tan30° = 0.68/0.577 = 1.18 m. Pitch = 3.06 m. Coverage = 2.0/3.06 = 0.65.
2. Footprint = 2.0 × 0.866 = 1.73 m. Height = 1.0 m. Shadow run = 1.0/0.577 = 1.73 m. Pitch = 3.46 m. Coverage = 0.58. Steeper tilt needs wider pitch despite smaller footprint, because height dominates.
3. Usable depth 18 m. Rows at 3.6 m pitch: floor(18/3.6) + ... rows occupy pitch intervals; approximately 5 rows (first row at setback, then 4 intervals of 3.6 = 14.4 m plus row footprint). At 3.0 m pitch, approximately 6 rows. State layout assumptions; exact count depends on footprint of last row.
4. Bypass diodes sacrifice substrings: a strip across the bottom can disable one substring per module, about a third of module power, for 10% area shaded, depending on internal layout. Landscape orientation, where substrings run horizontally, often confines loss closer to the shaded fraction; module-level electronics also mitigate.
5. East–west: 0.85 × 0.88 = 0.748. Equator rows: 0.55 × 1.00 = 0.55. East–west delivers 0.748/0.55 = 1.36 times the energy per roof area in this illustration.
6. Shadow run 09:00 = 0.9/tan24° = 0.9/0.445 = 2.02 m. Noon = 0.9/tan38° = 0.9/0.781 = 1.15 m. Morning sun is lower, shadows longer; pitch is governed by the earliest hour in the protected window, not noon.

## Essay prompts

1. Derive row pitch from geometry, explain the protected shading window, and show how the objective — per module, per area, or per real — changes the optimum.
2. Compare equator-facing tilted rows with east–west sawtooth on an area-limited flat roof: coverage, yield, wind, daily profile and maintenance.
