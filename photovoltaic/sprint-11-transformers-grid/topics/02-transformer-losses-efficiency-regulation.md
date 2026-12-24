# Topic 2 — Transformer Losses, Efficiency and Voltage Regulation

No transformer is ideal. Two loss mechanisms dominate: iron (core) loss, present whenever the unit is energised, and copper (winding) loss, proportional to the square of load current. Their balance sets efficiency as a function of loading, the temperature rise that limits rating, and the voltage drop between no load and full load known as regulation. For photovoltaic export the same impedance that causes voltage drop under load causes voltage rise when power flows backward, so losses, regulation, and hosting capacity are three views of one equivalent circuit.

## Iron loss: hysteresis and eddy currents

Core loss has two parts. Hysteresis loss is the energy spent traversing the magnetisation loop each cycle; it scales roughly with frequency and with flux density to a power near 1.6–2. Eddy-current loss arises because the changing flux induces circulating currents in the core material itself; laminating the core into thin insulated sheets (typically 0.23–0.35 mm) breaks those paths, and silicon alloying raises resistivity. Eddy loss scales with frequency squared, flux density squared, and lamination thickness squared. Together they form the no-load loss measured in a no-load test at rated voltage. Because flux is nearly constant with load, iron loss is treated as constant. Typical distribution transformers lose of order 0.1–0.3 percent of rating as iron loss: a 100 kVA unit might have 200–300 W of iron loss, running continuously.

## Copper loss and the load test

Winding resistance dissipates I²R in both windings; referred to one side it is a single equivalent resistance. Copper loss at rated current is the load loss from a short-circuit test, commonly of order 1–2 percent of rating for small distribution units, less for large ones. At a fraction x of rated load (same power factor), copper loss scales as x². Winding resistance also rises with temperature: copper's resistance increases about 0.393 percent per kelvin, so a winding at 75 °C has roughly 22 percent more resistance than at 20 °C (55 K × 0.393 percent ≈ 21.6 percent). Ratings therefore specify a reference temperature, and loss figures quoted without one are incomplete. Stray losses in tank and structural parts add a smaller term, included in measured load loss.

## Efficiency peaks where losses balance

Efficiency is output divided by output plus losses. With iron loss P_i constant and copper loss x²P_cu,rated, efficiency at load fraction x and power factor cos φ is η = xS cos φ / (xS cos φ + P_i + x²P_cu,rated). Differentiating shows maximum efficiency where variable loss equals constant loss: x²P_cu,rated = P_i, that is x_opt = √(P_i/P_cu,rated). Since P_i is typically a quarter or less of rated copper loss, peak efficiency occurs around half load or below, matching the reality that distribution transformers are lightly loaded most of the time. All-day (energy) efficiency weights this curve by the daily load profile and is the figure that matters for energy cost, distinct from efficiency at one operating point. Photovoltaic export changes the profile: midday reverse flow adds copper loss exactly when load may be low.

## Impedance, regulation, and short-circuit strength

Leakage flux — flux linking one winding but not the other — appears as series reactance, usually larger than the equivalent resistance. Percentage impedance (%Z) is the voltage, as a percentage of rated, needed to circulate rated current with the secondary shorted; typical distribution values are 3–6 percent. It sets voltage regulation: approximately, percentage voltage change from no load to load is x(%R cos φ + %X sin φ) for lagging load, with sign reversals for leading power factor or reverse power flow. It also limits short-circuit current to roughly rated current divided by per-unit impedance: a 4 percent impedance allows about 25 times rated current into a bolted secondary fault, before source impedance is counted. One parameter thus governs voltage quality, fault duty, and parallel operation; transformers paralleled with mismatched %Z share load unevenly and can circulate current between themselves.

The working relations are:

$$ η(x) = xScos φ / (xScos φ + P_i + x^2 P_{cu,rated}),     x_{opt} = √(P_i/P_{cu,rated}) $$

$$ %\,regulation ≈ x(%Rcos φ + %Xsin φ),     I_{sc} ≈ I_{rated}/z_{pu} $$

where z_pu is per-unit impedance (%Z/100). Note the asymmetry that matters for photovoltaics: the same x(%R cos φ + %X sin φ) that subtracts voltage when a load draws lagging current adds voltage when generation exports current, because the current direction through the impedance reverses. Reactive power sign matters too: exporting real power at leading or lagging reactive power can partly cancel or reinforce the resistive and reactive drops, which is why inverter volt-var control can manage voltage rise, at the cost of extra current and losses.

## Quantitative checks and limits

