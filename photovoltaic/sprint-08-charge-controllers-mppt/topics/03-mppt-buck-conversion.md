# Topic 3 — MPPT and DC–DC Conversion

A maximum-power-point tracking (MPPT) controller inserts a DC–DC converter between array and battery. The converter presents whatever load the array needs to sit at its maximum-power point, and delivers the harvested power at battery voltage. Voltage and current trade against each other at roughly constant power: a high-voltage, low-current array can charge a low-voltage battery at high current. This single capability — decoupling array voltage from battery voltage — is what the extra electronics buy, and it reshapes array design: series strings of many modules become practical, cable currents fall, and mismatch loss largely disappears.

## The buck converter

Most MPPT controllers are buck (step-down) converters: array voltage must exceed battery voltage, and the output voltage is a controlled fraction of the input. A switch (MOSFET) connects the array to an inductor for a duty cycle D of each switching period, typically at 20–100 kHz; the inductor and output capacitor smooth the result. Ideal relations are

$$ V_{out} ≈ D V_{in}, \qquad I_{out} ≈ I_{in}/D $$

so power is conserved apart from losses. With array at 90 V and battery at 48 V, D ≈ 0.53; array current 10 A becomes about 18.7 A at the battery before losses. The controller adjusts D continuously: changing D changes the load seen by the array, sliding its operating point along the current–voltage curve until power is maximised. When the battery is full, the controller deliberately moves off the maximum-power point to curtail, exactly as PWM curtails by duty cycle, but smoothly.

Buck conversion requires headroom: input voltage must stay above battery voltage by some margin, often 2–5 V or a stated minimum. An array whose hot-day V_{mp} sags to battery voltage cannot be tracked, and charging collapses to direct-connection behaviour or stops. Array design for MPPT therefore ensures V_{mp} at maximum cell temperature exceeds maximum charging voltage with margin, while V_{oc} at minimum temperature stays below the controller's absolute maximum input. These two inequalities bound string length from both sides, a calculation every design must show.

Some controllers use boost or buck-boost stages to charge a higher-voltage battery from a lower-voltage array, useful in vehicles and small systems, at some efficiency cost. Grid-tie inverters contain similar MPPT input stages, so the concept transfers directly.

## Efficiency and operating region

Conversion efficiency peaks around 97–99 percent at favourable ratios and loads, falling at very low power (fixed losses dominate), at extreme voltage ratios, and at high temperature where derating begins. A controller converting 2 kW at 97 percent dissipates 60 W of heat; enclosure ventilation and mounting orientation are part of the rating. Tracking efficiency is separate: how closely the algorithm holds the true maximum as irradiance changes, typically 99 percent or better in steady conditions, less under fast-moving cloud. Overall harvest gain over PWM combines recovered mismatch (10–30 percent) minus conversion loss (1–3 percent).

The current multiplication has a sizing consequence: the controller's output current rating, not array current, is usually the binding limit. A 60 A controller on a 48 V battery handles about 60 × 48 ≈ 2.9 kW of charging power; the same controller on 12 V handles only about 720 W. Array power that exceeds output capability is clipped (Topic 7), which can be a deliberate economic choice.

## Array design freedom

Because voltage is decoupled, modules can be strung in series to 100–450 V in residential-class equipment, cutting cable current and I²R loss and allowing the array to sit far from the battery. Partial shading behaviour also changes: a shaded module in a high-voltage string is bypassed by its diodes and the string continues at reduced voltage, which the tracker follows. The costs are higher-voltage DC wiring discipline, stricter connector and isolation practice, and controllers whose input stage must survive cold-morning V_{oc} with margin. Work above extra-low voltage belongs with qualified professionals; NR-10 requirements apply to electrical installations in Brazil.

Inductor and capacitor sizing inside the converter set ripple current in array and battery cables. Excessive ripple heats battery plates and capacitors and can disturb battery-management measurements; competent designs keep battery-side ripple to a small percentage of charging current. Switching frequency trades magnetics size against switching loss and electromagnetic interference, which is why controllers carry interference ratings and why cable routing — keeping array positive and negative runs together to minimise loop area — matters for radio-quiet installations such as communications sites.

Multiple MPPT inputs on one controller serve arrays of different orientation or shading, tracking each string independently. East and west sub-arrays on one tracker force a compromise operating point and lose several percent; separate trackers recover it. The same logic applies to ground-mount and roof sub-arrays, or strings with different module types that should never share a tracker. Input count is therefore an array-design variable, not a luxury feature, whenever orientations differ.

