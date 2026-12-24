# Topic 2 — Series Strings: Voltages Add, Current Is Shared

Connecting modules in series forms a string: voltages add, the same current flows through every module, and total power is the sum. Twenty modules of V_mp = 42.5 V and I_mp = 13.4 A in series give a string at 850 V and 13.4 A, power 11.4 kW. Series connection is how photovoltaic systems reach useful voltages: a single module's 42 V is awkward for conversion to 127/220 V AC or for charging batteries through efficient converters, while strings of 600–1500 V DC match inverter inputs and minimise cable current and I²R loss. The price of series connection is shared fate: string current cannot exceed the current capability of the weakest module or cell in the chain, which is why mismatch and shading dominate array losses (Topics 5 and 6).

The I–V curve of a series string is built by adding voltages at equal current. For identical modules under identical conditions the curve simply scales in voltage. For non-identical modules — different irradiance, temperature, soiling or degradation — the composite curve distorts: at currents above the weakest module's I_sc, that module is driven into reverse bias unless its bypass diodes conduct, producing steps. Current binning in manufacturing and matching modules within a string minimise the built-in spread; typical module current tolerance within a bin is a few tenths of an ampere, costing well under 1% when strings are assembled from one bin. Mixing module models or orientations in one series string forces a common current on devices with different optima and is generally poor design unless module-level electronics intervene.

String voltage must be designed against temperature extremes, using datasheet coefficients (PV-004 Topic 6). Cold bright mornings maximise V_oc; hot afternoons minimise V_mp. The constraints are: string V_oc at record-low cell temperature below the lower of inverter maximum input voltage and module maximum system voltage; string V_mp at high cell temperature and low irradiance above inverter minimum MPPT voltage; string V_mp at cold temperature below inverter maximum MPPT voltage for full tracking. Worked bounds: module V_oc = 49.7 V, β = −0.29%/K, minimum cell temperature −10 °C gives cold V_oc = 49.7 × (1 + 0.0029 × 35) = 54.7 V; on a 1500 V system, at most 27 modules by this bound (27 × 54.7 = 1477 V). Module V_mp = 42.5 V, γ_Vmp ≈ −0.35%/K, cell temperature 70 °C gives hot V_mp = 42.5 × (1 − 0.0035 × 45) = 35.8 V; for inverter minimum MPPT 200 V, at least 6 modules (6 × 35.8 = 215 V) before low-irradiance voltage sag, which argues for margin. Topic 8 develops the full window calculation.

Cable and protection consequences follow. String current near 13–18 A at up to 1500 V DC demands DC-rated connectors, cables and switchgear; DC arcs do not self-extinguish at current zero because there is none. String fuses, where required for parallel strings (Topic 3), must be DC-rated at string voltage. Insulation, earthing and surge protection are treated in later sprints at awareness level; installation and any work on strings belong to qualified professionals under NR-10 in Brazil. The design-level facts for this sprint: series raises voltage into a dangerous and useful range simultaneously, and every component in the chain must be rated for the cold maximum, not the nominal.

Series connection within the module already applied the same rules: 72 cells in series, substrings of 24 with bypass diodes. The string is that idea iterated. Understanding one level explains the other, including failure: one open-circuit interconnect disables a substring or string; one shaded cell throttles its substring until bypassed. Reliability engineering counts series elements because each is a potential single point of failure, mitigated by bypass diodes at substring level and by parallel strings at array level.

Energy-wise, series connection itself is lossless in principle: power adds. Real losses enter through mismatch (current forced away from individual optima), cable resistance, and bypass-diode conduction during shading. A well-matched unshaded string loses well under 1% to mismatch; a shaded string without functioning bypass diodes can lose most of its output to one module. The difference between those outcomes is the subject of the next topics.

