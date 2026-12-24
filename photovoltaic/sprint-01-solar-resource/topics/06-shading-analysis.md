# Topic 6 — Shading Analysis

Shade is the most destructive ordinary fault in a photovoltaic system, and the least proportional. A shadow covering 10% of an array's area can remove far more than 10% of its output, because cells are wired in series and a shaded cell throttles the current of its whole string unless bypass diodes intervene (PV-005). Even at the resource level, before any electrical effects, shade removes the beam component entirely from the shaded area while leaving most diffuse light: a fully beam-shaded panel on a clear day may still receive 100–150 W/m² of diffuse and ground-reflected light, roughly 10–15% of its unshaded irradiance. Shading analysis therefore has two layers: the geometric question of when and where shadows fall, and the electrical question of what a given shadow pattern does to output. This topic treats the geometry and the energy accounting; the electrical layer returns in PV-005.

The geometric tool is the sun-path diagram of Topic 4 combined with an obstruction profile. From the proposed array position, every obstruction is described by the altitude angle it subtends as a function of azimuth: a tree 12 m tall whose top is 20 m away subtends atan(12/20) = 31° at its azimuth, assuming the observer is at ground level and the tree base at the same elevation. Plotting that profile over the sun paths shows exactly which hours of which months are shaded: wherever a sun-path curve passes below the obstruction profile, the beam is blocked. The classic design target is an unshaded solar window from 9 a.m. to 3 p.m. solar time throughout the year; obstructions intruding only outside that window cost little, because irradiance there is low, air mass high, and the cosine geometry unfavourable. An obstruction due east that shades until 8 a.m. may cost 1–2% of annual energy; the same obstruction due north (in the southern hemisphere) shading the winter noon Sun can cost several times more, because it removes high-irradiance hours in the season when the Sun is already low.

Shadow length arithmetic underlies all of it. A vertical object of height h with Sun altitude α casts a shadow of length L = h/tan α on flat ground, directed opposite the solar azimuth. At α = 20°, L = 2.75h; at α = 45°, L = h; at α = 65°, L = 0.47h. Winter mornings combine low altitude with azimuths far from the meridian, producing the longest shadows of the year, which is why the winter-solstice mid-morning hour is the standard design case for row spacing and setback from obstructions. For an obstruction of height h above the array plane at horizontal distance d in the direction of the Sun, shading occurs while tan α < h/d along that azimuth. A parapet 1 m above the panel plane, 3 m away toward the equator, shades the panel while α < atan(1/3) = 18.4° in that direction — only early or late in the day at low latitude, but potentially all winter day at high latitude where noon altitude itself is below 20°.

Self-shading between rows is the same geometry with the array as its own obstruction. For rows of modules of slant length w tilted at β, the top edge stands h = w sin β above the bottom edge, and its horizontal projection is w cos β. To avoid shading the next row at a design profile angle α_p (Topic 4), the row pitch — front edge to front edge — must satisfy pitch ≥ w cos β + h/tan α_p. With w = 2.0 m, β = 20°, h = 0.68 m, w cos β = 1.88 m, and a design profile angle of 25°, pitch ≥ 1.88 + 0.68/0.466 = 1.88 + 1.47 = 3.35 m. The ground coverage ratio, module area per land area, is then roughly w/pitch = 0.60. Designing for a lower profile angle (earlier hour, deeper winter) increases pitch and land use while recovering a little energy; the economic optimum usually accepts some early-morning row shading in midwinter. East–west arrays at low tilt pack much denser, with coverage ratios above 0.8, because opposing rows shade each other only at very low Sun.

Energy loss estimation integrates the shaded hours weighted by irradiance. A practical approximation: compute, for representative days, the fraction of daily beam energy falling in shaded hours, multiply by the beam fraction of total irradiation (often 0.7–0.85 on clear days, lower annually), and add the electrical mismatch multiplier from PV-005. Example: an obstruction shades an array from 7 to 9 a.m. solar time in winter. Those hours might carry 8% of the winter day's beam energy; if winter is a quarter of annual energy and beam is 75% of irradiation, the annual resource loss is about 0.08 × 0.25 × 0.75 ≈ 1.5%, before mismatch. The same clock hours shaded in summer, when days are longer and mornings brighter, cost more. Professional tools perform this integration hourly with typical-year weather data and a 3D scene; the hand method exists to sanity-check them and to make siting decisions before software is opened.

