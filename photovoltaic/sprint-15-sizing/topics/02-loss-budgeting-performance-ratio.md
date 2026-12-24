# Topic 2 — Loss Budgeting and the Performance Ratio

The performance ratio used in Topic 1 is not a fudge factor; it is the product of itemised loss factors, each with a physical cause and a design lever. Building the budget explicitly does three things: it makes the estimate auditable, it shows where money spent on better components buys energy, and it prevents double-counting or forgetting a loss. This topic constructs a typical budget for a warm-climate rooftop system and shows how architecture changes it.

Start from the ideal: array nameplate energy at the site's insolation. Then apply factors, each between 0 and 1, multiplied together. **Temperature:** cells on a roof commonly run 25–35 °C above ambient; at a power temperature coefficient near −0.38%/°C, cells at 60 °C (35 °C above the 25 °C rating) lose 35 × 0.38% ≈ 13.3%, a factor of 0.867. This is usually the largest single loss in a hot climate and the main reason nameplate arithmetic overpromises. Ventilation gap under the modules, module colour and mounting height all move this number by a few percent.

**Soiling:** dust, pollen and bird fouling typically cost 2–5% between rains in many locations, more near unpaved roads or in dry seasons; factor 0.97 is a reasonable planning value where rain cleans regularly, 0.94 where it does not. **Mismatch and module quality:** modules in a string are limited by the weakest; manufacturing tolerance and uneven ageing give a factor near 0.98. **Wiring:** DC and AC cable resistance, sized sensibly, costs 1–2% total; factor 0.985. **Inverter:** conversion efficiency peaks near 97–98% for modern units but the energy-weighted average over a day, including low-light operation, is nearer 96–97%; factor 0.965. **Availability and miscellaneous:** downtime, clipping at midday (Topic 3), and small unmodelled effects, factor 0.99.

Multiplying a representative set: 0.867 (temperature) × 0.97 (soiling) × 0.98 (mismatch) × 0.985 (wiring) × 0.965 (inverter) × 0.99 (availability) = 0.777. So PR ≈ 0.78, matching Topic 1. Note the multiplication: losses do not add. Six losses of 3, 3, 2, 1.5, 3.5 and 1% sum to 14%, but the true combined loss is 1 − 0.777 = 22.3%, because temperature alone is 13.3% and each factor acts on what remains. Adding percentages understates loss when one term is large; always multiply factors.

Architecture changes the budget. A battery system adds charge-controller efficiency (~0.97), battery round-trip efficiency (about 0.85–0.90 for lithium iron phosphate, 0.75–0.85 for lead-acid under real cycling), and often a second conversion. If all energy passes through the battery, multiplying by 0.97 × 0.88 = 0.854 turns PR 0.78 into 0.67. If only half the energy is stored and half used directly, the effective factor is 0.5 × 1 + 0.5 × 0.854 = 0.927, giving PR ≈ 0.72. This is why daytime load shifting — running washing, pumping and cooling while the sun shines — is worth real money: every kWh used directly avoids a ~15% storage toll.

Shading deserves separate treatment because it is site-specific and non-linear. A shadow covering 5% of array area can cost far more than 5% of energy if it disables a substring or a whole string through bypass-diode action, or far less with module-level electronics. Planning values range from 0.99 (open site) to 0.85 or worse (chimneys, trees, neighbouring buildings). A shadow survey (PV-016) replaces this guess with a measurement; until then, state the assumed factor and its uncertainty.

The budget also tells the designer where to spend. Improving inverter efficiency from 96.5% to 97.5% gains 1.04% energy. Raising modules to improve ventilation and cutting cell temperature by 5 °C gains about 5 × 0.38% = 1.9%. Cleaning that recovers half of a 6% soiling loss gains 3%. Adding one more 550 Wp module to a 6-module array gains 16.7%. Often the cheapest energy is another module, not premium components — but only where roof area and inverter capacity allow. Conversely, a loss budget exposes false economy: undersized cables saving a small amount of money while dissipating 4% of lifetime energy as heat.

Uncertainty should be carried openly. Each factor is an estimate; the product might reasonably be 0.74–0.82 where 0.78 is the central value. Sizing with the central value and stating the range is honest; sizing with the optimistic end and presenting it as a guarantee is not. For financial decisions, run the load arithmetic at both ends and check whether the conclusion survives.

Two subtleties complete the picture. First, some factors vary through the day and year, so the annual PR is an energy-weighted average, not a noon snapshot. Temperature loss is worst exactly when irradiance is highest, so weighting by energy makes it count more than a simple time average would suggest; inverter efficiency is worst at dawn and dusk, when little energy is at stake, so its weighted value is better than its worst point. A budget built from noon values for temperature and nameplate peak efficiency for the inverter mixes two different weightings and can err by a few percent in either direction. Second, the budget is the bridge between design and measurement. After installation, measured PR — actual AC energy divided by (array kWp × measured PSH) — can be compared factor by factor with the budget: a shortfall concentrated at midday points to temperature or clipping, a uniform shortfall to soiling or shading, a step change to a failed string. Without the itemised budget, underperformance is just a disappointing number; with it, underperformance is a diagnosis. For that reason the budget belongs in the design documents handed to the owner, with each factor's assumed value stated, so that later verification tests the assumptions rather than arguing about them. Where a factor is genuinely unknown — shading before a survey, soiling in an unfamiliar microclimate — carry a range through the multiplication and report PR as, for example, 0.75–0.80, then size so the design still works at the low end or state explicitly that it may not.

