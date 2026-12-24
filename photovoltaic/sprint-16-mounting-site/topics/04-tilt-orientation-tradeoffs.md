# Topic 4 — Tilt and Orientation Trade-offs

Tilt and azimuth decide how much of the solar resource an array intercepts, and when during the day and year it intercepts it. The energy-optimal fixed orientation is usually described as facing the equator — north in the southern hemisphere, south in the northern — tilted near the latitude angle. Real roofs face where they face, and the design question is quantitative: how much energy does a given deviation cost, and what compensates for it? Usually the answer is "less than feared", which is why imperfect roofs still make good solar sites.

The geometry is cosine law. Direct irradiance on a surface scales with the cosine of the incidence angle between sun rays and the surface normal. A 20° pointing error costs 1 − cos(20°) = 6% of direct beam at that moment; 30° costs 13.4%; 45° costs 29%. But annual energy integrates over sun positions, seasons and diffuse light (which arrives from the whole sky and cares less about orientation), so annual penalties are smaller than noon snapshot penalties. As a rule of thumb at mid-latitudes: azimuth deviation of ±30° from equator-facing at reasonable tilt costs roughly 3–6% annual energy; ±45° costs roughly 6–10%; facing east or west costs roughly 10–18% depending on tilt and latitude, while shifting production toward morning or afternoon. Tilt deviations are even more forgiving: within ±15° of optimal, annual loss is typically under about 3%, because the cosine is flat near its peak.

Latitude sets the scale. Near the equator, optimal tilt is small (roughly 5–15°, with a minimum tilt often kept for rain runoff and self-cleaning), the sun passes overhead, and east–west orientation differences shrink. At latitude 25°, optimal fixed tilt for annual energy is around 20–25°. Steeper tilt favours winter production (sun lower, more perpendicular to a steep surface) at the expense of summer; shallower tilt does the reverse. Off-grid designs sizing on the worst month (PV-015) therefore often tilt steeper than the annual optimum — trading annual total for winter reliability — while grid-connected designs optimise annual energy or bill value.

Timing value can outweigh total energy. A west-facing array produces less annually than an equator-facing one but more in the late afternoon, when household demand and, in some tariff structures, electricity price peak. East–west split arrays flatten the daily curve, reduce midday clipping (PV-015, Topic 3), and match morning-plus-evening loads. Quantify with a simple model: suppose equator-facing yields 1,480 kWh/kWp/year with 25% of energy after 15:00, while west-facing yields 1,320 kWh/kWp/year with 40% after 15:00. If afternoon energy is worth R$ 1.10/kWh (self-consumed at retail) and other energy R$ 0.55/kWh (exported at lower value), equator-facing value = 1,480 × (0.25 × 1.10 + 0.75 × 0.55) = 1,480 × 0.6875 = R$ 1,018/kWp/year. West-facing value = 1,320 × (0.40 × 1.10 + 0.60 × 0.55) = 1,320 × 0.77 = R$ 1,016/kWp/year. Essentially equal — orientation "loss" was compensated by timing value. The numbers are illustrative; the method, valuing energy by when it arrives, is general.

Compensation by oversizing is often cheapest. A roof facing 45° off optimal losing 8% annual energy needs 1/0.92 = 8.7% more modules to match energy — one extra module on a twelve-module array — if area and inverter allow. Compare that with the cost of tilted frames to correct orientation on a pitched roof, which add wind load, material and visual bulk. Usually the extra module wins. The exceptions are area-limited roofs, where orientation correction buys energy that cannot be bought with modules, and flat roofs where tilt frames are needed anyway for drainage and row layout.

Shading and orientation interact: a nominally optimal azimuth that points the array at a neighbour's tree for winter mornings may underperform a "worse" azimuth with clear sky. Orientation choices are made from the site survey (Topic 8), with the shadow pattern overlaid on the sun path, not from a compass alone. Magnetic declination also matters when using a compass: magnetic north differs from true north by an amount that varies by location and year, potentially 15–25° in parts of Brazil, enough to misalign an array if uncorrected. Sun-position methods — shadow of a vertical pole at solar noon, or calculated sun angles — avoid the error.

Finally, record the as-built tilt and azimuth in the design documents. Performance verification (PV-017) compares measured yield with the model for that orientation; without recorded angles, underperformance cannot be attributed. A photograph of the array with a compass reading and an inclinometer reading, filed with the design basis, is cheap insurance against later argument.