Mitigations, in order of preference: site the array outside the shadow (move it, raise it, or remove/trim the obstruction where permitted); reorient strings so shaded modules share strings and bypass cleanly; use module-level power electronics (optimisers or microinverters) where shade is unavoidable and valuable energy is at stake; accept the loss with eyes open, quantified. What does not work is hoping: trees grow, neighbouring construction rises, and a shadow that costs 2% today can cost 10% in five years. A shading survey should record obstruction heights, distances and azimuths with photographs, so future change can be detected against a baseline. Survey instruments range from a compass and clinometer with a sun-path chart, through fisheye-lens solar access tools, to drone photogrammetry feeding simulation software; the physics in all cases is the altitude–azimuth profile against the sun path.

> **Misconception:** Shading 10% of the area loses 10% of the energy. Beam light is lost entirely where shadow falls while diffuse remains, the timing of the shadow weights it by irradiance, and series wiring can multiply the electrical loss well beyond the shaded fraction.

## Worked examples

1. **Obstruction angle.** A building top is 9 m above the array and 25 m away toward the equator. Subtended altitude = atan(9/25) = atan(0.36) = 19.8°. The array is beam-shaded in that direction whenever the Sun is below 19.8° altitude at that azimuth.
2. **Shadow length.** A 15 m tree, α = 30°: L = 15/tan 30° = 15/0.577 = 26.0 m.
3. **Row pitch.** w = 1.8 m, β = 15°, design profile angle 28°. h = 1.8 × 0.259 = 0.47 m; w cos β = 1.74 m; pitch ≥ 1.74 + 0.47/tan 28° = 1.74 + 0.47/0.532 = 1.74 + 0.88 = 2.62 m.

## Exercises

1. An obstruction rises 6 m above an array at 18 m distance. Find its subtended altitude. (atan(1/3) ≈ 18.4°.)
2. Find shadow lengths of a 10 m pole at α = 15°, 40° and 70°. (tan values 0.268, 0.839, 2.747.)
3. Row pitch: w = 2.2 m, β = 25°, design profile angle 22°. (sin 25° = 0.423, cos 25° = 0.906, tan 22° = 0.404.)
4. Shade removes beam for hours carrying 12% of daily beam energy; beam is 78% of daily irradiation. Estimate daily resource loss fraction, ignoring mismatch.
5. A parapet 0.8 m above the panel plane is 2.0 m toward the equator. Below what solar altitude (in that azimuth) is the panel shaded?
6. Ground coverage ratio for w = 2.0 m modules at pitch 3.35 m; and land area per kilowatt if modules give 0.21 kW/m² of module area.

## Solutions

1. atan(6/18) = atan(0.333) = 18.4°.
2. 10/0.268 = 37.3 m; 10/0.839 = 11.9 m; 10/2.747 = 3.6 m.
3. h = 2.2 × 0.423 = 0.93 m; w cos β = 1.99 m; pitch ≥ 1.99 + 0.93/0.404 = 1.99 + 2.30 = 4.29 m.
4. Loss ≈ 0.12 × 0.78 = 0.094, about 9.4% of daily irradiation, before electrical mismatch.
5. atan(0.8/2.0) = atan(0.4) = 21.8°.
6. Coverage = 2.0/3.35 = 0.60. Module area per kW = 1/0.21 = 4.76 m²; land per kW = 4.76/0.60 = 7.9 m²/kW.

## Essay prompts

1. Explain the two layers of shading loss — resource and electrical — and why the solar window 9 a.m.–3 p.m. is the standard design target.
2. A client proposes accepting a tree shadow to save the cost of relocating an array. Set out how the annual loss should be estimated, what growth and uncertainty allowances apply, and what mitigations compete with relocation.
