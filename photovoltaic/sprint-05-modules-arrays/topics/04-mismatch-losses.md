# Topic 4 — Mismatch Losses

Mismatch is the loss incurred when interconnected cells or modules are forced to operate at a common current (series) or voltage (parallel) different from their individual maxima. Sources divide into manufacturing spread, environmental differences and degradation. Manufacturing spread in module I_mp within a production bin is a few tenths of an ampere; random assembly without binning could spread 1 A or more. Environmental differences include partial shading, soiling patterns, temperature gradients across an array (edge modules cooler than centre), orientation differences and spectral variation. Degradation differences grow with age: uneven soiling, potential-induced degradation patterned by string position, cracked cells, and replacement modules of different vintage mixed into old strings.

Series mismatch arithmetic is unforgiving in a specific way. String current settles near the lowest module I_mp, but voltage rises on stronger modules as they move up their curves toward V_oc, recovering part of the loss. Example: 20 modules, nineteen at I_mp = 13.4 A and one at 12.4 A (7.5% low), all V_mp = 42.5 V. If string current is 12.6 A, the weak module operates slightly above its I_mp at reduced voltage, say 40 V, while strong modules at 12.6 A sit above V_mp, say 43.5 V each. String power ≈ 19 × 43.5 × 12.6 + 40 × 12.6 = 10,414 + 504 = 10,918 W, against ideal sum 19 × 570 + 12.4 × 42.5 = 10,830 + 527 = 11,357 W. Loss about 3.9%, roughly half the weak module's current deficit spread over the string — significant, and entirely from one module. Bypass diodes do not help here because the weak module still generates positive voltage; they act only when a substring is driven reverse.

Temperature mismatch is gentler: modules 10 K hotter have V_mp about 3.5% lower but similar current, and series connection tolerates voltage differences by summation. Orientation mismatch in series is severe because current capability differs by cosine and timing: an east-facing and west-facing module in one string each throttle the other half the day. Soiling mismatch depends on pattern: uniform soiling reduces all currents together (an irradiance loss, not mismatch), while a soiled band across one row of cells in several modules creates current limiting and possible hot spots. Birds, leaves and dust ledges at module lower edges are classic mismatch sources disproportionate to their area.

Mitigation follows the mechanism. Bin and match modules in strings. Keep orientations and shade exposure uniform within a string; separate unlike groups onto separate MPPT inputs. Clean soiling where it patterns. Module-level power electronics — DC optimisers or microinverters — decouple each module's operating point, recovering most mismatch loss at added cost and component count; they earn their place on complex shaded roofs, rarely on uniform utility arrays where mismatch is already under 1%. Half-cut and multi-busbar designs reduce intra-module mismatch from cracks and finger failures. Replacement modules should match current rating of the string, or be placed where mismatch cost is lowest.

Quantifying mismatch in yield models uses a loss factor, typically 0.5–2% for well-designed uniform arrays, higher with known shading. Measured mismatch can be isolated by comparing string power with the sum of module-level measurements, or by I–V curve shape: a softened knee without steps suggests distributed mismatch; steps suggest bypass action. Thermal imaging reveals the hotter, current-limited modules. The engineering habit is to budget mismatch explicitly rather than hide it in a generic performance ratio, because its remedies — layout, binning, electronics, cleaning — are specific and purchasable.

Mismatch also interacts with tracking. A string with distributed mismatch has a broadened P–V peak; with bypass steps it has multiple peaks. Trackers must find the global peak, and periodic full sweeps are the standard remedy. At array level, paralleling mismatched strings on one MPPT repeats the problem in voltage; multiple MPPT inputs are mismatch mitigation built into the inverter.

Mismatch grows over plant life unless managed. Vegetation, new structures, uneven degradation, soiling patterns and module replacements all increase spread between units that began matched. Annual performance analysis should separate mismatch trend from uniform degradation, because remedies differ: cleaning, trimming, restringing, electronics or targeted replacement. Module-level monitoring data, where present, makes mismatch visible directly as widening output distribution. Without it, string-level comparison against peers is the practical detector: strings that drift below siblings under identical conditions are mismatch or fault candidates.