Start-up behaviour completes the picture. At dawn the controller wakes when array voltage exceeds battery voltage by a threshold, sweeps or estimates the operating point, and begins charging at low power where conversion efficiency is poorest. Energy accounting that applies peak efficiency to the whole day overstates harvest slightly; the error is small because dawn and dusk contribute little energy, but it matters when comparing controllers on winter yield in high latitudes or shaded sites.

> **Misconception:** MPPT creates energy, or a controller rated 60 A can take any array whose current is under 60 A. MPPT only recovers mismatch that PWM discards, minus conversion losses; on a perfectly matched array in hot weather the gain may be a few percent. And the binding ratings are maximum input voltage (cold V_{oc}), maximum output current at battery voltage, and maximum array power — array current alone settles none of them.

## Worked examples

**Example 1 — Current multiplication.** Array at maximum power: 120 V, 12 A, 1440 W. Battery at 50 V, converter efficiency 97 percent. Output power ≈ 1397 W, output current ≈ 1397/50 ≈ 27.9 A. Duty cycle ≈ 50/120 ≈ 0.42. A 30 A controller suffices; a 20 A unit would clip about a quarter of peak power.

**Example 2 — String length bounds.** Modules: V_{mp} = 34 V, V_{oc} = 41 V at 25 °C; V_{mp} coefficient −0.40 percent/°C, V_{oc} coefficient −0.30 percent/°C. Battery 48 V class, absorption 57.6 V, controller input maximum 150 V, headroom 4 V. Hot cell 65 °C: V_{mp} per module = 34 × (1 − 0.004 × 40) = 28.6 V. Need string V_{mp} ≥ 61.6 V, so at least 3 modules (85.7 V hot). Cold cell −5 °C: V_{oc} per module = 41 × (1 + 0.003 × 30) = 44.7 V; 3 modules give 134 V, within 150 V; 4 modules give 179 V, exceeding it. String length is exactly 3.

**Example 3 — Heat and derating.** A controller delivers 50 A at 28 V (1400 W) at 96.5 percent efficiency. Input power ≈ 1451 W, loss ≈ 51 W. In a sealed enclosure that heat raises internal temperature until derating reduces output; the datasheet derating curve, not the headline current, governs summer performance.

## Exercises

1. Array maximum power point: 80 V, 9 A. Battery 26 V, efficiency 97 percent. Find output power, output current, and duty cycle.
2. A 40 A MPPT controller charges a 12 V battery at about 13 V and a 48 V battery at about 52 V. Find maximum charging power in each case.
3. Modules V_{mp} = 31 V, V_{oc} = 38 V; coefficients as in Example 2. Battery absorption 29 V, headroom 3 V, controller maximum input 100 V, hot cell 60 °C, cold cell 0 °C. Find allowed string lengths.
4. Conversion efficiency is 98 percent at 1 kW and 90 percent at 50 W. Find losses in each case and explain the difference.
5. An array produces 3 kW at maximum power into a controller limited to 50 A output at 48 V battery (about 50 V charging). How much power is clipped at peak, ignoring efficiency?
6. Hot-day string V_{mp} is 56 V; battery absorption is 57.6 V. Explain the charging failure and two design remedies.

## Solutions

1. Input 720 W; output ≈ 698 W; current ≈ 698/26 ≈ 26.9 A; D ≈ 26/80 ≈ 0.33.
2. At 13 V: 520 W. At 52 V: 2080 W. Output current rating makes higher battery voltage handle far more array power.
3. Hot V_{mp} per module = 31 × (1 − 0.004 × 35) ≈ 26.7 V; need ≥ 32 V, so at least 2 modules. Cold V_{oc} per module = 38 × (1 + 0.003 × 25) ≈ 40.9 V; 2 modules = 81.7 V (allowed), 3 modules = 122.6 V (exceeds 100 V). String length is exactly 2.
4. Losses: 20 W at 1 kW; 5 W at 50 W. Fixed losses (control, gate drive, magnetics) are roughly constant, so they dominate at low power and efficiency falls.
5. Output limit ≈ 50 × 50 = 2500 W; clipping ≈ 500 W at peak, about 17 percent of array peak, though daily energy loss is smaller because peaks are brief.
6. Buck conversion needs input above output; with V_{mp} below absorption voltage the tracker cannot hold the maximum-power point and charging stalls before full. Remedies: lengthen the string, choose modules with higher V_{mp}, or use a buck-boost controller.

## Essay prompts

1. Explain buck conversion and current multiplication quantitatively, derive the string-length inequalities from hot V_{mp} and cold V_{oc}, and show how MPPT changes array design compared with PWM.
2. MPPT gain is recovered mismatch minus conversion loss. Analyse when the gain is large, small, or negative in practice, including climate, voltage matching, power level, and cost.