String layout on real roofs and terrain adds geometry to the electrical rules. Modules in one string should share orientation, tilt and shading exposure; strings that snake across roof faces for cable convenience import mismatch permanently. Cable routing along strings should minimise loop area for surge induction and avoid abrasion, sharp edges and standing water. Connector pairs must be same-make and fully mated; mixed-brand connectors are a documented failure and fire source. These installation details are executed by qualified installers, but design that makes correct installation easy — sensible string grouping, adequate cable lengths, accessible junction boxes — is engineering responsibility upstream.

Reliability arithmetic also favours thoughtful string design. Every connector pair is a potential open circuit; every module a potential substring loss. Monitoring at string level detects a missing string but not a missing substring within a working string unless voltage is compared. Design for observability — string current and voltage monitoring, accessible test points for qualified personnel — converts silent degradation into maintenance events. The series string is simple electrically and rich in failure management, which is why operations teams think in strings.

String voltage also determines inverter topology economics. Higher DC voltage reduces conversion stages and cable cost but raises insulation, arc and safety requirements. The industry migration from 600 to 1000 to 1500 V systems followed component availability and standards, each step re-pricing the balance. Series connection is where cell physics meets power-system voltage classes.

> **Misconception:** Series strings average module performance, so one weak module costs only its share. Series connection imposes the weakest current on all; without bypass action one shaded module can throttle an entire string.

## Worked examples

1. **String ratings.** 18 modules, V_mp = 41.8 V, I_mp = 13.05 A, V_oc = 49.5 V. String V_mp = 752 V, V_oc = 891 V, P_mp = 18 × 545 = 9.81 kW.
2. **Cold bound.** Module V_oc = 41.4 V, β = −0.30%/K, T_min = −15 °C: cold V_oc = 41.4 × (1 + 0.0030 × 40) = 46.4 V. On 1000 V system: max floor(1000/46.4) = 21 modules.
3. **Hot bound.** V_mp = 34.2 V, coefficient −0.35%/K, T_cell = 68 °C: hot V_mp = 34.2 × (1 − 0.0035 × 43) = 29.1 V. For MPPT minimum 160 V: at least ceil(160/29.1) = 6 modules.

## Exercises

1. 24 modules, V_mp = 42.5 V, I_mp = 13.4 A, V_oc = 49.7 V, I_sc = 13.9 A. Find string V_mp, V_oc, P_mp.
2. Module V_oc = 49.7 V, β = −0.29%/K, T_min = −5 °C, system limit 1000 V. Max modules?
3. Module V_mp = 42.5 V, coefficient −0.34%/K, T_cell = 72 °C, MPPT minimum 250 V. Minimum modules by hot V_mp?
4. One module in a 20-module string is shaded to half current capability, no bypass action. Estimate string current and power loss fraction, assuming voltage roughly maintained.
5. String cable loop resistance 0.20 Ω, current 13.4 A, string power 11.4 kW. Find cable loss and percentage.
6. Why are modules current-binned, and what loss does binning prevent? Answer quantitatively in outline.

## Solutions

1. V_mp = 1020 V; V_oc = 1193 V; P_mp = 24 × 570 = 13.7 kW. (Check against system voltage limit before building such a string.)
2. Cold V_oc = 49.7 × (1 + 0.0029 × 30) = 54.0 V. Max = floor(1000/54.0) = 18 modules.
3. Hot V_mp = 42.5 × (1 − 0.0034 × 47) = 35.7 V. Min = ceil(250/35.7) = 7 modules.
4. String current limited to about half: I ≈ 6.7 A. Power roughly halves, about 50% loss from one module of twenty — the series shared-fate effect bypass diodes exist to prevent.
5. Loss = 13.4² × 0.20 = 35.9 W = 0.31% of 11.4 kW.
6. Series current is set by the lowest-current module; binning keeps spread to a few tenths of an ampere so mismatch loss stays well under 1% instead of several percent with random mixing.

## Essay prompts

1. Series connection: derive string ratings, curve construction and temperature bounds, and explain shared-fate current limiting.
2. Design a string length from both ends — cold V_oc ceiling and hot V_mp floor — stating margins and what happens outside each bound.