> **Misconception:** "Losses of 13% + 3% + 2% + 3.5% total about 22%, so PR is 0.78 by addition." The agreement here is coincidence. Losses multiply because each applies to the energy remaining after the previous ones. With two 30% losses, addition says 60% lost (PR 0.40); multiplication says 1 − 0.7 × 0.7 = 51% lost (PR 0.49). Budgets built by adding percentages are wrong whenever individual losses are large.

## Worked examples

**Example 1 — Building a budget.** Temperature factor 0.88, soiling 0.96, mismatch 0.98, wiring 0.99, inverter 0.97, shading 0.95. PR = 0.88 × 0.96 × 0.98 × 0.99 × 0.97 × 0.95 = 0.756. A 4 kWp array at 5.2 PSH delivers 4 × 5.2 × 0.756 = 15.7 kWh/day.

**Example 2 — Battery toll.** The system above sends 60% of its energy through a battery of round-trip efficiency 0.87 and a charge controller of 0.97. Storage factor for stored energy = 0.87 × 0.97 = 0.844. Effective factor = 0.4 + 0.6 × 0.844 = 0.906. New PR = 0.756 × 0.906 = 0.685, and daily delivery falls to 4 × 5.2 × 0.685 = 14.2 kWh/day. Shifting 2 kWh/day of load into daylight recovers 2 × (1 − 0.844) = 0.31 kWh/day of the toll.

**Example 3 — Where to spend.** Options for a 3.3 kWp system delivering 12.9 kWh/day: (a) premium inverter, +1.0% energy = +0.13 kWh/day; (b) higher mounting improving ventilation by 4 °C cell temperature, +4 × 0.38% = +1.5% = +0.20 kWh/day; (c) one extra module, +16.7% = +2.15 kWh/day if area and inverter allow. Energy per real spent decides; the module usually wins until area or clipping binds.

## Exercises

1. Multiply the budget: temperature 0.85, soiling 0.95, mismatch 0.98, wiring 0.98, inverter 0.96, availability 0.99. Find PR.
2. Cells reach 65 °C; coefficient −0.40%/°C. Find the temperature loss factor. How much energy does a 5 °C cooler mounting recover, in percent?
3. A system has PR 0.80 before storage. All energy passes through a battery (0.82) and controller (0.96). Find effective PR and the extra array percentage needed for the same delivered energy.
4. Two designs: A has PR 0.76 and costs R$ 14,000 for 3.3 kWp; B has PR 0.80 and costs R$ 15,500 for 3.3 kWp. PSH 5.0. Find daily energy each and cost per daily kWh of capacity. Which is cheaper per unit energy?
5. Soiling grows linearly from 0% after rain to 8% after 40 dry days. What is the average soiling factor over a 40-day dry spell? Over a year with rain every 10 days on average (soiling resetting, growing 0.2%/day)?
6. A designer adds losses: 12 + 4 + 2 + 2 + 4 = 24%, PR 0.76. Compute the correct PR by multiplication and the error in daily energy for a 5 kWp array at 5.0 PSH.

## Solutions

1. 0.85 × 0.95 × 0.98 × 0.98 × 0.96 × 0.99 = 0.737. PR ≈ 0.74.
2. Loss = (65 − 25) × 0.40% = 16%, factor 0.84. Five degrees cooler recovers 5 × 0.40% = 2.0% of nameplate energy (about 2.4% relative to the hot output: 0.86/0.84 − 1).
3. Effective PR = 0.80 × 0.82 × 0.96 = 0.630. Extra array = 0.80/0.630 − 1 = 27% more kWp for the same delivered energy.
4. A: 3.3 × 5.0 × 0.76 = 12.54 kWh/day; R$ 14,000 / 12.54 = R$ 1,116 per (kWh/day). B: 3.3 × 5.0 × 0.80 = 13.2 kWh/day; R$ 15,500 / 13.2 = R$ 1,174 per (kWh/day). A is cheaper per unit energy despite lower PR.
5. Average loss over the spell = 4% (mean of 0 and 8), factor 0.96. With rain every 10 days, soiling reaches 2% before reset, average 1%, factor 0.99.
6. Correct PR = 0.88 × 0.96 × 0.98 × 0.98 × 0.96 = 0.779. The additive estimate understates PR by 0.019. Daily energy error = 5 × 5.0 × 0.019 = 0.48 kWh/day, about 175 kWh/year.

## Essay prompts

1. Build a loss budget for two architectures serving the same load — grid-connected and battery-backed — and explain which factors differ and why. What does the comparison imply for array size and for daytime load shifting?
2. "Premium components always pay." Test this claim with a loss budget: identify two upgrades that rarely pay back in energy and two design choices that usually do, with numbers.
