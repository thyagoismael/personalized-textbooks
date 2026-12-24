# Topic 1 — Cable Sizing I: Ampacity and Thermal Limits

A cable has two independent size requirements: it must carry current without overheating, and it must not drop (or raise) too much voltage. This topic treats the first. Ampacity is not a property of copper alone; it is a property of conductor, insulation temperature rating, ambient temperature, grouping with other cables, and installation method — in conduit, in air, buried, on a hot roof. Photovoltaic DC cables add continuous operation at high ambient temperature and ultraviolet exposure. Correct sizing uses tables from the applicable Brazilian installation standard (NBR 5410 for low-voltage installations, with photovoltaic-specific standards) applied by qualified professionals; this topic teaches how to read and reason about those tables, not to replace them.

## Heat balance sets ampacity

Current heats a conductor at I²R per unit length. Heat escapes through insulation and surroundings; equilibrium temperature is reached when generation equals dissipation. Ampacity is the current at which equilibrium reaches the insulation's maximum rated temperature — commonly 70 °C for PVC, 90 °C for XLPE/EPR compounds — under stated reference conditions. Exceeding that temperature does not melt anything immediately; it accelerates insulation ageing roughly exponentially, embrittling it over years. The failure is therefore delayed and hidden, which is why ampacity discipline matters. Resistance itself rises with temperature (copper about 0.393 percent per kelvin), so a hot conductor dissipates more per ampere: mild positive feedback that ratings already account for.

## Correction factors: ambient, grouping, method

Reference ampacities assume a stated ambient (often 30 °C) and installation method. Hotter ambient leaves less temperature headroom: correction factor scales roughly as √[(T_max − T_amb)/(T_max − 30)]. For 70 °C PVC at 45 °C ambient, the factor is √(25/40) ≈ 0.79; a cable rated 32 A at reference conditions carries about 25 A. Cables grouped in conduit or trunking heat each other; grouping factors for several loaded circuits can fall to 0.6 or below. Buried cables depend on soil thermal resistivity and depth; cables on sunlit roofs see ambient plus solar gain. Each factor multiplies; ignoring two 0.8 factors overstates ampacity by more than half (1/0.64 ≈ 1.56). Design records should list every factor applied.

## Photovoltaic DC cable specifics

Array cables carry current whenever the sun shines, for hours at near-maximum, in high ambient temperature, often in conduit exposed to sun. Standards therefore require sizing with margins over module short-circuit current — a common rule applies a factor of 1.25 for continuous operation and further allowance where parallel strings can backfeed — and specify cable types rated for DC, ultraviolet, and high temperature (photovoltaic cable rated 90 °C or higher conductor temperature, voltage rating matched to system voltage, commonly 1.5 kV DC class). Aluminium conductors, cheaper per ampere at large sizes, need larger cross-section for the same resistance (resistivity about 0.028 Ω·mm²/m versus copper 0.0175) and careful termination against oxidation and creep; mixing metals without proper connectors creates galvanic and loosening failures.

## Coordination with protection

Cable ampacity and protective device rating must coordinate: the device protects the cable, so its nominal current and trip characteristic must ensure overloads disconnect before insulation damage, while normal load and, for photovoltaic circuits, maximum array current flow without nuisance operation. The standard coordination logic compares load current, device rating, and cable ampacity in a chain of inequalities, with conventional tripping currents checked against cable overload withstand. A cable enlarged for voltage drop is automatically safer thermally; a cable sized only by ampacity may still fail voltage-drop limits, which is the next topic. Conversely, protection chosen only to avoid tripping, without reference to cable ampacity, leaves the cable as the fuse.

The working relations are:

$$ P_{heat}/L = I^2 R/L = I^2 ρ/A,     correction ≈ √[(T_{max}-T_{amb})/(T_{max}-T_{ref})] $$

$$ I_{allowable} = I_{table} × k_{ambient} × k_{grouping} × k_{method} × … $$

Copper resistivity ρ ≈ 0.0175 Ω·mm²/m at 20 °C, rising to about 0.021 Ω·mm²/m at 70 °C; aluminium ρ ≈ 0.028 Ω·mm²/m at 20 °C. Using hot resistivity in loss and drop calculations is a small honesty that matters at the margin. Note also that ampacity grows slower than cross-section: doubling area roughly halves resistance per length but increases surface for cooling by only about √2, so ampacity per square millimetre falls as cables grow — large conductors are thermally less efficient per unit of copper.

