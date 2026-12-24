# Topic 5 — Tilt, Azimuth and Plane-of-Array Irradiance

A panel does not collect GHI; it collects the irradiance in its own plane, the **plane-of-array irradiance** G_POA. Three contributions sum to it: beam light projected onto the plane, diffuse light from the visible part of the sky, and light reflected from the ground. Writing θ for the angle of incidence between the Sun's rays and the panel normal, β for panel tilt from horizontal, and ρ for ground albedo (reflectance, about 0.2 for grass or concrete, 0.1 for dark roofing, up to 0.8 for fresh snow):

$$ G_{POA} = DNI × cos θ + DHI × (1 + cos β)/2 + GHI × ρ × (1 − cos β)/2 $$

The diffuse term uses the isotropic-sky approximation: a plane tilted at β sees the fraction (1 + cos β)/2 of the sky dome, which is 1 for a horizontal panel, 0.5 for a vertical one. The ground term is the complementary fraction. Real skies are brighter near the Sun and near the horizon, and refined models (Hay–Davies, Perez) add circumsolar and horizon-brightening terms; they change results by a few percent and are used in professional simulation, but the isotropic form captures the design trade-offs. The beam term dominates on clear days, and it is governed by cos θ: a panel facing the Sun squarely (θ = 0) collects the full DNI, at θ = 30° it collects cos 30° = 0.866 of it, at 60° only half.

The incidence angle follows from panel orientation and sun position. For a panel facing the equator — north in the southern hemisphere, south in the northern — tilted at β, at solar noon the geometry is one-dimensional: the Sun's zenith angle is |φ − δ| and the panel normal is tilted β from vertical toward the equator, so θ_noon = | |φ − δ| − β |. A panel at φ = −15° tilted β = 15° toward the north has θ_noon = 0 at an equinox, θ_noon = |8.44° − 15°| = 6.6° at the December solstice and θ_noon = |38.44° − 15°| = 23.4° at the June solstice. Even the worst noon case loses only 1 − cos 23.4° ≈ 8% of beam. Away from noon θ grows, but so it does for any fixed orientation; the annual integral is what matters, and it is forgiving. Near the optimum, annual yield varies quadratically with tilt error, so being 10° off the optimal tilt typically costs only about 1–3% of annual energy at low and mid latitudes. Orientation precision matters far less than avoiding shade and choosing a sensible tilt band.

What is the optimal tilt? For maximum annual energy at a fixed site, the rule of thumb β ≈ |φ| works within a few degrees at mid latitudes, reduced somewhat where diffuse fraction is high, because diffuse light favours horizontal. At φ = −15° the annual optimum is typically β ≈ 10–15°; at φ = −30°, about 25–30°. But annual maximum is not always the design goal. A grid-connected system paid the same for every kilowatt-hour wants the annual optimum. An off-grid system that must survive the worst month wants a steeper tilt, favouring the winter Sun: β ≈ |φ| + 10–15° shifts production into winter at a small annual cost. A system whose load peaks on summer afternoons, such as air conditioning, may favour a shallower tilt or a westward azimuth bias. Tilt also has non-energy functions: below about 10°, rain no longer washes dust and leaves off reliably, soiling losses grow, and water pools on the glass; very steep tilts increase wind load and row-to-row shading. Many low-latitude installations therefore use 10–15° even where the pure energy optimum is lower.

Azimuth deviation is similarly forgiving. Rotating an equator-facing panel 30° toward east or west at mid latitudes typically costs only about 2–5% of annual energy, while shifting production earlier or later in the day. East-facing arrays produce more in the morning, west-facing in the afternoon; a split east–west array on a flat roof flattens the daily profile, reduces the peak exported at noon, and allows denser packing because low opposing tilts shade each other less. Where roofs face the wrong way entirely, the penalty for an east- or west-facing plane at moderate tilt is of order 10–20% annually, not the catastrophe intuition suggests, because diffuse light and the wide sun path soften the geometry. A pole-facing plane (south in the southern hemisphere) is the genuinely poor case, losing roughly a third or more.