Design margins should anticipate mismatch growth. Strings grouped by exposure, spare modules from the original production bin stored for replacements, and MPPT allocation that isolates unlike groups all preserve future options. Repowering decisions — replacing modules while keeping structure and inverters — must re-examine mismatch between new modules and old strings. Mismatch is not a commissioning constant but a managed variable across decades.

Module-level electronics change mismatch economics but add failure points and cost per module. Their justification is strongest where mismatch is structural — complex roofs, mixed orientations, chronic partial shade — and weakest where layout already minimises it. Quantified mismatch loss, before and after mitigation, is the only honest basis for that purchase. Electronics cannot recover uniform soiling or orientation losses, and claims implying otherwise should be decomposed by mechanism.

Mismatch budgets should be revisited after commissioning with measured string data. A design allowance that proves pessimistic can be retired; one that proves optimistic directs cleaning, restringing or electronics spending with evidence rather than suspicion.

Measured mismatch after commissioning should be compared with the design allowance. Agreement validates layout assumptions; excess directs investigation to soiling, shading growth or module spread while remedies remain cheap.

> **Misconception:** Mismatch loss equals the average module deficit. In series, the weakest current sets the operating point for all, so one module 7.5% low can cost a 20-module string about 4% — far more than its 1/20 share suggests.

## Worked examples

1. **One weak module.** Computed in text: loss ≈ 3.9% of string power from one module 7.5% low in current.
2. **Binning value.** Random modules I_mp spread ±0.8 A around 13.4 A; string current near minimum ≈ 12.7 A, loss of order 3–4%. Binned to ±0.15 A, loss under 0.7%. On a 100 kWp array yielding 150 MWh/yr, the difference is roughly 4 MWh/yr.
3. **Temperature gradient.** Centre modules 8 K hotter: V_mp lower by 8 × 0.35% = 2.8% on those modules; series summation absorbs it with mismatch loss well under 0.5%, unlike current mismatch.

## Exercises

1. String of 15 modules, fourteen I_mp = 13.4 A, one 11.9 A, V_mp = 42.5 V each. Roughly estimate string power if current settles at 12.2 A, strong modules at 43.8 V, weak at 38 V. Compare with ideal sum.
2. Mismatch loss factor budgeted 1.5% on annual yield 12,000 kWh. Energy lost; value at R$0.80/kWh.
3. East module I_mp capability 10 A at 9 a.m., west module 5 A, series connected. String current limit and qualitative afternoon reversal.
4. Uniform soiling cuts irradiance 6% on all modules. Is this mismatch? State loss mechanism and remedy.
5. Module-level electronics recover 80% of a 6% mismatch loss on a 5 kWp roof yielding 7500 kWh/yr. Annual energy recovered.
6. Why does bypass diode not cure moderate current mismatch? Answer in two sentences.

## Solutions

1. String P ≈ 14 × 43.8 × 12.2 + 38 × 12.2 = 7481 + 464 = 7945 W. Ideal = 14 × 570 + 11.9 × 42.5 = 7980 + 506 = 8486 W. Loss ≈ 6.4%.
2. Lost = 180 kWh/yr; value R$144/yr.
3. String current limited near 5 A at 9 a.m. despite east module capability; in afternoon roles reverse. Series east–west mixing wastes both halves of the day; separate strings/MPPTs required.
4. No: all currents scale together; it is an irradiance (soiling) loss. Remedy is cleaning or tilt/rain washing, not electronics.
5. Recovered = 0.80 × 0.06 × 7500 = 360 kWh/yr.
6. The weak substring still produces positive voltage, so its bypass diode remains reverse-biased and inactive. Diodes conduct only when a substring is driven into reverse bias by stronger elements.

## Essay prompts

1. Sources and arithmetic of series mismatch: why voltage recovery only partly compensates, and how binning, layout and module-level electronics each attack a different source.
2. Budget mismatch in a yield estimate for (a) a uniform utility array, (b) a complex shaded roof. Justify factors and mitigation spending in each case.