## Quantitative checks and limits

A useful habit with conductor ampacity under stated installation conditions is to test the limiting cases before trusting a detailed model. When conductor ampacity under stated installation conditions tends toward zero, the result should approach no heating and no ageing penalty; when it becomes large, insulation temperature should bind. If a spreadsheet or datasheet calculation violates either limit, the error is in the model, the units, or the sign convention, not in the physics. Sensitivity matters just as much: a 10 percent change in the dominant input usually moves the answer by about 10 percent when the relation is linear, by about 21 percent when it is quadratic (1.1 squared is 1.21), and by only about 5 percent when a square root is involved. Naming which case applies prevents both false precision and false alarm. Finally, compare the result with a familiar scale: tens of amperes in building cables. An answer that is orders of magnitude away from that scale deserves a unit audit — watts against kilowatts, amperes against milliamperes, metres against millimetres — before it deserves a design change.

> **Misconception:** A cable size has a single ampacity, printed on the reel. Ampacity belongs to the installed condition: the same 6 mm² cable carries different safe currents in free air, in conduit with other circuits, buried, or on a hot roof. Quoting a table value without its reference conditions and correction factors is quoting half a number.

## Worked examples

**Example 1 — Ambient correction.** A PVC-insulated cable (T_max = 70 °C) has table ampacity 41 A at 30 °C ambient. At 50 °C ambient on a roof, correction ≈ √[(70−50)/(70−30)] = √(20/40) ≈ 0.71. Allowable current ≈ 41 × 0.71 ≈ 29 A before grouping factors. The roof environment has cost nearly a third of the rating.

**Example 2 — Heating per metre.** A 4 mm² copper conductor at 70 °C has R/L ≈ 0.021/4 = 0.0053 Ω/m. At 25 A, heating is 25² × 0.00525 ≈ 3.3 W/m per conductor. Two loaded conductors in a conduit dissipate about 6.6 W/m into that conduit — the heat that grouping factors account for.

**Example 3 — Copper versus aluminium.** For equal resistance per metre, aluminium area must exceed copper by resistivity ratio 0.028/0.0175 = 1.6. A 16 mm² copper run corresponds electrically to about 26 mm² aluminium (25 mm² standard size). Mass still favours aluminium (density about 2.7 versus 8.9 g/cm³), which is why overhead lines use it; terminations decide where it is practical indoors.

## Exercises

1. A cable table ampacity is 57 A (XLPE, T_max = 90 °C, reference 30 °C). Estimate correction and allowable current at 45 °C ambient.
2. Grouping factor 0.70 and ambient factor 0.85 apply to a cable of table ampacity 32 A. Find allowable current.
3. Find heating per metre in a 6 mm² copper conductor (ρ_hot ≈ 0.021 Ω·mm²/m) carrying 32 A.
4. A photovoltaic string has I_sc = 13.5 A. Apply a 1.25 continuous factor and state the minimum design current for cable and device selection before other corrections.
5. Aluminium resistivity 0.028, copper 0.0175 Ω·mm²/m. What aluminium area matches 10 mm² copper resistance per metre?
6. A conductor resistance is 0.50 Ω at 20 °C. Estimate at 70 °C using 0.393 percent per kelvin.

## Solutions

1. Correction = √[(90−45)/(90−30)] = √(45/60) ≈ 0.87. Allowable ≈ 57 × 0.87 ≈ 49 A.
2. Allowable = 32 × 0.70 × 0.85 ≈ 19.0 A.
3. R/L = 0.021/6 = 0.0035 Ω/m. Heating = 32² × 0.0035 ≈ 3.6 W/m.
4. Design current ≥ 1.25 × 13.5 ≈ 16.9 A, before ambient/grouping corrections and any parallel-string backfeed allowance.
5. Area = 10 × 0.028/0.0175 = 16 mm² (16 mm² standard).
6. Factor 1 + 0.00393 × 50 ≈ 1.196. Resistance ≈ 0.50 × 1.20 ≈ 0.60 Ω.

## Essay prompts

1. Explain ampacity as a heat-balance result and the correction-factor system. Why do photovoltaic roof cables deserve particular derating attention?
2. Compare copper and aluminium conductors for photovoltaic and service applications: resistivity, mass, cost drivers, terminations, and failure modes.