Seasonal tilt adjustment is occasionally proposed for ground mounts: steeper in winter, shallower in summer, gaining a few percent annual energy or improving winter autonomy. The gain must pay for adjustment mechanisms, labour, and the risk of rows left at the wrong angle or fixings loosened by repeated adjustment. For a small system gaining perhaps 3–5% of 6,000 kWh/year, the prize is 180–300 kWh/year; two professional visits annually to adjust and verify torque can cost more than the energy is worth. Where the owner can adjust safely at ground level and enjoys doing so, the calculation changes, provided fixings and wind ratings at each angle are manufacturer-approved. Roof arrays are never adjusted seasonally by owners: roof access risk dwarfs the energy gain. Fixed tilt chosen for the design objective — annual energy, winter reliability, or timing value — remains the standard answer, with the choice recorded in the design basis.

> **Misconception:** "If the roof does not face the equator at latitude tilt, solar is not worthwhile." Annual penalties for moderate deviations are single-digit percentages, compensable by one extra module or by timing value. The genuinely bad sites are those with heavy shading, structural problems or tiny usable area — orientation alone rarely disqualifies a roof. Compute the penalty; do not assume it.

## Worked examples

**Example 1 — Cosine penalty.** At solar noon the sun's incidence angle on a module is 35° because tilt is too shallow for winter. Direct-beam factor = cos(35°) = 0.819, an 18% instantaneous loss on the direct component. If direct is 75% of total irradiance and diffuse is little affected, total loss at that moment ≈ 0.75 × 18% = 13.5%. Annual loss is smaller because summer geometry favours the shallow tilt.

**Example 2 — Extra module compensation.** Roof azimuth 40° off optimal, estimated annual loss 7%. Target delivery 13.0 kWh/day. Required array scales by 1/0.93 = 1.075. If optimal-orientation sizing gave 3.30 kWp (6 modules), compensated size is 3.55 kWp, so 7 modules (3.85 kWp) with headroom, or accept 6 modules delivering 12.1 kWh/day and state the shortfall.

**Example 3 — Winter-biased tilt.** Latitude 24°, annual-optimal tilt 22°. Off-grid worst month is winter; tilting to 35° might raise winter-month yield by about 8% while cutting annual yield by about 2% (illustrative). For a worst-month-sized system (PV-015), array size falls by roughly 8%: a 2.75 kWp requirement becomes about 2.55 kWp, possibly one module fewer, at the cost of summer surplus that would have been curtailed anyway.

## Exercises

1. Incidence angles 10°, 25°, 40°. Direct-beam factors and percentage losses.
2. Azimuth deviation costs 5% annual energy. Array sized 4.40 kWp for optimal orientation. Compensated size and module count at 550 Wp?
3. East-facing yield 1,300 kWh/kWp/year, 45% before noon; equator-facing 1,480, 30% before noon. Morning energy worth R$ 0.95/kWh, other R$ 0.60/kWh. Value per kWp per year each?
4. Tilt 10° versus 25° at latitude 20°: estimated annual yields 1,430 versus 1,480 kWh/kWp. Percentage loss. If lower tilt allows 10% more modules on a flat roof, total energy comparison?
5. A compass reads magnetic north; declination at the site is −20° (magnetic north west of true north; sign conventions vary — state your assumption). An installer aligns the array to magnetic north intending true north. Angular error and approximate annual penalty using 30° deviation ≈ 4% as a guide?
6. Off-grid system sized on winter PSH 3.6 at tilt 22°. Steeper tilt raises winter PSH effectively to 3.9. Array reduction percentage for the same winter delivery?

## Solutions

1. cos10° = 0.985 (1.5% loss); cos25° = 0.906 (9.4%); cos40° = 0.766 (23.4%).
2. Compensated = 4.40/0.95 = 4.63 kWp; modules = 4.63/0.55 = 8.4, so 9 modules (4.95 kWp), or 8 modules accepting about 5% shortfall stated explicitly.
3. East value = 1,300 × (0.45 × 0.95 + 0.55 × 0.60) = 1,300 × 0.7575 = R$ 985. Equator value = 1,480 × (0.30 × 0.95 + 0.70 × 0.60) = 1,480 × 0.705 = R$ 1,043. Equator-facing still wins here, by 6%, less than the 12% energy gap.
4. Loss = 1 − 1,430/1,480 = 3.4%. With 10% more modules: total = 1.10 × 1,430 = 1,573 versus 1,480 per original kWp basis — 6.3% more total energy from the lower tilt on area-limited roof.
5. Error is 20° (array faces 20° off true north, direction depending on sign convention). Scaling the guide, penalty roughly 2–3% annual — small but free to avoid by correcting declination or using sun position.
6. Array scales inversely with PSH: 3.6/3.9 = 0.923, a 7.7% reduction.

## Essay prompts

1. Quantify orientation penalties and compensations: cosine law, annual integration, diffuse light, extra modules, and timing value. When is orientation correction worth structural cost?
2. Grid-connected annual optimisation versus off-grid winter optimisation choose different tilts. Explain with numbers and state how the design basis should record the choice.
