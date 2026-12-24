# Topic 3 — Array Sizing and String Design

Demand is 10.0 kWh/day; supply is 3.75 kWh per kilowatt-peak per day on annual average and 3.0 in the worst month. This topic converts those two numbers into physical hardware: how many modules, in what string configuration, occupying how much roof, at what voltages and currents across the temperature range. Array sizing is where continuous arithmetic meets discrete products, and the rounding decisions — one module more or fewer — must be made consciously, with their consequences priced.

## From energy balance to module count

Balancing annual consumption needs 10.0/3.75 = 2.67 kWp. Balancing the worst month needs 10.0/3.0 = 3.33 kWp. The stated case is grid-connected, so neither extreme is mandatory; the design chooses between them weighing export value (R$0.55/kWh credited versus R$0.90/kWh avoided), roof space, and future load growth of about 3 percent per year. Modules are assumed generic 550 Wp units, about 2.6 m² each (efficiency 550/(1000 × 2.6) ≈ 21 percent), with V_oc = 49.8 V, V_mp = 41.7 V, I_sc = 13.9 A, I_mp = 13.2 A at standard test conditions.

Five modules give 2.75 kWp: generation 2.75 × 3.75 ≈ 10.3 kWh/day average, 8.25 kWh/day worst month. Six modules give 3.30 kWp: 12.4 kWh/day average, 9.9 kWh/day worst month, annual generation about 4517 kWh against consumption 3650 kWh. The design selects six modules, for three stated reasons: worst-month near-balance reduces winter imports; load growth absorbs today's surplus within about seven years at 3 percent growth; and the marginal module is cheap relative to fixed installation costs (inverter, labour, structure) already being paid. The counter-argument is recorded honestly: at today's load, roughly 870 kWh/year exports at the lower credit value, and if export credit fell to zero the sixth module's economics would weaken materially — Topic 7 quantifies this. Roof area: 6 × 2.6 = 15.6 m² of module, about 18–20 m² with spacing and access, comfortably inside the 40 m² available, leaving room to expand to ten or twelve modules later.

## String configuration and voltage window

Six modules in a single series string give, at standard conditions, V_oc = 6 × 49.8 = 298.8 V, V_mp = 6 × 41.7 = 250.2 V, I_sc = 13.9 A. String design checks the extremes, not the nominal. Cold mornings raise voltage: with a V_oc temperature coefficient of −0.27 percent/°C, at 10 °C cell temperature (15 °C below standard) V_oc rises by about 4.05 percent to roughly 311 V. The inverter's maximum DC input voltage must exceed this with margin; a generic hybrid inverter rated 450 V maximum and MPPT range 90–430 V accepts it easily, and could accept up to eight such modules in series (8 × 49.8 × 1.04 ≈ 414 V) for future expansion. Hot afternoons lower operating voltage: at 65 °C cell temperature with a V_mp coefficient near −0.34 percent/°C, V_mp falls by about 13.6 percent to roughly 216 V, still well inside the MPPT window. A string that is too short risks falling below MPPT minimum when hot; too long risks exceeding maximum voltage when cold. Six in series sits mid-window with expansion headroom — the correct place for a design expecting growth.

Current checks are simpler with one string: I_sc = 13.9 A sets cable and connector ratings with the usual 1.25 continuous-duty factor, about 17.4 A design current. No parallel strings means no string fuses are required (Topic 6 of PV-024: reverse current needs parallel strings to exist), simplifying protection. If expansion later parallels a second string, protection and cable sizing must be revisited — noted in the design dossier as a trigger condition, not left to memory.

## Orientation, tilt, and shading discipline

The resource figures assumed tilt near latitude and equator-facing azimuth. Deviations cost yield predictably: a 15° azimuth error typically costs 1–3 percent annually; east–west split arrays flatten the daily profile (useful for self-consumption) at a few percent annual cost. The design keeps a single equator-facing plane for simplicity and maximum yield, accepting midday surplus that storage and load-shifting partially absorb. Shading is treated as a defect to engineer out: modules placed clear of the water tank shadow path, with the layout drawing showing shadow checks at morning and afternoon extremes. Bypass diodes limit partial-shading damage but do not repeal it; a shaded module in a series string can cost disproportionate output, which is why layout precedes purchase.

Mounting is roof-parallel with a ventilation gap, structure rated for wind uplift with fixings into roof structure rather than tiles alone, and corrosion-resistant hardware. These sentences are easy to write and are where real installations fail; Topic 6 turns them into a checklist with quantities.

## What the array decision fixes for later topics

The 3.3 kWp array and 3 kW-class inverter (Topic 4) give a DC/AC ratio of 1.10, mild oversizing that improves morning/evening harvest with negligible midday clipping. Daily generation 12.4 kWh average against 10.0 load frames storage sizing: surplus exists to charge a battery most days, and night load of 4.0 kWh sets the useful storage scale. Economics inherits annual generation 4517 kWh and the self-consumption question. Every later number traces back to six modules; the design dossier records that lineage so a future change (a seventh module, a different tariff) can be propagated instead of guessed.

> **Misconception:** More panels are always better because sunlight is free. The marginal module's energy is worth the export credit, not the retail tariff, once consumption is covered; it also consumes roof, budget, and inverter headroom. Sizing is an economic decision at the margin, and the honest design states what the last module earns and under what tariff assumption it stops earning.

## Worked examples