A numerical example fixes magnitudes. Take DNI = 800 W/m², DHI = 120 W/m², GHI = 850 W/m², β = 20°, ρ = 0.2, and θ = 25° at some hour. Beam on plane: 800 × cos 25° = 800 × 0.906 = 725 W/m². Diffuse: 120 × (1 + cos 20°)/2 = 120 × 0.970 = 116 W/m². Ground: 850 × 0.2 × (1 − cos 20°)/2 = 850 × 0.2 × 0.030 = 5 W/m². Total G_POA ≈ 846 W/m². The ground term is negligible except for steep tilts over bright surfaces — which is precisely the bifacial-module case, where the rear face collects ground-reflected light and albedo becomes a design variable worth several percent of yield.

Tracking changes the beam term by keeping θ small. A single-axis tracker rotating about a horizontal north–south axis follows the Sun east to west, gaining roughly 15–25% annual energy over a fixed optimum in clear climates, less where diffuse fraction is high. Two-axis tracking gains a further few percent. Against this stand cost, moving parts, land use and wind stow requirements. For small rooftop systems fixed mounting wins almost always; tracking belongs to ground-mounted plants in high-DNI regions. The decision is economic, but the physics input is exactly the cos θ integral over the year, weighted by DNI.

> **Misconception:** A panel must point exactly at the noon Sun, at tilt equal to latitude, or output collapses. Annual yield is a broad maximum: 10° of tilt error or 30° of azimuth error typically costs only a few percent, because cosine losses are quadratic near the optimum and diffuse light is orientation-insensitive.

## Worked examples

1. **POA irradiance.** DNI = 750, DHI = 100, GHI = 800 W/m², β = 30°, ρ = 0.2, θ = 20°. Beam: 750 × 0.940 = 705. Diffuse: 100 × (1 + 0.866)/2 = 93. Ground: 800 × 0.2 × (1 − 0.866)/2 = 11. Total ≈ 809 W/m².
2. **Noon incidence.** φ = −20°, β = 20° facing north, δ = +23.44°: θ_noon = ||−20° − 23.44°| − 20°| = |43.44° − 20°| = 23.4°; beam factor cos 23.4° = 0.918.
3. **Vertical facade.** β = 90°: diffuse factor (1 + 0)/2 = 0.5; ground factor also 0.5. With DHI = 120, GHI = 800, ρ = 0.2: diffuse 60, ground 800 × 0.2 × 0.5 = 80 W/m² before any beam.

## Exercises

1. DNI = 820, DHI = 110, GHI = 870 W/m², β = 15°, ρ = 0.2, θ = 10°. Find G_POA. (cos 10° = 0.985, cos 15° = 0.966.)
2. A panel at φ = −10° is tilted 10° north. Find θ_noon at both solstices and the beam factors.
3. Compare diffuse collection factors for β = 0°, 30°, 60°, 90°.
4. Beam loss: find 1 − cos θ for θ = 10°, 20°, 40°.
5. Ground term for β = 25°, GHI = 900 W/m², ρ = 0.6 (bright surface). (cos 25° = 0.906.)
6. A roof plane faces east (90° from optimal azimuth) at β = 20°. State qualitatively the annual penalty range and one compensating advantage.

## Solutions

1. Beam: 820 × 0.985 = 808. Diffuse: 110 × (1.966)/2 = 108. Ground: 870 × 0.2 × 0.017 = 3. Total ≈ 919 W/m².
2. December: ||−10° + 23.44°| − 10°| = |13.44° − 10°| = 3.4°, factor 0.998. June: |33.44° − 10°| = 23.4°, factor 0.918.
3. (1 + cos β)/2: 1.000, 0.933, 0.750, 0.500.
4. 1 − 0.985 = 1.5%; 1 − 0.940 = 6.0%; 1 − 0.766 = 23.4%.
5. 900 × 0.6 × (1 − 0.906)/2 = 540 × 0.047 = 25 W/m².
6. Of order 10–20% annual energy penalty; production shifts to the morning, which may match morning loads or reduce midday export.

## Essay prompts

1. Derive the three terms of plane-of-array irradiance and explain when each dominates. Why does high diffuse fraction flatten the tilt optimum?
2. Compare design tilt for (a) a grid-connected system paid per kilowatt-hour, (b) an off-grid system sized by its worst month, (c) a flat-roof east–west array. Justify each from the geometry.