Quantitative work on transformer efficiency and percentage impedance should always carry its assumptions in the open. The calculation above assumes constant iron loss and copper loss scaling with current squared at fixed temperature. Relaxing that assumption does not make the calculation useless; it tells the reader which correction to add next and roughly how large it is. A second check is dimensional: every term added together must share units, and every percentage must name its base, because 5 percent of rated power, of nominal voltage, and of annual energy are three different quantities. A third check is the energy or charge balance over a stated interval: power multiplied by time is energy, current multiplied by time is charge, and neither can appear from nowhere. When those three checks — assumptions, dimensions, balance — are written beside the headline number, another engineer can reproduce, challenge, or update the result without guessing what was meant.

> **Misconception:** A transformer is most efficient at full load, because that is its rating. In fact efficiency peaks where copper loss equals iron loss, typically near half load for distribution units, and falls at light load because iron loss is spread over little output. A second error is quoting efficiency without load fraction and power factor; both change the number materially.

## Worked examples

**Example 1 — Peak-efficiency loading.** A 100 kVA transformer has iron loss 250 W and rated copper loss 1,600 W. Peak efficiency is at x = √(250/1600) = 0.395, about 40 percent load. At power factor 0.9, output there is 35.6 kW and total loss is 500 W, so η ≈ 98.61 percent. At full load, output 90 kW, loss 250 + 1600 = 1850 W, η ≈ 97.99 percent — slightly lower, and at 10 percent load η falls to about 97.1 percent.

**Example 2 — Regulation estimate.** A transformer has %R = 1.0 and %X = 3.9 (so %Z ≈ 4.03). At full load, power factor 0.9 lagging (sin φ ≈ 0.436), regulation ≈ 1.0 × 0.9 + 3.9 × 0.436 ≈ 2.60 percent voltage drop. At unity power factor it is only about 1.0 percent, because the reactive drop is in quadrature with the voltage. Exporting the same current at unity power factor raises the low-voltage terminal voltage by roughly 1 percent through this transformer alone.

**Example 3 — Fault current from %Z.** A 75 kVA, 220 V single-phase transformer has %Z = 4 percent. Rated secondary current is 75,000/220 ≈ 341 A. A bolted fault at the terminals, ignoring source impedance, draws about 8523 A, twenty-five times rated. Real fault current is lower once medium-voltage source impedance and cable impedance are included, but the order of magnitude — kiloamperes at low voltage — is what protection must interrupt safely.

## Exercises

1. A 50 kVA transformer has iron loss 180 W and rated copper loss 1,100 W. Find the load fraction for maximum efficiency.
2. For the transformer in question 1, find efficiency at 50 percent load and power factor 0.95.
3. A transformer has %R = 1.2, %X = 4.8. Estimate regulation at 80 percent load, power factor 0.85 lagging (sin φ ≈ 0.527).
4. A 150 kVA three-phase transformer, 380 V secondary, %Z = 5 percent. Find rated line current and approximate terminal fault current ignoring source impedance.
5. Copper winding resistance is 0.40 Ω at 20 °C. Estimate it at 85 °C using 0.393 percent per kelvin.
6. A transformer iron loss is 300 W; average load over a day is 20 kW for 8 h and 5 kW for 16 h, copper loss negligible at these loads for this estimate. Find daily iron-loss energy and its percentage of energy delivered.

## Solutions

1. x_opt = √(180/1100) = 0.405, about 40 percent of rating.
2. Output = 0.5 × 50 × 0.95 = 23.75 kW. Losses = 180 + 0.25 × 1100 = 455 W. η = 23.75/(23.75 + 0.455) ≈ 98.12 percent.
3. Regulation ≈ 0.8 × (1.2 × 0.85 + 4.8 × 0.527) = 0.8 × 3.55 ≈ 2.84 percent.
4. Rated current = 150,000/(√3 × 380) ≈ 228 A. Fault current ≈ 4558 A (20 times rated).
5. ΔT = 65 K; factor 1 + 0.00393 × 65 ≈ 1.255. Resistance ≈ 0.40 × 1.255 ≈ 0.502 Ω.
6. Iron energy = 0.3 kW × 24 h = 7.2 kWh. Delivered = 20 × 8 + 5 × 16 = 240 kWh. Percentage = 7.2/240 × 100 = 3.0 percent.

## Essay prompts

1. Derive the condition for maximum transformer efficiency and discuss all-day efficiency for a distribution transformer serving houses with rooftop photovoltaics exporting at midday.
2. Percentage impedance links voltage regulation, fault current, and parallel operation. Explain each link quantitatively and state the trade-off in choosing low versus high %Z.