**Example 1 — Module count options.** At 3.75 kWh/kWp/day: 5 modules (2.75 kWp) yield 10.3 kWh/day, 3764 kWh/year. 6 modules (3.30 kWp) yield 12.4 kWh/day, 4517 kWh/year. 7 modules (3.85 kWp) yield 14.4 kWh/day, 5269 kWh/year. Against 3650 kWh consumption, the seventh module's 752 kWh/year would almost all export at R$0.55, earning about R$414/year before degradation — the figure its installed cost must beat.

**Example 2 — Cold voltage check.** Six modules, V_oc = 49.8 V each, coefficient −0.27 percent/°C, design minimum cell temperature 5 °C (20 °C below standard): voltage rise 5.4 percent, string V_oc = 298.8 × 1.054 ≈ 315 V. Against a 450 V inverter maximum, margin is 135 V (43 percent). Even a colder site at −5 °C gives about 323 V. The string is safe with room to expand to eight modules.

**Example 3 — Hot operating point.** Cell temperature 68 °C, V_mp coefficient −0.34 percent/°C: ΔT = 43 °C, voltage factor 1 − 0.146 = 0.854. String V_mp = 250.2 × 0.854 ≈ 214 V. Current rises slightly with temperature; power is about 3.3 kW × (1000 W/m² irradiance factor) × 0.854 ≈ 2.82 kW at full sun before inverter losses — the temperature loss inside the PR = 0.75 of Topic 2, made visible.

## Exercises

1. A variant load is 16.0 kWh/day at the case resource. Find kWp for annual balance and worst-month balance, and module counts (550 Wp) rounding up in each case. State generation for the larger option.
2. Eight modules of the case type are strung in series. Find V_oc at standard conditions, at 0 °C cell temperature (coefficient −0.27 percent/°C), and V_mp at 65 °C (coefficient −0.34 percent/°C). Check against inverter limits 450 V maximum, MPPT 90–430 V.
3. The roof usable area falls to 22 m² after setbacks. How many case modules fit allowing 3.1 m² per module installed (spacing/access)? What kWp and average daily generation result?
4. A second identical string is paralleled for expansion (12 modules total, two strings of six). Find array kWp, combined I_sc, design current with 1.25 factor, and worst reverse current into a faulted string. Are string fuses needed if module maximum series fuse is 25 A?
5. East–west split orientation costs 4 percent annual yield but raises self-consumption from 65 to 75 percent. Generation is 4517 kWh, self-consumed energy worth R$0.90/kWh, exported R$0.55/kWh. Compare annual energy value of the two orientations.
6. Module price falls so the seventh module installed costs R$900 marginal. Its energy (752 kWh/year, degrading 0.5 percent/year) exports at R$0.55/kWh. Estimate simple payback and 15-year undiscounted revenue. At what export credit does 15-year revenue equal R$900?

## Solutions

1. Annual: 16.0/3.75 = 4.27 kWp → 8 modules (4.40 kWp). Worst month: 16.0/3.0 = 5.33 kWp → 10 modules (5.50 kWp). Larger option generation: 5.50 × 3.75 ≈ 20.6 kWh/day average, about 7530 kWh/year — well above the 5840 kWh load, illustrating off-grid-style oversizing cost.
2. V_oc standard: 8 × 49.8 = 398.4 V. At 0 °C: factor 1 + 0.0027 × 25 = 1.0675, V_oc ≈ 425 V — below 450 V maximum but with only 25 V margin; a colder design temperature would breach it. V_mp at 65 °C: 8 × 41.7 × (1 − 0.0034 × 40) = 333.6 × 0.864 ≈ 288 V, inside MPPT range. Conclusion: eight in series is marginal on cold voltage; the dossier must record the design minimum temperature.
3. Modules fit: 22/3.1 ≈ 7.1, so 7 modules. Array = 3.85 kWp; generation = 3.85 × 3.75 ≈ 14.4 kWh/day average.
4. Array = 6.6 kWp. Combined I_sc = 27.8 A; design current ≈ 34.8 A. Reverse current into a faulted string is at most one string's I_sc, 13.9 A (with 1.25 factor about 17.4 A), below the 25 A module limit, so string fuses are commonly not required with two strings — but cable and combiner ratings must handle the combined current.
5. Single plane: value = 4517 × (0.65 × 0.90 + 0.35 × 0.55) = 4517 × 0.7775 ≈ R$3512/year. East–west: generation 4517 × 0.96 ≈ 4336 kWh; value = 4336 × (0.75 × 0.90 + 0.25 × 0.55) = 4336 × 0.8125 ≈ R$3523/year. Essentially equal — orientation choice then rests on roof geometry and profile preference, not annual value, at these prices.
6. First-year revenue = 752 × 0.55 ≈ R$414. Simple payback ≈ 900/414 ≈ 2.2 years. Fifteen-year revenue with degradation ≈ 414 × 14.48 ≈ R$5995, far above R$900. Break-even export credit = 900/(752 × 14.48) ≈ R$0.083/kWh. Even at low export value the marginal module pays, because marginal installed cost is small once fixed costs are sunk — provided inverter and roof headroom exist.

## Essay prompts

1. Defend six modules rather than five or seven for the stated case, addressing worst-month balance, export value, load growth, roof reserve, and the tariff assumption that would reverse your choice.
2. String design is a temperature-window problem. Explain cold-voltage and hot-voltage checks, what fails at each extreme, and how expansion headroom should be preserved without paying for it twice.
